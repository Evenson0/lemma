from manim import *
from pathlib import Path
import numpy as np


class FibonacciNumberSolitaire(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_SOFT = "#90BE6D"
    COLOR_WARN = "#F4A261"
    COLOR_ALERT = "#FF6B6B"
    COLOR_PANEL = "#111827"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.55)
        self.wait(0.55)

    def clear_board(self):
        keep = set(getattr(self, "background_mobjects", []))
        visible = [mob for mob in self.mobjects if mob not in keep]
        if visible:
            self.play(FadeOut(Group(*visible)), run_time=1.05)
        self.play(self.camera.frame.animate.scale(1.0).move_to(ORIGIN), run_time=0.40)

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

    def make_set_row(self, values, highlight=None, missing=None):
        highlight = set(highlight or [])
        missing = set(missing or [])
        entries = sorted(set(values) | missing)
        cells = VGroup()
        for value in entries:
            is_missing = value in missing and value not in values
            color = self.COLOR_NOTE if is_missing else self.COLOR_MAIN
            if value in highlight:
                color = self.COLOR_WARN

            box = RoundedRectangle(
                corner_radius=0.12,
                width=0.72,
                height=0.52,
                stroke_color=color,
                stroke_width=2.0,
                stroke_opacity=0.35 if is_missing else 1.0,
            )
            box.set_fill(self.COLOR_PANEL, opacity=0.22 if is_missing else 0.82)
            label = MathTex(str(value)).scale(0.56).set_color(color)
            label.set_opacity(0.42 if is_missing else 1.0)
            label.move_to(box.get_center())
            cells.add(VGroup(box, label))
        cells.arrange(RIGHT, buff=0.12)
        return cells

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.problem_board()
        self.visual_simulation()
        self.fibonacci_invariant()
        self.bound_largest_element()
        self.no_consecutive_goal()
        self.local_simplification()
        self.conclusion()

    def problem_board(self):
        title = Tex("Problem", color=BLUE_B).scale(1.04).to_edge(UP)
        lines = VGroup(
            Tex(r"Start with a finite set $S$ of distinct integers.", color=self.COLOR_NOTE).scale(0.60),
            Tex(r"The smallest element is $0$, and the largest element is $n$.", color=self.COLOR_NOTE).scale(0.58),
            Tex(r"If $m,m+1\in S$ but $m+2\notin S$, make the move", color=self.COLOR_NOTE).scale(0.57),
            MathTex(r"m,\;m+1\longmapsto m+2").scale(1.02).set_color(self.COLOR_ACCENT),
            Tex(r"Show that the process can end with no consecutive integers,", color=self.COLOR_NOTE).scale(0.57),
            Tex(r"and with largest element either $n$ or $n+1$.", color=self.COLOR_ACCENT).scale(0.62),
        ).arrange(DOWN, buff=0.25)
        lines.next_to(title, DOWN, buff=0.36)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.16), run_time=6.2)
        self.wait(2.1)
        self.clear_board()

    def visual_simulation(self):
        title = Tex("Problem", color=BLUE_B).scale(1.00).to_edge(UP)
        subtitle = Tex(r"A short run shows what an allowed move does.", color=self.COLOR_NOTE).scale(0.54)
        subtitle.next_to(title, DOWN, buff=0.22)

        frame = RoundedRectangle(
            corner_radius=0.16,
            width=8.6,
            height=2.8,
            stroke_color=GRAY_C,
            stroke_opacity=0.42,
        )
        frame.set_fill(self.COLOR_PANEL, opacity=0.28)
        frame.move_to(0.25 * DOWN)

        rows = [
            self.make_set_row([0, 1, 3, 4, 6], highlight=[0, 1], missing=[2]),
            self.make_set_row([2, 3, 4, 6], highlight=[3, 4], missing=[5]),
            self.make_set_row([2, 5, 6], highlight=[5, 6], missing=[7]),
            self.make_set_row([2, 7]),
        ]
        for row in rows:
            row.move_to(frame.get_center() + 0.24 * UP)

        operations = [
            MathTex(r"0,1\mapsto 2"),
            MathTex(r"3,4\mapsto 5"),
            MathTex(r"5,6\mapsto 7"),
        ]
        for op in operations:
            op.scale(0.80).set_color(self.COLOR_WARN)
            op.move_to(frame.get_center() + 0.72 * DOWN)

        start_label = Tex(r"$S=\{0,1,3,4,6\}$, so $n=6$", color=self.COLOR_NOTE).scale(0.54)
        start_label.next_to(frame, UP, buff=0.20).align_to(frame, LEFT)
        final_label = Tex(r"Now the elements differ by at least $2$, and the largest is $7=n+1$.", color=self.COLOR_SOFT).scale(0.54)
        final_label.next_to(frame, DOWN, buff=0.22)

        self.play(FadeIn(title, shift=0.15 * DOWN), FadeIn(subtitle, shift=0.10 * DOWN), run_time=1.2)
        self.play(FadeIn(frame, scale=0.96), FadeIn(start_label, shift=0.08 * DOWN), FadeIn(rows[0], shift=0.10 * UP), run_time=1.4)
        self.wait(1.0)

        current_row = rows[0]
        current_op = None
        for i, op in enumerate(operations):
            animations = [ReplacementTransform(current_row, rows[i + 1]), FadeIn(op, shift=0.05 * DOWN)]
            if current_op is not None:
                animations.append(FadeOut(current_op, shift=0.05 * DOWN))
            self.play(*animations, run_time=2.0)
            self.wait(0.65)
            current_row = rows[i + 1]
            current_op = op

        self.play(FadeOut(current_op), FadeIn(final_label, shift=0.08 * UP), run_time=1.1)
        self.wait(2.1)
        self.clear_board()

    def fibonacci_invariant(self):
        title = Tex("Solution", color=BLUE_B).scale(1.02).to_edge(UP)
        t1 = Tex(r"Define the Fibonacci weight of a set by", color=self.COLOR_NOTE).scale(0.62)
        eq1 = MathTex(r"\Sigma(S)=\sum_{m\in S}F_m").scale(1.18)
        eq1.set_color_by_tex(r"\Sigma", self.COLOR_ACCENT)
        t2 = Tex(r"where $F_m$ is the $m$th Fibonacci number.", color=self.COLOR_NOTE).scale(0.58)
        t3 = Tex(r"The move mirrors the Fibonacci identity", color=self.COLOR_NOTE).scale(0.60)
        eq2 = MathTex(r"F_m+F_{m+1}=F_{m+2}").scale(1.16)
        eq2.set_color(self.COLOR_SOFT)
        t4 = Tex(r"So replacing $m,m+1$ by $m+2$ does not change $\Sigma(S)$.", color=self.COLOR_NOTE).scale(0.58)

        group = VGroup(title, t1, eq1, t2, t3, eq2, t4).arrange(DOWN, buff=0.30).move_to(ORIGIN)
        group.shift(0.04 * DOWN)

        self.slow_write(title, run_time=1.1)
        self.slow_write(t1, run_time=1.4)
        self.slow_write(eq1, run_time=1.8)
        self.slow_write(t2, run_time=1.4)
        self.slow_write(t3, run_time=1.3)
        self.play(Write(eq2), Circumscribe(eq2, color=self.COLOR_SOFT, fade_out=True), run_time=2.2)
        self.slow_write(t4, run_time=1.9)
        self.wait(2.0)
        self.clear_board()

    def bound_largest_element(self):
        t1 = Tex(r"Let $N_k$ be the largest element after $k$ steps.", color=self.COLOR_NOTE).scale(0.60)
        t2 = Tex(r"Each move replaces two integers by a larger one, so the maximum never decreases.", color=self.COLOR_NOTE).scale(0.54)
        eq1 = MathTex(r"n\le N_k").scale(1.12).set_color(self.COLOR_ACCENT)

        first = VGroup(t1, t2, eq1).arrange(DOWN, buff=0.34).move_to(ORIGIN)
        self.slow_write(t1, run_time=1.6)
        self.slow_write(t2, run_time=2.0)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_ACCENT, fade_out=True), run_time=2.0)
        self.wait(2.0)
        self.clear_board()

        eq2 = MathTex(r"F_{N_k}\le \Sigma(S_k)=\Sigma(S)").scale(1.02)
        eq2.set_color_by_tex(r"F_{N_k}", self.COLOR_SOFT)
        eq3 = MathTex(r"\Sigma(S)\le \sum_{m=0}^{n}F_m=F_{n+2}-1").scale(1.00)
        eq3.set_color_by_tex(r"F_{n+2}-1", self.COLOR_WARN)
        eq4 = MathTex(r"F_{N_k}\le F_{n+2}-1 < F_{n+2}").scale(1.04)
        eq4.set_color_by_tex(r"F_{n+2}", self.COLOR_WARN)
        t3 = Tex(r"Since Fibonacci numbers are increasing, this implies", color=self.COLOR_NOTE).scale(0.58)
        eq5 = MathTex(r"N_k<n+2,\qquad\text{hence}\qquad N_k\le n+1.").scale(1.00)
        eq5.set_color(self.COLOR_ACCENT)

        second = VGroup(eq2, eq3, eq4, t3, eq5).arrange(DOWN, buff=0.34).move_to(ORIGIN)
        self.slow_write(eq2, run_time=2.0)
        self.slow_write(eq3, run_time=2.2)
        self.slow_write(eq4, run_time=2.0)
        self.slow_write(t3, run_time=1.5)
        self.play(Write(eq5), Circumscribe(eq5, color=self.COLOR_ACCENT, fade_out=True), run_time=2.3)
        self.wait(2.0)
        self.clear_board()

    def no_consecutive_goal(self):
        t1 = Tex(r"Therefore the largest element in any terminal position is", color=self.COLOR_NOTE).scale(0.60)
        eq1 = MathTex(r"n\quad\text{or}\quad n+1.").scale(1.16).set_color(self.COLOR_ACCENT)
        t2 = Tex(r"It remains to show that we can reach a terminal position.", color=self.COLOR_NOTE).scale(0.60)
        t3 = Tex(r"That means reaching a set with no consecutive integers.", color=self.COLOR_NOTE).scale(0.60)

        group = VGroup(t1, eq1, t2, t3).arrange(DOWN, buff=0.38).move_to(ORIGIN)
        self.slow_write(t1, run_time=1.7)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_ACCENT, fade_out=True), run_time=2.0)
        self.slow_write(t2, run_time=1.8)
        self.slow_write(t3, run_time=1.7)
        self.wait(2.0)
        self.clear_board()

    def local_simplification(self):
        t1 = Tex(r"Suppose a maximal block of consecutive integers appears in $S$:", color=self.COLOR_NOTE).scale(0.56)
        eq1 = MathTex(r"r,r+1,\dots,r+\ell\in S,\qquad r+\ell+1\notin S.").scale(0.92)
        eq1.set_color_by_tex(r"r+\ell+1", self.COLOR_WARN)

        moves = VGroup(
            MathTex(r"r+\ell-1,\;r+\ell\longmapsto r+\ell+1").scale(0.86),
            MathTex(r"r+\ell-3,\;r+\ell-2\longmapsto r+\ell-1").scale(0.86),
            MathTex(r"\text{and continue in the same way.}").scale(0.86),
        ).arrange(DOWN, buff=0.24)
        moves.set_color(self.COLOR_NOTE)
        moves[0].set_color(self.COLOR_WARN)
        moves[1].set_color(self.COLOR_WARN)

        t2 = Tex(r"So any block of consecutive integers can be shortened.", color=self.COLOR_SOFT).scale(0.60)
        board = VGroup(t1, eq1, moves, t2).arrange(DOWN, buff=0.34).move_to(ORIGIN)

        self.slow_write(t1, run_time=1.7)
        self.slow_write(eq1, run_time=2.3)
        self.slow_write(moves[0], run_time=1.8)
        self.slow_write(moves[1], run_time=1.8)
        self.slow_write(moves[2], run_time=1.5)
        self.play(Write(t2), Circumscribe(moves, color=self.COLOR_SOFT, fade_out=True), run_time=2.2)
        self.wait(2.0)
        self.clear_board()

        t3 = Tex(r"Repeating this local simplification eventually removes every pair of consecutive integers.", color=self.COLOR_NOTE).scale(0.55)
        t4 = Tex(r"Each move reduces the number of elements by one, so the process cannot continue forever.", color=self.COLOR_NOTE).scale(0.55)
        eq2 = MathTex(r"\text{terminal}\quad\Longleftrightarrow\quad\text{no two elements are consecutive}").scale(0.88)
        eq2.set_color(self.COLOR_ACCENT)
        group = VGroup(t3, t4, eq2).arrange(DOWN, buff=0.38).move_to(ORIGIN)

        self.slow_write(t3, run_time=2.0)
        self.slow_write(t4, run_time=1.8)
        self.play(Write(eq2), Circumscribe(eq2, color=self.COLOR_ACCENT, fade_out=True), run_time=2.2)
        self.wait(2.0)
        self.clear_board()

    def conclusion(self):
        title = Tex("Conclusion", color=BLUE_B).scale(1.02).to_edge(UP)
        lead = Tex(r"Hence we arrive at a set such that", color=self.COLOR_NOTE).scale(0.64)

        answer = VGroup(
            Tex(r"no two elements are consecutive,", color=self.COLOR_SOFT).scale(0.70),
            Tex(r"and the largest remaining element is $n$ or $n+1$.", color=self.COLOR_ACCENT).scale(0.70),
        ).arrange(DOWN, buff=0.24)

        group = VGroup(title, lead, answer).arrange(DOWN, buff=0.44).move_to(ORIGIN)
        group.shift(0.04 * DOWN)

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
        self.wait(3.0)
