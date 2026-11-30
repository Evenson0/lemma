from manim import *
from pathlib import Path
import numpy as np

class RadicalSumPolynomial(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_ROOT_A = "#90BE6D"
    COLOR_ROOT_B = "#F4A261"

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
        self.solution_first_board()
        self.solution_second_board()
        self.conclusion_board()

    def problem_board(self):
        title = Tex("Problem", color=BLUE_B).scale(1.02).to_edge(UP)
        lines = VGroup(
            Tex(r"Find a polynomial with integral coefficients", color=self.COLOR_NOTE).scale(0.64),
            Tex(r"whose zeros include", color=self.COLOR_NOTE).scale(0.64),
            MathTex(r"\sqrt{2}+\sqrt{5}").scale(1.18),
        ).arrange(DOWN, buff=0.22)
        lines.next_to(title, DOWN, buff=0.38)
        lines[2].set_color_by_tex(r"\sqrt{2}", self.COLOR_ROOT_A)
        lines[2].set_color_by_tex(r"\sqrt{5}", self.COLOR_ROOT_B)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.18), run_time=3.3)
        self.wait(1.4)
        self.clear_board()

    def solution_first_board(self):
        title = Tex("Solution", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Name the target zero.", color=self.COLOR_NOTE).scale(0.62)
        eq1 = MathTex(r"\alpha=\sqrt{2}+\sqrt{5}").scale(1.08)
        eq1.set_color_by_tex(r"\alpha", self.COLOR_ACCENT)
        eq1.set_color_by_tex(r"\sqrt{2}", self.COLOR_ROOT_A)
        eq1.set_color_by_tex(r"\sqrt{5}", self.COLOR_ROOT_B)

        eq2 = MathTex(r"\alpha^2=(\sqrt{2}+\sqrt{5})^2").scale(1.00)
        eq2.set_color_by_tex(r"\alpha", self.COLOR_ACCENT)
        eq2.set_color_by_tex(r"\sqrt{2}", self.COLOR_ROOT_A)
        eq2.set_color_by_tex(r"\sqrt{5}", self.COLOR_ROOT_B)

        eq3 = MathTex(r"\alpha^2=2+5+2\sqrt{10}").scale(1.00)
        eq3.set_color_by_tex(r"\alpha", self.COLOR_ACCENT)
        eq3.set_color_by_tex(r"\sqrt{10}", self.COLOR_MAIN)

        eq4 = MathTex(r"\alpha^2=7+2\sqrt{10}").scale(1.08)
        eq4.set_color_by_tex(r"\alpha", self.COLOR_ACCENT)
        eq4.set_color_by_tex(r"\sqrt{10}", self.COLOR_MAIN)

        eq5 = MathTex(r"\alpha^2-7=2\sqrt{10}").scale(1.08)
        eq5.set_color_by_tex(r"\alpha", self.COLOR_ACCENT)
        eq5.set_color_by_tex(r"\sqrt{10}", self.COLOR_MAIN)

        group = VGroup(title, t1, eq1, eq2, eq3, eq4, eq5).arrange(DOWN, buff=0.22).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.1)
        self.slow_write(group[2], run_time=1.6)
        self.play(eq1.animate.shift(0.08 * UP), run_time=0.35)
        self.slow_write(group[3], run_time=1.8)
        self.slow_write(group[4], run_time=1.8)
        self.play(Write(eq4), Circumscribe(eq4, color=self.COLOR_MAIN, fade_out=True), run_time=2.0)
        self.play(eq4.animate.set_color_by_tex(r"\sqrt{10}", self.COLOR_ACCENT), run_time=0.35)
        self.slow_write(group[6], run_time=1.8)
        self.pulse_tex(eq5, r"\sqrt{10}", self.COLOR_MAIN, run_time=0.8)
        self.wait(1.1)
        self.clear_board()

    def solution_second_board(self):
        t1 = Tex(r"Square both sides to remove the remaining radical.", color=self.COLOR_NOTE).scale(0.62)
        eq1 = MathTex(r"(\alpha^2-7)^2=40").scale(1.14)
        eq1.set_color_by_tex(r"\alpha", self.COLOR_ACCENT)

        t2 = Tex(r"Expanding gives", color=self.COLOR_NOTE).scale(0.64)
        eq2 = MathTex(r"\alpha^4-14\alpha^2+49=40").scale(1.10)
        eq2.set_color_by_tex(r"\alpha", self.COLOR_ACCENT)

        eq3 = MathTex(r"\alpha^4-14\alpha^2+9=0").scale(1.14)
        eq3.set_color_by_tex(r"\alpha", self.COLOR_ACCENT)
        eq3.set_color_by_tex("0", self.COLOR_ACCENT)

        spark = VGroup(
            Line(ORIGIN, 0.35 * UP, color=self.COLOR_ACCENT, stroke_width=2.5),
            Line(ORIGIN, 0.35 * DOWN, color=self.COLOR_ACCENT, stroke_width=2.5),
            Line(ORIGIN, 0.35 * LEFT, color=self.COLOR_ACCENT, stroke_width=2.5),
            Line(ORIGIN, 0.35 * RIGHT, color=self.COLOR_ACCENT, stroke_width=2.5),
        ).move_to(eq1.get_right() + 0.55 * RIGHT)

        group = VGroup(t1, eq1, t2, eq2, eq3).arrange(DOWN, buff=0.34).move_to(ORIGIN)
        spark.move_to(eq1.get_right() + 0.55 * RIGHT)

        self.slow_write(group[0], run_time=1.4)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_ACCENT, fade_out=True), run_time=1.9)
        self.play(Create(spark), run_time=0.35)
        self.play(FadeOut(spark, scale=1.25), run_time=0.35)
        self.slow_write(group[2], run_time=1.2)
        self.slow_write(group[3], run_time=1.8)
        self.play(TransformMatchingTex(eq2.copy(), eq3), run_time=1.5)
        self.play(Circumscribe(eq3, color=self.COLOR_ACCENT, fade_out=True), run_time=1.0)
        self.wait(1.4)
        self.clear_board()

    def conclusion_board(self):
        title = Tex("Conclusion", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(
            r"Since $\alpha=\sqrt{2}+\sqrt{5}$ satisfies",
            color=self.COLOR_NOTE,
        ).scale(0.62)
        eq1 = MathTex(r"\alpha^4-14\alpha^2+9=0").scale(1.08)
        eq1.set_color_by_tex(r"\alpha", self.COLOR_ACCENT)
        t2 = Tex(r"the corresponding polynomial in $x$ is", color=self.COLOR_NOTE).scale(0.62)
        final_answer = MathTex(r"x^4-14x^2+9").scale(1.28)
        final_answer.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, eq1, t2, final_answer).arrange(DOWN, buff=0.30).move_to(ORIGIN)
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
        self.slow_write(group[1], run_time=1.5)
        self.slow_write(group[2], run_time=1.8)
        self.slow_write(group[3], run_time=1.4)
        self.slow_write(group[4], run_time=1.7)
        self.play(FadeIn(glow_box, scale=0.92), Create(final_frame), run_time=1.8)
        self.wait(2.6)
