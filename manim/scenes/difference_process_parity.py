from manim import *
from pathlib import Path
import numpy as np


class DifferenceProcessParity(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_SOFT = "#90BE6D"
    COLOR_WARN = "#F4A261"
    COLOR_ALERT = "#FF6B6B"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.45)
        self.wait(0.45)

    def clear_board(self):
        foreground = [mob for mob in self.mobjects if mob not in self.bg_glows]
        if foreground:
            self.play(FadeOut(Group(*foreground)), run_time=0.95)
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
        self.bg_glows = VGroup(glow_left, glow_right)
        self.add(self.bg_glows)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def make_number_row(self, values, highlight=None):
        cells = VGroup()
        for i, value in enumerate(values):
            color = self.COLOR_MAIN
            if highlight is not None and i in highlight:
                color = self.COLOR_WARN
            box = RoundedRectangle(
                corner_radius=0.12,
                width=0.82,
                height=0.54,
                stroke_color=color,
                stroke_width=2.0,
            )
            box.set_fill("#111827", opacity=0.82)
            label = MathTex(str(value)).scale(0.64).set_color(color)
            cell = VGroup(box, label)
            label.move_to(box.get_center())
            cells.add(cell)
        cells.arrange(RIGHT, buff=0.12)
        return cells

    def make_sum_panel(self, expression, parity_word, parity_color):
        title = Tex("Sum", color=self.COLOR_NOTE).scale(0.42)
        expr = MathTex(expression).scale(0.76)
        parity_tag = RoundedRectangle(
            corner_radius=0.10,
            width=1.30,
            height=0.40,
            stroke_color=parity_color,
            stroke_width=1.8,
        )
        parity_tag.set_fill("#0F172A", opacity=0.95)
        parity = Tex(parity_word, color=parity_color).scale(0.44).move_to(parity_tag.get_center())
        tag = VGroup(parity_tag, parity)
        body = VGroup(title, expr, tag).arrange(DOWN, buff=0.12)
        frame = RoundedRectangle(
            corner_radius=0.14,
            width=3.80,
            height=1.86,
            stroke_color=GRAY_C,
            stroke_opacity=0.45,
        )
        frame.set_fill("#111827", opacity=0.78)
        body.move_to(frame.get_center())
        return VGroup(frame, body)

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
                run_time=0.45,
            )
            self.play(FadeOut(burst, scale=1.18), run_time=0.22)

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

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.visual_process_example()
        self.invariant_step()
        self.reduce_to_initial_sum()
        self.mod_four_analysis()
        self.final_conclusion()
        self.celebration_fadeout()

    def intro_problem(self):
        title = Tex("Difference Process Parity", color=BLUE_B).scale(0.98).to_edge(UP)
        lines = VGroup(
            Tex(r"Start with the set $\{1,2,\dots,n\}$.", color=self.COLOR_NOTE).scale(0.62),
            Tex(r"At each step, replace two integers $a\le b$ by $b-a$.", color=self.COLOR_NOTE).scale(0.60),
            Tex(r"Continue until only one integer remains.", color=self.COLOR_NOTE).scale(0.60),
            Tex(r"Determine its parity in terms of $n \pmod{4}$.", color=self.COLOR_ACCENT).scale(0.68),
        ).arrange(DOWN, buff=0.18)
        lines.next_to(title, DOWN, buff=0.34)

        self.play(FadeIn(title, shift=0.2 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.15), run_time=3.0)
        self.wait(1.4)
        self.clear_board()

    def visual_process_example(self):
        title = Tex("Two quick examples", color=self.COLOR_NOTE).to_edge(UP)
        subtitle = Tex(r"The final value changes, but its parity matches the initial sum.", color=self.COLOR_NOTE).scale(0.52)
        subtitle.next_to(title, DOWN, buff=0.16)

        board_frame = RoundedRectangle(
            corner_radius=0.18,
            width=6.4,
            height=2.9,
            stroke_color=GRAY_C,
            stroke_opacity=0.42,
        )
        board_frame.set_fill("#111827", opacity=0.30)
        board_frame.move_to(2.15 * LEFT + 0.30 * DOWN)

        row1 = self.make_number_row([1, 2, 3, 4, 5], highlight=[1, 4]).move_to(board_frame.get_center() + 0.20 * UP)
        row2 = self.make_number_row([1, 3, 4, 3], highlight=[1, 3]).move_to(row1)
        row3 = self.make_number_row([1, 4, 0], highlight=[0, 1]).move_to(row1)
        row4 = self.make_number_row([0, 3], highlight=[0, 1]).move_to(row1)
        row5 = self.make_number_row([3]).move_to(row1)

        op1 = MathTex(r"2,5\mapsto 5-2=3").scale(0.66).set_color(self.COLOR_WARN)
        op2 = MathTex(r"3,3\mapsto 3-3=0").scale(0.66).set_color(self.COLOR_WARN)
        op3 = MathTex(r"1,4\mapsto 4-1=3").scale(0.66).set_color(self.COLOR_WARN)
        op4 = MathTex(r"0,3\mapsto 3-0=3").scale(0.66).set_color(self.COLOR_WARN)
        for op in [op1, op2, op3, op4]:
            op.move_to(board_frame.get_center() + 0.95 * DOWN)

        panel1 = self.make_sum_panel("1+2+3+4+5=15", "odd", self.COLOR_ALERT).move_to(3.85 * RIGHT + 0.95 * UP)
        panel2 = self.make_sum_panel("1+3+4+3=11", "odd", self.COLOR_ALERT).move_to(panel1)
        panel3 = self.make_sum_panel("1+4+0=5", "odd", self.COLOR_ALERT).move_to(panel1)
        panel4 = self.make_sum_panel("0+3=3", "odd", self.COLOR_ALERT).move_to(panel1)
        panel5 = self.make_sum_panel("3", "odd", self.COLOR_ALERT).move_to(panel1)

        invariant_badge = VGroup(
            Tex("same parity", color=self.COLOR_SOFT).scale(0.50),
            MathTex(r"\bmod 2").scale(0.70).set_color(self.COLOR_SOFT),
        ).arrange(DOWN, buff=0.06)
        invariant_frame = RoundedRectangle(
            corner_radius=0.12,
            width=1.85,
            height=0.95,
            stroke_color=self.COLOR_SOFT,
            stroke_width=2.0,
        )
        invariant_frame.set_fill("#0F172A", opacity=0.88)
        invariant_badge.move_to(invariant_frame.get_center())
        invariant_card = VGroup(invariant_frame, invariant_badge).move_to(3.85 * RIGHT + 1.10 * DOWN)

        example_label_1 = Tex(r"$n=5$", color=self.COLOR_MAIN).scale(0.62)
        example_label_1.next_to(board_frame, UP, buff=0.18).align_to(board_frame, LEFT)

        board_frame_2 = board_frame.copy().move_to(board_frame.get_center())
        row6_1 = self.make_number_row([1, 2, 3, 4, 5, 6, 7], highlight=[0, 6]).move_to(row1)
        row6_2 = self.make_number_row([2, 3, 4, 5, 6, 6], highlight=[0, 5]).move_to(row1)
        row6_3 = self.make_number_row([3, 4, 5, 6, 4], highlight=[0, 4]).move_to(row1)
        row6_4 = self.make_number_row([4, 5, 6, 1], highlight=[0, 3]).move_to(row1)
        row6_5 = self.make_number_row([5, 6, 3], highlight=[0, 2]).move_to(row1)
        row6_6 = self.make_number_row([6, 2], highlight=[0, 1]).move_to(row1)
        row6_7 = self.make_number_row([4]).move_to(row1)

        op6_1 = MathTex(r"1,7\mapsto 7-1=6").scale(0.66).set_color(self.COLOR_WARN).move_to(op1)
        op6_2 = MathTex(r"2,6\mapsto 6-2=4").scale(0.66).set_color(self.COLOR_WARN).move_to(op1)
        op6_3 = MathTex(r"3,4\mapsto 4-3=1").scale(0.66).set_color(self.COLOR_WARN).move_to(op1)
        op6_4 = MathTex(r"4,1\mapsto 4-1=3").scale(0.66).set_color(self.COLOR_WARN).move_to(op1)
        op6_5 = MathTex(r"5,3\mapsto 5-3=2").scale(0.66).set_color(self.COLOR_WARN).move_to(op1)
        op6_6 = MathTex(r"2,6\mapsto 6-2=4").scale(0.66).set_color(self.COLOR_WARN).move_to(op1)

        panel6_1 = self.make_sum_panel("1+2+3+4+5+6+7=28", "even", self.COLOR_SOFT).move_to(panel1)
        panel6_2 = self.make_sum_panel("2+3+4+5+6+6=26", "even", self.COLOR_SOFT).move_to(panel1)
        panel6_3 = self.make_sum_panel("3+4+5+6+4=22", "even", self.COLOR_SOFT).move_to(panel1)
        panel6_4 = self.make_sum_panel("4+5+6+1=16", "even", self.COLOR_SOFT).move_to(panel1)
        panel6_5 = self.make_sum_panel("5+6+3=14", "even", self.COLOR_SOFT).move_to(panel1)
        panel6_6 = self.make_sum_panel("6+2=8", "even", self.COLOR_SOFT).move_to(panel1)
        panel6_7 = self.make_sum_panel("4", "even", self.COLOR_SOFT).move_to(panel1)

        example_label_2 = Tex(r"$n=7$", color=self.COLOR_MAIN).scale(0.62)
        example_label_2.next_to(board_frame_2, UP, buff=0.18).align_to(board_frame_2, LEFT)

        parity_note_1 = Tex(r"$1+2+3+4+5=15$ is odd", color=self.COLOR_NOTE).scale(0.50)
        parity_note_1.next_to(invariant_card, DOWN, buff=0.28)
        parity_note_2 = Tex(r"$1+2+3+4+5+6+7=28$ is even", color=self.COLOR_NOTE).scale(0.50)
        parity_note_2.move_to(parity_note_1)

        self.play(FadeIn(title, shift=0.15 * DOWN), FadeIn(subtitle, shift=0.12 * DOWN), run_time=1.0)
        self.play(
            FadeIn(board_frame, scale=0.96),
            FadeIn(example_label_1, shift=0.08 * DOWN),
            FadeIn(row1, shift=0.10 * UP),
            FadeIn(panel1, shift=0.10 * LEFT),
            FadeIn(invariant_card, shift=0.10 * LEFT),
            FadeIn(parity_note_1, shift=0.08 * UP),
            run_time=1.2,
        )
        self.wait(0.6)

        self.play(
            FadeIn(op1, shift=0.05 * DOWN),
            ReplacementTransform(row1, row2),
            ReplacementTransform(panel1, panel2),
            run_time=1.7,
        )
        self.play(Circumscribe(panel2[1][2], color=self.COLOR_ALERT, fade_out=True), run_time=0.8)
        self.wait(0.35)

        self.play(
            FadeOut(op1, shift=0.05 * DOWN),
            FadeIn(op2, shift=0.05 * DOWN),
            ReplacementTransform(row2, row3),
            ReplacementTransform(panel2, panel3),
            run_time=1.7,
        )
        self.play(Circumscribe(panel3[1][2], color=self.COLOR_ALERT, fade_out=True), run_time=0.8)
        self.wait(0.35)

        self.play(
            FadeOut(op2, shift=0.05 * DOWN),
            FadeIn(op3, shift=0.05 * DOWN),
            ReplacementTransform(row3, row4),
            ReplacementTransform(panel3, panel4),
            run_time=1.7,
        )
        self.play(Circumscribe(panel4[1][2], color=self.COLOR_ALERT, fade_out=True), run_time=0.8)
        self.wait(0.35)

        self.play(
            FadeOut(op3, shift=0.05 * DOWN),
            FadeIn(op4, shift=0.05 * DOWN),
            ReplacementTransform(row4, row5),
            ReplacementTransform(panel4, panel5),
            run_time=1.7,
        )
        self.play(
            Circumscribe(panel5[1][2], color=self.COLOR_ALERT, fade_out=True),
            Circumscribe(invariant_card, color=self.COLOR_SOFT, fade_out=True),
            run_time=0.9,
        )
        self.play(FadeOut(op4, shift=0.05 * DOWN), run_time=0.5)
        self.wait(1.0)

        self.play(
            FadeOut(example_label_1, shift=0.08 * UP),
            FadeOut(parity_note_1, shift=0.08 * DOWN),
            ReplacementTransform(row5, row6_1),
            ReplacementTransform(panel5, panel6_1),
            FadeIn(example_label_2, shift=0.08 * DOWN),
            FadeIn(parity_note_2, shift=0.08 * UP),
            run_time=1.5,
        )
        self.wait(0.5)

        self.play(
            FadeIn(op6_1, shift=0.05 * DOWN),
            ReplacementTransform(row6_1, row6_2),
            ReplacementTransform(panel6_1, panel6_2),
            run_time=1.7,
        )
        self.play(Circumscribe(panel6_2[1][2], color=self.COLOR_SOFT, fade_out=True), run_time=0.8)
        self.wait(0.35)

        self.play(
            FadeOut(op6_1, shift=0.05 * DOWN),
            FadeIn(op6_2, shift=0.05 * DOWN),
            ReplacementTransform(row6_2, row6_3),
            ReplacementTransform(panel6_2, panel6_3),
            run_time=1.7,
        )
        self.play(Circumscribe(panel6_3[1][2], color=self.COLOR_SOFT, fade_out=True), run_time=0.8)
        self.wait(0.35)

        self.play(
            FadeOut(op6_2, shift=0.05 * DOWN),
            FadeIn(op6_3, shift=0.05 * DOWN),
            ReplacementTransform(row6_3, row6_4),
            ReplacementTransform(panel6_3, panel6_4),
            run_time=1.7,
        )
        self.play(Circumscribe(panel6_4[1][2], color=self.COLOR_SOFT, fade_out=True), run_time=0.8)
        self.wait(0.35)

        self.play(
            FadeOut(op6_3, shift=0.05 * DOWN),
            FadeIn(op6_4, shift=0.05 * DOWN),
            ReplacementTransform(row6_4, row6_5),
            ReplacementTransform(panel6_4, panel6_5),
            run_time=1.7,
        )
        self.play(Circumscribe(panel6_5[1][2], color=self.COLOR_SOFT, fade_out=True), run_time=0.8)
        self.wait(0.35)

        self.play(
            FadeOut(op6_4, shift=0.05 * DOWN),
            FadeIn(op6_5, shift=0.05 * DOWN),
            ReplacementTransform(row6_5, row6_6),
            ReplacementTransform(panel6_5, panel6_6),
            run_time=1.7,
        )
        self.play(Circumscribe(panel6_6[1][2], color=self.COLOR_SOFT, fade_out=True), run_time=0.8)
        self.wait(0.35)

        self.play(
            FadeOut(op6_5, shift=0.05 * DOWN),
            FadeIn(op6_6, shift=0.05 * DOWN),
            ReplacementTransform(row6_6, row6_7),
            ReplacementTransform(panel6_6, panel6_7),
            run_time=1.7,
        )
        self.play(
            Circumscribe(panel6_7[1][2], color=self.COLOR_SOFT, fade_out=True),
            Circumscribe(invariant_card, color=self.COLOR_SOFT, fade_out=True),
            run_time=0.9,
        )
        self.play(FadeOut(op6_6, shift=0.05 * DOWN), run_time=0.5)
        self.wait(1.5)
        self.clear_board()

    def invariant_step(self):
        title = Tex("Observe", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Let $S_j$ be the set after step $j$, and let $s_j$ be the sum of its elements.", color=self.COLOR_NOTE).scale(0.52)
        t2 = Tex(r"If $a\le b$ is replaced by $b-a$, then", color=self.COLOR_NOTE).scale(0.56)
        eq1 = MathTex(r"s_{j+1}=s_j-a-b+(b-a)").scale(0.94)
        eq1.set_color_by_tex("s_j", self.COLOR_MAIN)
        eq1.set_color_by_tex("s_{j+1}", self.COLOR_SOFT)
        eq1.set_color_by_tex("a", self.COLOR_WARN)
        eq1.set_color_by_tex("b", self.COLOR_ACCENT)

        eq2 = MathTex(r"s_{j+1}=s_j-2a").scale(1.04)
        eq2.set_color_by_tex("s_j", self.COLOR_MAIN)
        eq2.set_color_by_tex("s_{j+1}", self.COLOR_SOFT)
        eq2.set_color_by_tex("2a", self.COLOR_WARN)

        eq3 = MathTex(r"s_{j+1}\equiv s_j\pmod{2}").scale(1.08)
        eq3.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, t2, eq1, eq2, eq3).arrange(DOWN, buff=0.20).move_to(ORIGIN)
        group.shift(0.10 * DOWN)

        self.slow_write(group[0], run_time=1.1)
        self.slow_write(group[1], run_time=1.8)
        self.slow_write(group[2], run_time=1.3)
        self.slow_write(group[3], run_time=2.0)
        self.pulse_tex(eq1, "a", self.COLOR_WARN, run_time=0.6)
        self.pulse_tex(eq1, "b", self.COLOR_ACCENT, run_time=0.6)
        self.slow_write(group[4], run_time=1.8)
        self.play(Write(eq3), Circumscribe(eq3, color=self.COLOR_ACCENT, fade_out=True), run_time=1.9)
        self.wait(1.4)
        self.clear_board()

    def reduce_to_initial_sum(self):
        title = Tex("Therefore", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"The parity of the sum never changes.", color=self.COLOR_NOTE).scale(0.56)
        t2 = Tex(r"At the end, only one integer remains.", color=self.COLOR_NOTE).scale(0.56)
        eq1 = MathTex(r"\text{final number}\equiv s_0 \pmod{2}").scale(1.02)
        eq1.set_color_by_tex("final number", self.COLOR_MAIN)
        eq1.set_color_by_tex("s_0", self.COLOR_SOFT)

        t3 = Tex(r"Initially, the set is $\{1,2,\dots,n\}$, so", color=self.COLOR_NOTE).scale(0.54)
        eq2 = MathTex(r"s_0=1+2+\cdots+n").scale(1.04)
        eq2.set_color_by_tex("s_0", self.COLOR_SOFT)
        eq2.set_color_by_tex("1+2+\\cdots+n", self.COLOR_ACCENT)

        eq3 = MathTex(r"\text{final parity}=\text{parity of }\bigl(1+2+\cdots+n\bigr)").scale(0.92)
        eq3.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, t2, eq1, t3, eq2, eq3).arrange(DOWN, buff=0.18).move_to(ORIGIN)
        group.shift(0.10 * DOWN)

        self.slow_write(group[0], run_time=1.1)
        self.slow_write(group[1], run_time=1.5)
        self.slow_write(group[2], run_time=1.4)
        self.slow_write(group[3], run_time=1.9)
        self.pulse_tex(eq1, "s_0", self.COLOR_SOFT, run_time=0.7)
        self.slow_write(group[4], run_time=1.5)
        self.slow_write(group[5], run_time=1.6)
        self.play(Write(eq3), Circumscribe(eq3, color=self.COLOR_ACCENT, fade_out=True), run_time=2.0)
        self.wait(1.4)
        self.clear_board()

    def mod_four_analysis(self):
        title = Tex("Modulo $4$", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"The sum of any four consecutive integers is even:", color=self.COLOR_NOTE).scale(0.56)
        eq1 = MathTex(r"(4k+1)+(4k+2)+(4k+3)+(4k+4)").scale(0.90)
        eq1.set_color(self.COLOR_MAIN)

        eq2 = MathTex(r"(4k+1)+(4k+2)+(4k+3)+(4k+4)=16k+10").scale(0.88)
        eq2.set_color_by_tex("16k+10", self.COLOR_WARN)

        eq3 = MathTex(r"16k+10\equiv 0\pmod{2}").scale(0.98)
        eq3.set_color(self.COLOR_SOFT)

        t2 = Tex(r"So the parity depends only on $n \pmod{4}$.", color=self.COLOR_NOTE).scale(0.54)

        table = MathTable(
            [
                [r"0", r"0", r"even"],
                [r"1", r"1", r"odd"],
                [r"2", r"1+2=3", r"odd"],
                [r"3", r"1+2+3=6", r"even"],
            ],
            col_labels=[
                MathTex(r"n\bmod 4"),
                Tex("last block"),
                Tex("parity"),
            ],
            include_outer_lines=True,
            line_config={"stroke_color": GRAY_C, "stroke_opacity": 0.5},
        ).scale(0.52)
        table.get_rows()[0].set_color(self.COLOR_NOTE)
        table.get_columns()[2].set_color(self.COLOR_ACCENT)
        table.get_columns()[0].set_color(self.COLOR_MAIN)

        top = VGroup(t1, eq1, eq2, eq3, t2).arrange(DOWN, buff=0.18)
        top.next_to(title, DOWN, buff=0.26)
        table.next_to(top, DOWN, buff=0.36)

        self.slow_write(title, run_time=1.1)
        self.slow_write(t1, run_time=1.5)
        self.slow_write(eq1, run_time=1.7)
        self.slow_write(eq2, run_time=2.0)
        self.play(Write(eq3), Circumscribe(eq3, color=self.COLOR_SOFT, fade_out=True), run_time=1.8)
        self.slow_write(t2, run_time=1.4)
        self.play(FadeIn(table, shift=0.12 * UP), run_time=1.4)
        self.play(Circumscribe(table.get_columns()[2], color=self.COLOR_ACCENT, fade_out=True), run_time=1.0)
        self.wait(1.4)
        self.clear_board()

        title2 = Tex("The four cases", color=self.COLOR_NOTE).to_edge(UP)
        conclusion = VGroup(
            MathTex(r"n\equiv 0 \pmod{4}\Rightarrow \text{even}").scale(0.84),
            MathTex(r"n\equiv 1 \pmod{4}\Rightarrow \text{odd}").scale(0.84),
            MathTex(r"n\equiv 2 \pmod{4}\Rightarrow \text{odd}").scale(0.84),
            MathTex(r"n\equiv 3 \pmod{4}\Rightarrow \text{even}").scale(0.84),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        conclusion.set_color(self.COLOR_ACCENT)

        summary = Tex(r"So the answer depends only on $n \pmod{4}$.", color=self.COLOR_NOTE).scale(0.56)
        board2 = VGroup(title2, conclusion, summary).arrange(DOWN, buff=0.34).move_to(ORIGIN)

        self.slow_write(title2, run_time=1.0)
        self.play(FadeIn(conclusion, shift=0.12 * UP), Circumscribe(conclusion, color=self.COLOR_ACCENT, fade_out=True), run_time=2.2)
        self.slow_write(summary, run_time=1.4)
        self.wait(1.6)
        self.clear_board()

    def final_conclusion(self):
        title = Tex("Conclusion", color=BLUE_B).scale(0.98).to_edge(UP)
        t1 = Tex(r"The last integer has the same parity as $1+2+\cdots+n$.", color=self.COLOR_NOTE).scale(0.56)
        lead = Tex("Hence", color=self.COLOR_NOTE).scale(0.56)
        box_eq = VGroup(
            MathTex(r"n\equiv 0 \text{ or } 3 \pmod{4}\ \Longrightarrow\ \text{even}").scale(0.84),
            MathTex(r"n\equiv 1 \text{ or } 2 \pmod{4}\ \Longrightarrow\ \text{odd}").scale(0.84),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        box_eq.set_color(self.COLOR_ACCENT)

        result_group = VGroup(lead, box_eq).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(ORIGIN)
        frame = SurroundingRectangle(
            result_group,
            color=self.COLOR_ACCENT,
            buff=0.22,
            stroke_width=3.0,
            corner_radius=0.14,
        )
        glow = SurroundingRectangle(
            result_group,
            color=YELLOW,
            buff=0.34,
            stroke_width=8.0,
            stroke_opacity=0.16,
            corner_radius=0.22,
        )

        group = VGroup(title, t1, result_group).arrange(DOWN, buff=0.34).move_to(ORIGIN)
        glow.move_to(result_group)
        frame.move_to(result_group)

        self.slow_write(group[0], run_time=1.1)
        self.slow_write(group[1], run_time=1.6)
        self.play(FadeIn(result_group, shift=0.12 * UP), run_time=1.8)
        self.play(FadeIn(glow, scale=0.92), Create(frame), run_time=2.2)
        self.wait(2.4)
