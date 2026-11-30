from manim import *
from pathlib import Path
import numpy as np


class DigitSum1000NoSolution(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_SUM = "#90BE6D"
    COLOR_MOD = "#F4A261"
    COLOR_ALERT = "#FF6B6B"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.45)
        self.wait(0.45)

    def clear_board(self):
        foreground = [m for m in self.mobjects if m not in getattr(self, "background_glows", VGroup())]
        if foreground:
            self.play(FadeOut(Group(*foreground)), run_time=1.00)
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
        self.background_glows = VGroup(glow_left, glow_right)
        self.add(*self.background_glows)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.modulo_three_fact()
        self.apply_to_each_term()
        self.reach_contradiction()
        self.final_conclusion()
        self.celebration_fadeout()

    def intro_problem(self):
        title = Tex("Digit Sum Equation", color=BLUE_B).scale(1.00).to_edge(UP)
        lines = VGroup(
            Tex(r"Let $s(n)$ be the sum of the digits of $n$ in base $10$.", color=self.COLOR_NOTE).scale(0.60),
            Tex(r"Find all integers $n$ such that", color=self.COLOR_NOTE).scale(0.64),
            MathTex(r"n+s(n)+s(s(n))=1000").scale(1.00),
        ).arrange(DOWN, buff=0.20)
        lines.next_to(title, DOWN, buff=0.34)
        lines[2].set_color_by_tex("n", self.COLOR_MAIN)
        lines[2].set_color_by_tex("s(n)", self.COLOR_SUM)
        lines[2].set_color_by_tex("s(s(n))", self.COLOR_SUM)
        lines[2].set_color_by_tex("1000", self.COLOR_ACCENT)

        self.play(FadeIn(title, shift=0.2 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.16), run_time=2.8)
        self.wait(1.4)
        self.clear_board()

    def modulo_three_fact(self):
        t1 = Tex(r"Since a number and the sum of its digits are congruent modulo $3$,", color=self.COLOR_NOTE).scale(0.58)
        eq1 = MathTex(r"s(n)\equiv n\pmod{3}").scale(1.04)
        eq1.set_color_by_tex("s(n)", self.COLOR_SUM)
        eq1.set_color_by_tex(r"\pmod{3}", self.COLOR_MOD)

        t2 = Tex(r"and hence", color=self.COLOR_NOTE).scale(0.60)
        eq2 = MathTex(r"s(s(n))\equiv n\pmod{3}").scale(1.04)
        eq2.set_color_by_tex("s(s(n))", self.COLOR_SUM)
        eq2.set_color_by_tex(r"\pmod{3}", self.COLOR_MOD)

        group = VGroup(t1, eq1, t2, eq2).arrange(DOWN, buff=0.28).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.8)
        self.slow_write(group[1], run_time=2.1)
        self.slow_write(group[2], run_time=1.2)
        self.pulse_tex(eq1, "s(n)", self.COLOR_SUM, run_time=0.7)
        self.pulse_tex(eq1, r"\pmod{3}", self.COLOR_MOD, run_time=0.7)
        self.slow_write(group[3], run_time=2.0)
        self.pulse_tex(eq2, "s(s(n))", self.COLOR_SUM, run_time=0.7)
        self.wait(1.1)
        self.clear_board()

    def apply_to_each_term(self):
        t1 = Tex(r"Therefore,", color=self.COLOR_NOTE).scale(0.62)
        eq1 = MathTex(
            r"n+s(n)+s(s(n))\equiv n+n+n=3n\equiv 0\pmod{3}"
        ).scale(0.90)
        eq1.set_color_by_tex("n", self.COLOR_MAIN)
        eq1.set_color_by_tex("s(n)", self.COLOR_SUM)
        eq1.set_color_by_tex("s(s(n))", self.COLOR_SUM)
        eq1.set_color_by_tex(r"\pmod{3}", self.COLOR_MOD)
        eq1.set_color_by_tex("0", self.COLOR_ACCENT)

        t2 = Tex(r"So the left-hand side must be divisible by $3$.", color=self.COLOR_NOTE).scale(0.60)
        eq2 = MathTex(r"1000\equiv 1\pmod{3}").scale(1.06)
        eq2.set_color_by_tex("1000", self.COLOR_ACCENT)
        eq2.set_color_by_tex("1", self.COLOR_ALERT)
        eq2.set_color_by_tex(r"\pmod{3}", self.COLOR_MOD)

        t3 = Tex(r"But $1000$ is not divisible by $3$.", color=self.COLOR_ALERT).scale(0.60)

        group = VGroup(t1, eq1, t2, eq2, t3).arrange(DOWN, buff=0.26).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.1)
        self.slow_write(group[1], run_time=3.1)
        self.pulse_tex(eq1, "3n", self.COLOR_MAIN, run_time=0.7)
        self.pulse_tex(eq1, "0", self.COLOR_ACCENT, run_time=0.7)
        self.slow_write(group[2], run_time=1.8)
        self.slow_write(group[3], run_time=2.0)
        self.pulse_tex(eq2, "1", self.COLOR_ALERT, run_time=0.8)
        self.slow_write(group[4], run_time=1.6)
        self.wait(1.2)
        self.clear_board()

    def reach_contradiction(self):
        t1 = Tex(r"This is impossible.", color=self.COLOR_NOTE).scale(0.64)
        eq1 = MathTex(r"0\not\equiv 1\pmod{3}").scale(1.20)
        eq1.set_color(self.COLOR_ALERT)
        t2 = Tex(r"Hence there is no integer $n$ such that", color=self.COLOR_NOTE).scale(0.60)
        eq2 = MathTex(r"n+s(n)+s(s(n))=1000").scale(1.00)
        eq2.set_color_by_tex("n", self.COLOR_MAIN)
        eq2.set_color_by_tex("s(n)", self.COLOR_SUM)
        eq2.set_color_by_tex("s(s(n))", self.COLOR_SUM)
        eq2.set_color_by_tex("1000", self.COLOR_ACCENT)

        group = VGroup(t1, eq1, t2, eq2).arrange(DOWN, buff=0.30).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.4)
        self.play(
            Write(eq1),
            Circumscribe(eq1, color=self.COLOR_ALERT, fade_out=True),
            run_time=2.0,
        )
        self.slow_write(group[2], run_time=1.8)
        self.slow_write(group[3], run_time=2.0)
        self.wait(1.1)
        self.clear_board()

    def final_conclusion(self):
        title = Tex("Conclusion", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"No integer $n$ can satisfy the equation.", color=self.COLOR_NOTE).scale(0.66)
        eq1 = MathTex(r"\boxed{\text{No solution}}").scale(1.28)
        eq1.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, eq1).arrange(DOWN, buff=0.34).move_to(ORIGIN)
        glow_box = SurroundingRectangle(
            eq1,
            color=YELLOW,
            buff=0.34,
            stroke_width=8.0,
            stroke_opacity=0.18,
            corner_radius=0.18,
        )
        final_frame = SurroundingRectangle(
            eq1,
            color=self.COLOR_ACCENT,
            buff=0.22,
            stroke_width=3.0,
            corner_radius=0.12,
        )

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.7)
        self.slow_write(group[2], run_time=2.0)
        self.play(FadeIn(glow_box, scale=0.92), Create(final_frame), run_time=2.0)
        self.wait(2.0)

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
