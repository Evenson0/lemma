from manim import *
from pathlib import Path
import numpy as np


class DifferenceProcessMod4Parity(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_SOFT = "#90BE6D"
    COLOR_WARN = "#F4A261"
    COLOR_ALERT = "#FF6B6B"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.65)
        self.wait(0.65)

    def clear_board(self):
        foreground = [mob for mob in self.mobjects if mob not in self.bg_mobjects]
        if foreground:
            self.play(FadeOut(Group(*foreground)), run_time=1.15)
        self.play(self.camera.frame.animate.scale(1.0).move_to(ORIGIN), run_time=0.45)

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
        self.bg_mobjects = [glow_left, glow_right]
        self.add(glow_left, glow_right)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def make_number_row(self, values, highlight=None):
        cells = VGroup()
        for i, value in enumerate(values):
            color = self.COLOR_MAIN
            if highlight and i in highlight:
                color = self.COLOR_WARN
            box = RoundedRectangle(
                corner_radius=0.12,
                width=0.78,
                height=0.54,
                stroke_color=color,
                stroke_width=2.0,
            )
            box.set_fill("#111827", opacity=0.82)
            label = MathTex(str(value)).scale(0.62).set_color(color)
            label.move_to(box.get_center())
            cells.add(VGroup(box, label))
        cells.arrange(RIGHT, buff=0.12)
        return cells

    def make_sum_panel(self, expression, parity_word, parity_color):
        title = Tex("Sum", color=self.COLOR_NOTE).scale(0.42)
        expr = MathTex(expression).scale(0.72)
        parity = Tex(parity_word, color=parity_color).scale(0.48)
        tag = RoundedRectangle(
            corner_radius=0.10,
            width=1.25,
            height=0.40,
            stroke_color=parity_color,
            stroke_width=1.8,
        )
        tag.set_fill("#0F172A", opacity=0.95)
        parity.move_to(tag.get_center())
        body = VGroup(title, expr, VGroup(tag, parity)).arrange(DOWN, buff=0.12)
        frame = RoundedRectangle(
            corner_radius=0.14,
            width=3.65,
            height=1.75,
            stroke_color=GRAY_C,
            stroke_opacity=0.45,
        )
        frame.set_fill("#111827", opacity=0.78)
        body.move_to(frame.get_center())
        return VGroup(frame, body)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.problem_board()
        self.short_simulation()
        self.solution_invariant()
        self.solution_initial_sum()
        self.solution_mod_four()
        self.conclusion()

    def problem_board(self):
        title = Tex("Problem", color=BLUE_B).scale(1.04).to_edge(UP)
        lines = VGroup(
            Tex(r"We begin with the set of integers $\{1,2,\dots,n\}$.", color=self.COLOR_NOTE).scale(0.60),
            Tex(r"At each step, choose two integers $a\le b$ from the current set.", color=self.COLOR_NOTE).scale(0.58),
            Tex(r"Replace them with the single integer $b-a$.", color=self.COLOR_NOTE).scale(0.58),
            Tex(r"Repeated values may occur.", color=self.COLOR_NOTE).scale(0.56),
            Tex(r"Continue until only one integer remains.", color=self.COLOR_NOTE).scale(0.58),
            Tex(r"Determine whether this final integer is odd or even,", color=self.COLOR_ACCENT).scale(0.64),
            MathTex(r"\text{depending on } n \pmod 4.").scale(0.82).set_color(self.COLOR_ACCENT),
        ).arrange(DOWN, buff=0.24)
        lines.next_to(title, DOWN, buff=0.38)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.16), run_time=6.4)
        self.wait(2.3)
        self.clear_board()

    def short_simulation(self):
        title = Tex("Problem", color=BLUE_B).scale(1.00).to_edge(UP)
        subtitle = Tex(r"Two small runs show the operation before the proof starts.", color=self.COLOR_NOTE).scale(0.52)
        subtitle.next_to(title, DOWN, buff=0.22)

        board_frame = RoundedRectangle(
            corner_radius=0.18,
            width=6.55,
            height=2.80,
            stroke_color=GRAY_C,
            stroke_opacity=0.42,
        )
        board_frame.set_fill("#111827", opacity=0.30)
        board_frame.move_to(1.95 * LEFT + 0.20 * DOWN)

        rows = [
            self.make_number_row([1, 2, 3, 4, 5], highlight=[1, 4]),
            self.make_number_row([1, 3, 4, 3], highlight=[1, 3]),
            self.make_number_row([1, 4, 0], highlight=[0, 1]),
            self.make_number_row([0, 3], highlight=[0, 1]),
            self.make_number_row([3]),
        ]
        for row in rows:
            row.move_to(board_frame.get_center() + 0.16 * UP)

        operations = [
            MathTex(r"2,5\mapsto 5-2=3"),
            MathTex(r"3,3\mapsto 3-3=0"),
            MathTex(r"1,4\mapsto 4-1=3"),
            MathTex(r"0,3\mapsto 3-0=3"),
        ]
        for op in operations:
            op.scale(0.66).set_color(self.COLOR_WARN)
            op.move_to(board_frame.get_center() + 0.88 * DOWN)

        panels = [
            self.make_sum_panel("1+2+3+4+5=15", "odd", self.COLOR_ALERT),
            self.make_sum_panel("1+3+4+3=11", "odd", self.COLOR_ALERT),
            self.make_sum_panel("1+4+0=5", "odd", self.COLOR_ALERT),
            self.make_sum_panel("0+3=3", "odd", self.COLOR_ALERT),
            self.make_sum_panel("3", "odd", self.COLOR_ALERT),
        ]
        for panel in panels:
            panel.move_to(3.85 * RIGHT + 0.20 * DOWN)

        label = Tex(r"$n=5$", color=self.COLOR_MAIN).scale(0.62)
        label.next_to(board_frame, UP, buff=0.18).align_to(board_frame, LEFT)

        rows_even = [
            self.make_number_row([1, 2, 3, 4, 5, 6, 7], highlight=[0, 6]),
            self.make_number_row([2, 3, 4, 5, 6, 6], highlight=[0, 5]),
            self.make_number_row([3, 4, 5, 6, 4], highlight=[0, 4]),
            self.make_number_row([4, 5, 6, 1], highlight=[0, 3]),
            self.make_number_row([5, 6, 3], highlight=[0, 2]),
            self.make_number_row([6, 2], highlight=[0, 1]),
            self.make_number_row([4]),
        ]
        for row in rows_even:
            row.move_to(board_frame.get_center() + 0.16 * UP)

        operations_even = [
            MathTex(r"1,7\mapsto 7-1=6"),
            MathTex(r"2,6\mapsto 6-2=4"),
            MathTex(r"3,4\mapsto 4-3=1"),
            MathTex(r"4,1\mapsto 4-1=3"),
            MathTex(r"5,3\mapsto 5-3=2"),
            MathTex(r"2,6\mapsto 6-2=4"),
        ]
        for op in operations_even:
            op.scale(0.66).set_color(self.COLOR_WARN)
            op.move_to(board_frame.get_center() + 0.88 * DOWN)

        panels_even = [
            self.make_sum_panel("1+2+3+4+5+6+7=28", "even", self.COLOR_SOFT),
            self.make_sum_panel("2+3+4+5+6+6=26", "even", self.COLOR_SOFT),
            self.make_sum_panel("3+4+5+6+4=22", "even", self.COLOR_SOFT),
            self.make_sum_panel("4+5+6+1=16", "even", self.COLOR_SOFT),
            self.make_sum_panel("5+6+3=14", "even", self.COLOR_SOFT),
            self.make_sum_panel("6+2=8", "even", self.COLOR_SOFT),
            self.make_sum_panel("4", "even", self.COLOR_SOFT),
        ]
        for panel in panels_even:
            panel.move_to(3.85 * RIGHT + 0.20 * DOWN)

        label_even = Tex(r"$n=7$", color=self.COLOR_MAIN).scale(0.62)
        label_even.next_to(board_frame, UP, buff=0.18).align_to(board_frame, LEFT)

        self.play(FadeIn(title, shift=0.15 * DOWN), FadeIn(subtitle, shift=0.10 * DOWN), run_time=1.2)
        self.play(
            FadeIn(board_frame, scale=0.96),
            FadeIn(label, shift=0.08 * DOWN),
            FadeIn(rows[0], shift=0.10 * UP),
            FadeIn(panels[0], shift=0.10 * LEFT),
            run_time=1.5,
        )
        self.wait(1.0)

        current_row = rows[0]
        current_panel = panels[0]
        current_op = None
        for i, op in enumerate(operations):
            animations = [
                ReplacementTransform(current_row, rows[i + 1]),
                ReplacementTransform(current_panel, panels[i + 1]),
                FadeIn(op, shift=0.05 * DOWN),
            ]
            if current_op is not None:
                animations.append(FadeOut(current_op, shift=0.05 * DOWN))
            self.play(*animations, run_time=2.1)
            self.wait(0.55)
            current_row = rows[i + 1]
            current_panel = panels[i + 1]
            current_op = op

        bridge = Tex(r"Now compare with an even initial sum.", color=self.COLOR_NOTE).scale(0.54)
        bridge.next_to(board_frame, DOWN, buff=0.26)
        self.play(FadeOut(current_op), FadeIn(bridge, shift=0.08 * UP), run_time=1.0)
        self.wait(1.3)
        self.play(
            FadeOut(bridge, shift=0.08 * DOWN),
            ReplacementTransform(label, label_even),
            ReplacementTransform(current_row, rows_even[0]),
            ReplacementTransform(current_panel, panels_even[0]),
            run_time=1.7,
        )
        self.wait(1.0)

        current_row = rows_even[0]
        current_panel = panels_even[0]
        current_op = None
        for i, op in enumerate(operations_even):
            animations = [
                ReplacementTransform(current_row, rows_even[i + 1]),
                ReplacementTransform(current_panel, panels_even[i + 1]),
                FadeIn(op, shift=0.05 * DOWN),
            ]
            if current_op is not None:
                animations.append(FadeOut(current_op, shift=0.05 * DOWN))
            self.play(*animations, run_time=2.1)
            self.wait(0.55)
            current_row = rows_even[i + 1]
            current_panel = panels_even[i + 1]
            current_op = op

        final_note = Tex(r"The final value depends on the choices; its parity does not.", color=self.COLOR_NOTE).scale(0.54)
        final_note.next_to(board_frame, DOWN, buff=0.24)
        self.play(FadeOut(current_op), FadeIn(final_note, shift=0.08 * UP), run_time=1.1)
        self.wait(2.2)
        self.clear_board()

    def solution_invariant(self):
        title = Tex("Solution", color=BLUE_B).scale(1.02).to_edge(UP)
        t1 = Tex(r"Let $S_j$ be the set at step $j$, and let $s_j$ be the sum of its elements.", color=self.COLOR_NOTE).scale(0.56)
        t2 = Tex(r"Suppose $S_{j+1}$ is obtained by replacing $a\le b$ with $b-a$.", color=self.COLOR_NOTE).scale(0.56)
        eq1 = MathTex(r"s_{j+1}=s_j-a-b+(b-a)").scale(1.02)
        eq2 = MathTex(r"s_{j+1}=s_j-2a").scale(1.10)
        eq3 = MathTex(r"s_{j+1}\equiv s_j \pmod 2").scale(1.12)
        eq3.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, t2, eq1, eq2, eq3).arrange(DOWN, buff=0.34).move_to(ORIGIN)
        group.shift(0.05 * DOWN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.7)
        self.slow_write(group[2], run_time=1.7)
        self.slow_write(group[3], run_time=2.0)
        self.slow_write(group[4], run_time=1.6)
        self.play(Write(eq3), Circumscribe(eq3, color=self.COLOR_ACCENT, fade_out=True), run_time=2.6)
        self.wait(2.2)
        self.clear_board()

    def solution_initial_sum(self):
        t1 = Tex(r"So the parity of the total sum is invariant.", color=self.COLOR_NOTE).scale(0.62)
        t2 = Tex(r"At the end only one integer remains.", color=self.COLOR_NOTE).scale(0.60)
        t3 = Tex(r"Its parity is therefore the parity of the initial sum.", color=self.COLOR_NOTE).scale(0.60)
        eq1 = MathTex(r"1+2+\cdots+n=\frac{n(n+1)}{2}").scale(1.16)
        eq1.set_color_by_tex(r"\frac{n(n+1)}{2}", self.COLOR_ACCENT)
        t4 = Tex(r"It remains only to examine this expression modulo $2$.", color=self.COLOR_NOTE).scale(0.60)

        group = VGroup(t1, t2, t3, eq1, t4).arrange(DOWN, buff=0.40).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.5)
        self.slow_write(group[1], run_time=1.5)
        self.slow_write(group[2], run_time=1.6)
        self.slow_write(group[3], run_time=2.0)
        self.pulse_tex(eq1, r"\frac{n(n+1)}{2}", self.COLOR_ACCENT, run_time=0.7)
        self.slow_write(group[4], run_time=1.6)
        self.wait(2.2)
        self.clear_board()

    def solution_mod_four(self):
        cases1 = VGroup(
            MathTex(r"n=4k \quad \Longrightarrow \quad \frac{n(n+1)}{2}=2k(4k+1)").scale(0.94),
            Tex(r"which is even.", color=self.COLOR_SOFT).scale(0.58),
            MathTex(r"n=4k+1 \quad \Longrightarrow \quad \frac{n(n+1)}{2}=(4k+1)(2k+1)").scale(0.94),
            Tex(r"which is odd.", color=self.COLOR_ALERT).scale(0.58),
        ).arrange(DOWN, buff=0.34)
        cases1.move_to(ORIGIN)

        self.slow_write(cases1[0], run_time=2.0)
        self.play(FadeIn(cases1[1], shift=0.06 * UP), Circumscribe(cases1[0], color=self.COLOR_SOFT, fade_out=True), run_time=1.9)
        self.wait(0.8)
        self.slow_write(cases1[2], run_time=2.0)
        self.play(FadeIn(cases1[3], shift=0.06 * UP), Circumscribe(cases1[2], color=self.COLOR_ALERT, fade_out=True), run_time=1.9)
        self.wait(2.1)
        self.clear_board()

        cases2 = VGroup(
            MathTex(r"n=4k+2 \quad \Longrightarrow \quad \frac{n(n+1)}{2}=(2k+1)(4k+3)").scale(0.94),
            Tex(r"which is odd.", color=self.COLOR_ALERT).scale(0.58),
            MathTex(r"n=4k+3 \quad \Longrightarrow \quad \frac{n(n+1)}{2}=(4k+3)(2k+2)").scale(0.94),
            Tex(r"which is even.", color=self.COLOR_SOFT).scale(0.58),
        ).arrange(DOWN, buff=0.34)
        cases2.move_to(ORIGIN)

        self.slow_write(cases2[0], run_time=2.0)
        self.play(FadeIn(cases2[1], shift=0.06 * UP), Circumscribe(cases2[0], color=self.COLOR_ALERT, fade_out=True), run_time=1.9)
        self.wait(0.8)
        self.slow_write(cases2[2], run_time=2.0)
        self.play(FadeIn(cases2[3], shift=0.06 * UP), Circumscribe(cases2[2], color=self.COLOR_SOFT, fade_out=True), run_time=1.9)
        self.wait(2.1)
        self.clear_board()

    def conclusion(self):
        title = Tex("Conclusion", color=BLUE_B).scale(1.02).to_edge(UP)
        lead = Tex(r"Hence the final integer is", color=self.COLOR_NOTE).scale(0.64)

        answer = VGroup(
            Tex(r"even if $n\equiv 0,3 \pmod 4$", color=self.COLOR_SOFT).scale(0.70),
            Tex(r"odd if $n\equiv 1,2 \pmod 4$", color=self.COLOR_ALERT).scale(0.70),
        ).arrange(DOWN, buff=0.24)

        group = VGroup(title, lead, answer).arrange(DOWN, buff=0.44).move_to(ORIGIN)
        group.shift(0.05 * DOWN)

        final_frame = SurroundingRectangle(
            answer,
            color=self.COLOR_ACCENT,
            buff=0.24,
            stroke_width=3.0,
            corner_radius=0.12,
        )
        glow = SurroundingRectangle(
            answer,
            color=YELLOW,
            buff=0.34,
            stroke_width=8.0,
            stroke_opacity=0.18,
            corner_radius=0.18,
        )

        self.slow_write(title, run_time=1.0)
        self.slow_write(lead, run_time=1.2)
        self.slow_write(answer, run_time=2.2)
        self.play(FadeIn(glow, scale=0.92), Create(final_frame), run_time=2.0)
        self.wait(3.2)
