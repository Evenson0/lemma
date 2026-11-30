from manim import *
from pathlib import Path
import numpy as np


class QuarticProductRootsK(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_PAIR = "#90BE6D"
    COLOR_OTHER = "#F4A261"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.35)
        self.wait(0.35)

    def clear_board(self):
        foreground = [mobj for mobj in self.mobjects if mobj not in self.background_glow]
        if foreground:
            self.play(FadeOut(Group(*foreground)), run_time=0.9)
        self.play(self.camera.frame.animate.scale(1.0).move_to(ORIGIN), run_time=0.4)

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
        self.background_glow = [glow_left, glow_right]
        self.add(*self.background_glow)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.background_glow = []
        self.add_background_glow()
        self.add_optional_music()

        self.problem_board()
        self.vieta_board()
        self.group_variables_board()
        self.solve_u_v_w_board()
        self.compute_k_board()
        self.celebration_fadeout()

    def problem_board(self):
        title = Tex("Problem", color=BLUE_B).scale(1.02).to_edge(UP)
        lines = VGroup(
            Tex(r"The product of two of the four zeros of", color=self.COLOR_NOTE).scale(0.60),
            MathTex(r"x^4-18x^3+kx^2+200x-1984=0").scale(0.86),
            Tex(r"is", color=self.COLOR_NOTE).scale(0.60),
            MathTex(r"-32").scale(1.08).set_color(self.COLOR_ACCENT),
            Tex(r"Find $k$.", color=self.COLOR_NOTE).scale(0.70),
        ).arrange(DOWN, buff=0.20)
        lines.next_to(title, DOWN, buff=0.34)
        lines[1].set_color_by_tex("k", self.COLOR_ACCENT)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.15), run_time=3.8)
        self.wait(1.4)
        self.clear_board()

    def vieta_board(self):
        title = Tex("Solution", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Let $a,b,c,d$ be the zeros. By Vieta's formulas,", color=self.COLOR_NOTE).scale(0.58)
        eq1 = MathTex(r"a+b+c+d=18").scale(0.96)
        eq2 = MathTex(r"ab+ac+ad+bc+bd+cd=k").scale(0.92)
        eq3 = MathTex(r"abc+abd+acd+bcd=-200").scale(0.88)
        eq4 = MathTex(r"abcd=-1984").scale(0.96)

        for eq in (eq1, eq2, eq3, eq4):
            eq.set_color_by_tex("k", self.COLOR_ACCENT)
            eq.set_color_by_tex("-200", self.COLOR_OTHER)
            eq.set_color_by_tex("-1984", self.COLOR_MAIN)

        group = VGroup(title, t1, eq1, eq2, eq3, eq4).arrange(DOWN, buff=0.27).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.1)
        self.slow_write(group[1], run_time=1.6)
        self.slow_write(group[2], run_time=1.5)
        self.slow_write(group[3], run_time=1.9)
        self.slow_write(group[4], run_time=1.9)
        self.slow_write(group[5], run_time=1.5)
        self.wait(1.1)
        self.clear_board()

    def group_variables_board(self):
        t1 = Tex(r"Assume the known product is $ab=-32$.", color=self.COLOR_NOTE).scale(0.60)
        eq1 = MathTex(r"u=a+b,\qquad v=c+d,\qquad w=cd").scale(0.94)
        eq1.set_color_by_tex("u", self.COLOR_PAIR)
        eq1.set_color_by_tex("v", self.COLOR_OTHER)
        eq1.set_color_by_tex("w", self.COLOR_MAIN)

        eq2 = MathTex(r"u+v=18").scale(1.02)
        eq2.set_color_by_tex("u", self.COLOR_PAIR)
        eq2.set_color_by_tex("v", self.COLOR_OTHER)

        t2 = Tex(r"The coefficient $k$ comes from all pairwise products.", color=self.COLOR_NOTE).scale(0.57)
        eq3 = MathTex(r"k=ab+(a+b)(c+d)+cd").scale(0.96)
        eq3.set_color_by_tex("k", self.COLOR_ACCENT)
        eq3.set_color_by_tex("(a+b)", self.COLOR_PAIR)
        eq3.set_color_by_tex("(c+d)", self.COLOR_OTHER)
        eq3.set_color_by_tex("cd", self.COLOR_MAIN)

        eq4 = MathTex(r"k=-32+uv+w").scale(1.08)
        eq4.set_color_by_tex("k", self.COLOR_ACCENT)
        eq4.set_color_by_tex("u", self.COLOR_PAIR)
        eq4.set_color_by_tex("v", self.COLOR_OTHER)
        eq4.set_color_by_tex("w", self.COLOR_MAIN)

        group = VGroup(t1, eq1, eq2, t2, eq3, eq4).arrange(DOWN, buff=0.28).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.5)
        self.slow_write(group[1], run_time=1.8)
        self.slow_write(group[2], run_time=1.4)
        self.slow_write(group[3], run_time=1.5)
        self.slow_write(group[4], run_time=2.0)
        self.play(Write(eq4), Circumscribe(eq4, color=self.COLOR_ACCENT, fade_out=True), run_time=1.9)
        self.wait(1.1)
        self.clear_board()

    def solve_u_v_w_board(self):
        t1 = Tex(r"Use the triple products and the full product.", color=self.COLOR_NOTE).scale(0.58)
        eq1 = MathTex(r"abc+abd+acd+bcd=ab(c+d)+cd(a+b)").scale(0.82)
        eq1.set_color_by_tex("ab", self.COLOR_PAIR)
        eq1.set_color_by_tex("cd", self.COLOR_MAIN)

        eq2 = MathTex(r"-32v+uw=-200").scale(1.02)
        eq2.set_color_by_tex("u", self.COLOR_PAIR)
        eq2.set_color_by_tex("v", self.COLOR_OTHER)
        eq2.set_color_by_tex("w", self.COLOR_MAIN)

        eq3 = MathTex(r"abcd=(ab)(cd)=-32w=-1984").scale(0.96)
        eq3.set_color_by_tex("w", self.COLOR_MAIN)
        eq3.set_color_by_tex("-1984", self.COLOR_ACCENT)

        eq4 = MathTex(r"w=62").scale(1.10).set_color(self.COLOR_MAIN)

        group1 = VGroup(t1, eq1, eq2, eq3, eq4).arrange(DOWN, buff=0.28).move_to(ORIGIN)

        self.slow_write(group1[0], run_time=1.5)
        self.slow_write(group1[1], run_time=2.1)
        self.slow_write(group1[2], run_time=1.7)
        self.slow_write(group1[3], run_time=1.8)
        self.play(Write(eq4), Circumscribe(eq4, color=self.COLOR_MAIN, fade_out=True), run_time=1.7)
        self.wait(1.0)
        self.clear_board()

        eq5 = MathTex(r"-32v+62u=-200").scale(1.04)
        eq5.set_color_by_tex("u", self.COLOR_PAIR)
        eq5.set_color_by_tex("v", self.COLOR_OTHER)
        eq6 = MathTex(r"v=18-u").scale(1.04)
        eq6.set_color_by_tex("v", self.COLOR_OTHER)
        eq6.set_color_by_tex("u", self.COLOR_PAIR)
        eq7 = MathTex(r"-32(18-u)+62u=-200").scale(1.02)
        eq7.set_color_by_tex("u", self.COLOR_PAIR)
        eq8 = MathTex(r"-576+32u+62u=-200").scale(1.02)
        eq8.set_color_by_tex("u", self.COLOR_PAIR)
        eq9 = MathTex(r"94u=376").scale(1.10)
        eq9.set_color_by_tex("u", self.COLOR_PAIR)
        eq10 = MathTex(r"u=4,\qquad v=14").scale(1.12)
        eq10.set_color_by_tex("u", self.COLOR_PAIR)
        eq10.set_color_by_tex("v", self.COLOR_OTHER)

        group2 = VGroup(eq5, eq6, eq7, eq8, eq9, eq10).arrange(DOWN, buff=0.28).move_to(ORIGIN)

        self.slow_write(group2[0], run_time=1.6)
        self.slow_write(group2[1], run_time=1.5)
        self.slow_write(group2[2], run_time=1.8)
        self.slow_write(group2[3], run_time=1.7)
        self.slow_write(group2[4], run_time=1.5)
        self.play(Write(eq10), Circumscribe(eq10, color=self.COLOR_ACCENT, fade_out=True), run_time=1.9)
        self.wait(1.1)
        self.clear_board()

    def compute_k_board(self):
        title = Tex("Conclusion", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Now return to the pairwise-product formula.", color=self.COLOR_NOTE).scale(0.60)
        eq1 = MathTex(r"k=-32+uv+w").scale(1.06)
        eq1.set_color_by_tex("k", self.COLOR_ACCENT)
        eq1.set_color_by_tex("u", self.COLOR_PAIR)
        eq1.set_color_by_tex("v", self.COLOR_OTHER)
        eq1.set_color_by_tex("w", self.COLOR_MAIN)

        eq2 = MathTex(r"k=-32+4\cdot 14+62").scale(1.08)
        eq2.set_color_by_tex("k", self.COLOR_ACCENT)
        eq2.set_color_by_tex("4", self.COLOR_PAIR)
        eq2.set_color_by_tex("14", self.COLOR_OTHER)
        eq2.set_color_by_tex("62", self.COLOR_MAIN)

        final_answer = MathTex(r"k=86").scale(1.34)
        final_answer.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, eq1, eq2, final_answer).arrange(DOWN, buff=0.32).move_to(ORIGIN)
        final_answer.shift(0.12 * DOWN)
        final_frame = SurroundingRectangle(
            final_answer,
            color=self.COLOR_ACCENT,
            buff=0.24,
            stroke_width=3.0,
            corner_radius=0.12,
        )
        glow_box = SurroundingRectangle(
            final_answer,
            color=YELLOW,
            buff=0.34,
            stroke_width=8.0,
            stroke_opacity=0.18,
            corner_radius=0.18,
        )

        self.slow_write(group[0], run_time=1.1)
        self.slow_write(group[1], run_time=1.4)
        self.slow_write(group[2], run_time=1.7)
        self.slow_write(group[3], run_time=1.8)
        self.slow_write(group[4], run_time=1.6)
        self.play(FadeIn(glow_box, scale=0.92), Create(final_frame), run_time=1.8)
        self.wait(2.5)

    def celebration_fadeout(self):
        colors = [YELLOW, BLUE_B, GREEN_B, RED_B, PURPLE_B]
        rng = np.random.default_rng(11)
        for i in range(10):
            cx = float(rng.uniform(-6.0, 6.0))
            cy = float(rng.uniform(-3.0, 3.1))
            center = np.array([cx, cy, 0.0])
            color = colors[i % len(colors)]
            rays = VGroup(
                *[
                    Line(center, center + 0.8 * rotate_vector(RIGHT, a), color=color, stroke_width=2.5)
                    for a in np.linspace(0, TAU, 14, endpoint=False)
                ]
            )
            sparks = VGroup(*[Dot(ray.get_end(), color=color, radius=0.035) for ray in rays])
            burst = VGroup(rays, sparks)
            self.play(
                LaggedStart(*[Create(ray) for ray in rays], lag_ratio=0.03),
                LaggedStart(*[FadeIn(dot, scale=0.4) for dot in sparks], lag_ratio=0.03),
                run_time=0.48,
            )
            self.play(FadeOut(burst, scale=1.18), run_time=0.28)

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
            FadeOut(visible, run_time=3.0),
            fade_layer.animate.set_fill(opacity=1.0),
            run_time=3.0,
        )
        self.wait(0.8)
