from manim import *
from pathlib import Path
import numpy as np


class ChipColorInvariant(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_RED = "#FF6B6B"
    COLOR_WHITE = "#F8F9FA"
    COLOR_BLUE = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_SOFT = "#90BE6D"
    COLOR_PANEL = "#111827"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.3)
        self.wait(0.35)

    def clear_board(self):
        keep = set(getattr(self, "background_mobjects", []))
        visible = [m for m in self.mobjects if m not in keep]
        if visible:
            self.play(FadeOut(Group(*visible)), run_time=0.9)
        self.play(self.camera.frame.animate.scale(1.0).move_to(ORIGIN), run_time=0.35)

    def pulse_tex(self, eq, tex, color, run_time=0.9):
        parts = eq.get_parts_by_tex(tex)
        if not parts:
            return
        group = VGroup(*parts)
        self.play(group.animate.set_color(color), run_time=0.25)
        self.play(Circumscribe(group, color=color, fade_out=True, buff=0.08), run_time=run_time)

    def add_background_glow(self):
        glow_left = Circle(radius=3.4, fill_opacity=0.12, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.4 * LEFT + 1.1 * UP)
        glow_right = Circle(radius=2.8, fill_opacity=0.10, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.0 * RIGHT + 1.9 * DOWN)
        self.background_mobjects = [glow_left, glow_right]
        self.add(glow_left, glow_right)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def chip(self, color, label=None):
        fill = self.COLOR_WHITE if color == self.COLOR_WHITE else color
        stroke = "#E5E7EB" if color == self.COLOR_WHITE else WHITE
        disk = Circle(
            radius=0.18,
            stroke_width=2.0,
            stroke_color=stroke,
            fill_color=fill,
            fill_opacity=0.95,
        )
        if label is None:
            return disk
        text_color = "#111827" if color == self.COLOR_WHITE else WHITE
        return VGroup(disk, Tex(label, color=text_color).scale(0.28).move_to(disk))

    def chip_stack(self, color, number, label):
        chips = VGroup()
        for i in range(number):
            chips.add(self.chip(color).shift(0.13 * i * RIGHT))
        count = MathTex(str(number)).scale(0.88)
        count.set_color(color if color != self.COLOR_WHITE else WHITE)
        name = Tex(label, color=self.COLOR_NOTE).scale(0.42)
        return VGroup(chips, count, name).arrange(DOWN, buff=0.10)

    def make_move_row(self, left_colors, right_color, formula):
        left = VGroup(*[self.chip(color) for color in left_colors]).arrange(RIGHT, buff=0.12)
        arrow = MathTex(r"\longmapsto").scale(0.82).set_color(self.COLOR_NOTE)
        right = VGroup(self.chip(right_color), self.chip(right_color)).arrange(RIGHT, buff=0.12)
        visual = VGroup(left, arrow, right).arrange(RIGHT, buff=0.28)
        expr = MathTex(formula).scale(0.82)
        expr.set_color_by_tex("r", self.COLOR_RED)
        expr.set_color_by_tex("w", self.COLOR_WHITE)
        expr.set_color_by_tex("b", self.COLOR_BLUE)
        return VGroup(visual, expr).arrange(DOWN, buff=0.16)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.visual_simulation()
        self.define_invariants()
        self.verify_move_to_white()
        self.verify_move_to_blue()
        self.verify_move_to_red()
        self.initial_residues()
        self.final_conclusion()
        self.celebration_fadeout()

    def intro_problem(self):
        title = Tex("Problem", color=BLUE_B).scale(1.02).to_edge(UP)
        stacks = VGroup(
            self.chip_stack(self.COLOR_RED, 11, "red"),
            self.chip_stack(self.COLOR_WHITE, 30, "white"),
            self.chip_stack(self.COLOR_BLUE, 19, "blue"),
        ).arrange(RIGHT, buff=1.0)
        stacks.next_to(title, DOWN, buff=0.34)

        given = Tex(
            r"We start with $11$ red chips, $30$ white chips, and $19$ blue chips.",
            color=self.COLOR_NOTE,
        ).scale(0.58)
        rule = Tex(
            r"Any two chips of different colours may be replaced by two chips of the third colour.",
            color=self.COLOR_NOTE,
        ).scale(0.54)
        question = Tex(
            r"Can two different colours ever have the same number of chips?",
            color=self.COLOR_ACCENT,
        ).scale(0.62)
        text = VGroup(given, rule, question).arrange(DOWN, buff=0.22)
        text.next_to(stacks, DOWN, buff=0.34)

        self.play(FadeIn(title, shift=0.2 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(stack, shift=0.08 * DOWN) for stack in stacks], lag_ratio=0.16), run_time=1.8)
        self.slow_write(given, run_time=1.9)
        self.slow_write(rule, run_time=2.0)
        self.slow_write(question, run_time=2.0)
        self.wait(1.6)
        self.clear_board()

    def visual_simulation(self):
        counts = VGroup(
            MathTex(r"r=11").set_color(self.COLOR_RED),
            MathTex(r"w=30").set_color(self.COLOR_WHITE),
            MathTex(r"b=19").set_color(self.COLOR_BLUE),
        ).arrange(RIGHT, buff=0.85).scale(0.90).to_edge(UP, buff=0.65)

        before_label = Tex("Example of one allowed replacement", color=self.COLOR_NOTE).scale(0.58)
        before_label.next_to(counts, DOWN, buff=0.48)

        left_pair = VGroup(
            self.chip(self.COLOR_WHITE, "W"),
            self.chip(self.COLOR_BLUE, "B"),
        ).arrange(RIGHT, buff=0.20)
        arrow = MathTex(r"\longmapsto").scale(1.0).set_color(self.COLOR_NOTE)
        right_pair = VGroup(
            self.chip(self.COLOR_RED, "R"),
            self.chip(self.COLOR_RED, "R"),
        ).arrange(RIGHT, buff=0.20)
        replacement = VGroup(left_pair, arrow, right_pair).arrange(RIGHT, buff=0.40)
        replacement.next_to(before_label, DOWN, buff=0.42)

        new_counts = VGroup(
            MathTex(r"r=13").set_color(self.COLOR_RED),
            MathTex(r"w=29").set_color(self.COLOR_WHITE),
            MathTex(r"b=18").set_color(self.COLOR_BLUE),
        ).arrange(RIGHT, buff=0.85).scale(0.90)
        new_counts.next_to(replacement, DOWN, buff=0.42)

        formula = MathTex(r"(11,30,19)\mapsto(13,29,18)").scale(0.94)
        formula.set_color_by_tex("11", self.COLOR_RED)
        formula.set_color_by_tex("30", self.COLOR_WHITE)
        formula.set_color_by_tex("19", self.COLOR_BLUE)
        formula.set_color_by_tex("13", self.COLOR_RED)
        formula.set_color_by_tex("29", self.COLOR_WHITE)
        formula.set_color_by_tex("18", self.COLOR_BLUE)
        formula.next_to(new_counts, DOWN, buff=0.32)

        self.play(FadeIn(counts, shift=0.12 * DOWN), run_time=1.0)
        self.slow_write(before_label, run_time=1.4)
        self.play(FadeIn(left_pair, shift=0.12 * UP), run_time=0.8)
        self.play(Write(arrow), run_time=0.8)
        self.play(TransformFromCopy(left_pair, right_pair), run_time=1.3)
        self.play(TransformMatchingShapes(counts.copy(), new_counts), run_time=1.2)
        self.slow_write(formula, run_time=1.8)
        self.wait(1.4)
        self.clear_board()

    def define_invariants(self):
        title = Tex("Solution", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Let $(r,w,b)$ denote the numbers of red, white, and blue chips.", color=self.COLOR_NOTE).scale(0.60)
        eq1 = MathTex(r"b-w \pmod{3}").scale(1.12)
        eq2 = MathTex(r"r-b \pmod{3}").scale(1.12)
        eq1.set_color_by_tex("b", self.COLOR_BLUE)
        eq1.set_color_by_tex("w", self.COLOR_WHITE)
        eq2.set_color_by_tex("r", self.COLOR_RED)
        eq2.set_color_by_tex("b", self.COLOR_BLUE)
        pair = VGroup(eq1, eq2).arrange(RIGHT, buff=1.0)
        t2 = Tex(r"We claim that both residues are invariant under every allowed move.", color=self.COLOR_ACCENT).scale(0.62)

        group = VGroup(title, t1, pair, t2).arrange(DOWN, buff=0.34).move_to(ORIGIN)
        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.9)
        self.play(Write(pair), run_time=2.4)
        self.play(Write(t2), Circumscribe(pair, color=self.COLOR_ACCENT, fade_out=True), run_time=2.2)
        self.wait(1.2)
        self.clear_board()

    def verify_move_to_white(self):
        move = MathTex(r"(r,w,b)\mapsto(r-1,w+2,b-1)").scale(1.00)
        move.set_color_by_tex("r", self.COLOR_RED)
        move.set_color_by_tex("w", self.COLOR_WHITE)
        move.set_color_by_tex("b", self.COLOR_BLUE)
        eq1 = MathTex(r"b-w\mapsto (b-1)-(w+2)=b-w-3\equiv b-w \pmod{3}").scale(0.86)
        eq2 = MathTex(r"r-b\mapsto (r-1)-(b-1)=r-b").scale(0.94)
        eq1.set_color_by_tex("b-w", self.COLOR_ACCENT)
        eq2.set_color_by_tex("r-b", self.COLOR_ACCENT)
        group = VGroup(move, eq1, eq2).arrange(DOWN, buff=0.38).move_to(ORIGIN)

        self.slow_write(move, run_time=1.9)
        self.slow_write(eq1, run_time=3.0)
        self.pulse_tex(eq1, r"\equiv b-w", self.COLOR_ACCENT, run_time=0.7)
        self.slow_write(eq2, run_time=2.5)
        self.pulse_tex(eq2, "r-b", self.COLOR_ACCENT, run_time=0.7)
        self.wait(1.0)
        self.clear_board()

    def verify_move_to_blue(self):
        move = MathTex(r"(r,w,b)\mapsto(r-1,w-1,b+2)").scale(1.00)
        move.set_color_by_tex("r", self.COLOR_RED)
        move.set_color_by_tex("w", self.COLOR_WHITE)
        move.set_color_by_tex("b", self.COLOR_BLUE)
        eq1 = MathTex(r"b-w\mapsto (b+2)-(w-1)=b-w+3\equiv b-w \pmod{3}").scale(0.86)
        eq2 = MathTex(r"r-b\mapsto (r-1)-(b+2)=r-b-3\equiv r-b \pmod{3}").scale(0.86)
        eq1.set_color_by_tex("b-w", self.COLOR_ACCENT)
        eq2.set_color_by_tex("r-b", self.COLOR_ACCENT)
        group = VGroup(move, eq1, eq2).arrange(DOWN, buff=0.38).move_to(ORIGIN)

        self.slow_write(move, run_time=1.9)
        self.slow_write(eq1, run_time=3.0)
        self.pulse_tex(eq1, r"\equiv b-w", self.COLOR_ACCENT, run_time=0.7)
        self.slow_write(eq2, run_time=3.0)
        self.pulse_tex(eq2, r"\equiv r-b", self.COLOR_ACCENT, run_time=0.7)
        self.wait(1.0)
        self.clear_board()

    def verify_move_to_red(self):
        move = MathTex(r"(r,w,b)\mapsto(r+2,w-1,b-1)").scale(1.00)
        move.set_color_by_tex("r", self.COLOR_RED)
        move.set_color_by_tex("w", self.COLOR_WHITE)
        move.set_color_by_tex("b", self.COLOR_BLUE)
        eq1 = MathTex(r"b-w\mapsto (b-1)-(w-1)=b-w").scale(0.94)
        eq2 = MathTex(r"r-b\mapsto (r+2)-(b-1)=r-b+3\equiv r-b \pmod{3}").scale(0.86)
        eq1.set_color_by_tex("b-w", self.COLOR_ACCENT)
        eq2.set_color_by_tex("r-b", self.COLOR_ACCENT)
        t1 = Tex(r"So the two residues never change.", color=self.COLOR_ACCENT).scale(0.66)
        group = VGroup(move, eq1, eq2, t1).arrange(DOWN, buff=0.34).move_to(ORIGIN)

        self.slow_write(move, run_time=1.9)
        self.slow_write(eq1, run_time=2.5)
        self.pulse_tex(eq1, "b-w", self.COLOR_ACCENT, run_time=0.7)
        self.slow_write(eq2, run_time=3.0)
        self.pulse_tex(eq2, r"\equiv r-b", self.COLOR_ACCENT, run_time=0.7)
        self.play(Write(t1), Circumscribe(t1, color=self.COLOR_ACCENT, fade_out=True), run_time=2.0)
        self.wait(1.1)
        self.clear_board()

    def initial_residues(self):
        eq0 = MathTex(r"(r,w,b)=(11,30,19)").scale(1.08)
        eq0.set_color_by_tex("r", self.COLOR_RED)
        eq0.set_color_by_tex("w", self.COLOR_WHITE)
        eq0.set_color_by_tex("b", self.COLOR_BLUE)
        eq1 = MathTex(r"b-w=19-30=-11\equiv 1 \pmod{3}").scale(1.00)
        eq2 = MathTex(r"r-b=11-19=-8\equiv 1 \pmod{3}").scale(1.00)
        eq3 = MathTex(r"b-w\equiv 1 \pmod{3},\qquad r-b\equiv 1 \pmod{3}").scale(0.98)
        eq1.set_color_by_tex(r"\equiv 1", self.COLOR_ACCENT)
        eq2.set_color_by_tex(r"\equiv 1", self.COLOR_ACCENT)
        eq3.set_color(self.COLOR_ACCENT)
        group = VGroup(eq0, eq1, eq2, eq3).arrange(DOWN, buff=0.34).move_to(ORIGIN)

        self.slow_write(eq0, run_time=1.7)
        self.slow_write(eq1, run_time=2.5)
        self.slow_write(eq2, run_time=2.5)
        self.play(Write(eq3), Circumscribe(eq3, color=self.COLOR_ACCENT, fade_out=True), run_time=2.3)
        self.wait(1.3)
        self.clear_board()

    def final_conclusion(self):
        title = Tex("Conclusion", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Throughout the process we have", color=self.COLOR_NOTE).scale(0.62)
        eq1 = MathTex(r"b-w\equiv 1 \pmod{3},\qquad r-b\equiv 1 \pmod{3}").scale(0.98)
        eq1.set_color(self.COLOR_ACCENT)
        eq2 = MathTex(r"b\not\equiv w \pmod{3},\qquad r\not\equiv b \pmod{3}").scale(0.98)
        eq3 = MathTex(r"r\not\equiv w \pmod{3}").scale(1.02)
        eq2.set_color_by_tex(r"\not\equiv", self.COLOR_ACCENT)
        eq3.set_color_by_tex(r"\not\equiv", self.COLOR_ACCENT)
        t2 = Tex(r"Thus $r,w,b$ are always pairwise distinct modulo $3$.", color=self.COLOR_NOTE).scale(0.62)
        t3 = Tex(r"If two counts were equal, they would be congruent modulo $3$.", color=self.COLOR_NOTE).scale(0.60)
        final = MathTex(r"\boxed{\text{No, this can never happen.}}").scale(1.12)
        final.set_color(self.COLOR_ACCENT)

        first = VGroup(title, t1, eq1, eq2, eq3).arrange(DOWN, buff=0.26).move_to(ORIGIN)
        self.slow_write(title, run_time=1.1)
        self.slow_write(t1, run_time=1.4)
        self.slow_write(eq1, run_time=2.1)
        self.slow_write(eq2, run_time=2.0)
        self.slow_write(eq3, run_time=1.6)
        self.wait(1.0)
        self.play(FadeOut(VGroup(t1, eq1, eq2, eq3), shift=0.1 * UP), run_time=0.8)

        second = VGroup(t2, t3, final).arrange(DOWN, buff=0.32).move_to(ORIGIN)
        final_frame = SurroundingRectangle(
            final,
            color=self.COLOR_ACCENT,
            buff=0.24,
            stroke_width=3.0,
            corner_radius=0.12,
        )
        glow_box = SurroundingRectangle(
            final,
            color=YELLOW,
            buff=0.34,
            stroke_width=8.0,
            stroke_opacity=0.18,
            corner_radius=0.18,
        )
        self.slow_write(t2, run_time=1.9)
        self.slow_write(t3, run_time=1.9)
        self.play(Write(final), run_time=1.8)
        self.play(FadeIn(glow_box, scale=0.92), Create(final_frame), run_time=2.0)
        self.wait(2.3)

    def celebration_fadeout(self):
        colors = [YELLOW, BLUE_B, GREEN_B, RED_B, PURPLE_B]
        rng = np.random.default_rng(11)
        for i in range(8):
            cx = float(rng.uniform(-6.0, 6.0))
            cy = float(rng.uniform(-3.0, 3.1))
            center = np.array([cx, cy, 0.0])
            color = colors[i % len(colors)]
            rays = VGroup(
                *[
                    Line(center, center + 0.65 * rotate_vector(RIGHT, a), color=color, stroke_width=2.2)
                    for a in np.linspace(0, TAU, 12, endpoint=False)
                ]
            )
            sparks = VGroup(*[Dot(ray.get_end(), color=color, radius=0.032) for ray in rays])
            burst = VGroup(rays, sparks)
            self.play(
                LaggedStart(*[Create(ray) for ray in rays], lag_ratio=0.03),
                LaggedStart(*[FadeIn(dot, scale=0.4) for dot in sparks], lag_ratio=0.03),
                run_time=0.42,
            )
            self.play(FadeOut(burst, scale=1.15), run_time=0.24)

        fade_layer = Rectangle(
            width=config.frame_width * 2.0,
            height=config.frame_height * 2.0,
            fill_color=BLACK,
            fill_opacity=0.0,
            stroke_opacity=0.0,
        ).move_to(ORIGIN)
        visible = Group(*self.mobjects)
        self.add(fade_layer)
        self.play(
            FadeOut(visible, run_time=2.5),
            fade_layer.animate.set_fill(opacity=1.0),
            run_time=2.5,
        )
        self.wait(0.8)
