from manim import *
from pathlib import Path
import numpy as np


class SophieGermainPrimeForm(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_FACTOR = "#90BE6D"
    COLOR_WARN = "#F4A261"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.70)
        self.wait(0.55)

    def clear_board(self):
        foreground = [
            mobj
            for mobj in self.mobjects
            if mobj is not self.background_glows and mobj not in self.background_glows
        ]
        if foreground:
            self.play(FadeOut(Group(*foreground)), run_time=0.95)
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
        self.background_glows = VGroup(glow_left, glow_right)
        self.add(self.background_glows)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.prime_definition()
        self.solution_factorization()
        self.solution_prime_step()
        self.solution_force_xy()
        self.conclusion()
        self.celebration_fadeout()

    def intro_problem(self):
        title = Tex("Problem", color=BLUE_B).scale(1.20).to_edge(UP)
        lines = VGroup(
            Tex(r"Find all prime numbers $p$", color=self.COLOR_NOTE).scale(0.82),
            Tex(r"that can be written as", color=self.COLOR_NOTE).scale(0.78),
            MathTex(r"p=x^4+4y^4").scale(1.36),
            Tex(r"where $x$ and $y$ are positive integers.", color=self.COLOR_NOTE).scale(0.76),
        ).arrange(DOWN, buff=0.28)
        lines.next_to(title, DOWN, buff=0.44)
        lines[2].set_color_by_tex("p", self.COLOR_MAIN)
        lines[2].set_color_by_tex("x", self.COLOR_WARN)
        lines[2].set_color_by_tex("y", self.COLOR_FACTOR)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=0.95)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.18), run_time=5.0)
        self.wait(2.0)
        self.clear_board()

    def prime_definition(self):
        title = Tex("Definition", color=BLUE_B).scale(1.16).to_edge(UP)
        t1 = Tex(
            r"We use the defining property of a prime number.",
            color=self.COLOR_NOTE,
        ).scale(0.76)
        eq1 = MathTex(r"\text{if } p=ab \text{ and } p \text{ is prime,}").scale(1.14)
        eq1.set_color_by_tex("p", self.COLOR_MAIN)
        eq2 = MathTex(r"\text{then } a=1 \text{ or } b=1.").scale(1.22)
        eq2.set_color_by_tex("a=1", self.COLOR_FACTOR)
        eq2.set_color_by_tex("b=1", self.COLOR_WARN)
        t2 = Tex(
            r"Once the expression is factored, one factor must be $1$.",
            color=self.COLOR_NOTE,
        ).scale(0.72)

        group = VGroup(title, t1, eq1, eq2, t2).arrange(DOWN, buff=0.34).move_to(ORIGIN)

        self.play(FadeIn(group[0], shift=0.15 * DOWN), run_time=0.8)
        self.slow_write(group[1], run_time=2.0)
        self.slow_write(group[2], run_time=2.4)
        self.play(Write(eq2), Circumscribe(eq2, color=self.COLOR_ACCENT, fade_out=True), run_time=3.0)
        self.wait(0.4)
        self.slow_write(group[4], run_time=2.2)
        self.wait(1.8)
        self.clear_board()

    def solution_factorization(self):
        title = Tex("Solution", color=BLUE_B).scale(1.16).to_edge(UP)
        t1 = Tex(r"By Sophie Germain's identity,", color=self.COLOR_NOTE).scale(0.78)
        eq1 = MathTex(
            r"x^4+4y^4",
            r"=",
            r"(x^2+2y^2+2xy)(x^2+2y^2-2xy)",
        ).scale(1.02)
        eq1.set_color_by_tex("x", self.COLOR_WARN)
        eq1.set_color_by_tex("y", self.COLOR_FACTOR)

        t2 = Tex(r"Equivalently,", color=self.COLOR_NOTE).scale(0.78)
        eq2 = MathTex(
            r"x^4+4y^4",
            r"=",
            r"\left((x+y)^2+y^2\right)\left((x-y)^2+y^2\right)",
        ).scale(0.94)
        eq2.set_color_by_tex("(x+y)", self.COLOR_FACTOR)
        eq2.set_color_by_tex("(x-y)", self.COLOR_WARN)

        group = VGroup(title, t1, eq1, t2, eq2).arrange(DOWN, buff=0.34).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.1)
        self.slow_write(group[1], run_time=1.8)
        self.slow_write(group[2], run_time=3.3)
        self.pulse_tex(eq1, "2xy", self.COLOR_ACCENT, run_time=0.95)
        self.slow_write(group[3], run_time=1.5)
        self.slow_write(group[4], run_time=3.3)
        self.wait(1.7)
        self.clear_board()

    def solution_prime_step(self):
        eq1 = MathTex(
            r"p=",
            r"\left((x+y)^2+y^2\right)",
            r"\left((x-y)^2+y^2\right)",
        ).scale(1.02)
        eq1.set_color_by_tex("p", self.COLOR_MAIN)
        eq1.set_color_by_tex("(x+y)", self.COLOR_FACTOR)
        eq1.set_color_by_tex("(x-y)", self.COLOR_WARN)

        t1 = Tex(r"Since $p$ is prime,", color=self.COLOR_NOTE).scale(0.76)
        t1b = Tex(r"one of the factors must be equal to $1$.", color=self.COLOR_NOTE).scale(0.76)
        eq2 = MathTex(r"(x+y)^2+y^2>1").scale(1.24)
        eq2.set_color(self.COLOR_FACTOR)
        t2 = Tex(r"because $x$ and $y$ are positive integers.", color=self.COLOR_NOTE).scale(0.72)
        t3 = Tex(r"Thus we must have", color=self.COLOR_NOTE).scale(0.76)
        eq3 = MathTex(r"(x-y)^2+y^2=1").scale(1.28)
        eq3.set_color(self.COLOR_ACCENT)

        group = VGroup(eq1, t1, t1b, eq2, t2, t3, eq3).arrange(DOWN, buff=0.25).move_to(ORIGIN)

        self.slow_write(group[0], run_time=2.9)
        self.pulse_tex(eq1, r"\left((x+y)^2+y^2\right)", self.COLOR_FACTOR, run_time=0.7)
        self.pulse_tex(eq1, r"\left((x-y)^2+y^2\right)", self.COLOR_WARN, run_time=0.7)
        self.slow_write(group[1], run_time=1.5)
        self.slow_write(group[2], run_time=1.8)
        self.play(Write(eq2), Circumscribe(eq2, color=self.COLOR_FACTOR, fade_out=True), run_time=1.8)
        self.slow_write(group[4], run_time=1.7)
        self.slow_write(group[5], run_time=1.2)
        self.play(Write(eq3), Circumscribe(eq3, color=self.COLOR_ACCENT, fade_out=True), run_time=1.9)
        self.wait(1.8)
        self.clear_board()

    def solution_force_xy(self):
        t1 = Tex(r"Since $y$ is a positive integer, this forces", color=self.COLOR_NOTE).scale(0.76)
        eq1 = MathTex(r"y=1").scale(1.36)
        eq1.set_color(self.COLOR_FACTOR)

        t2 = Tex(r"Then", color=self.COLOR_NOTE).scale(0.78)
        eq2 = MathTex(r"(x-y)^2+1=1").scale(1.26)
        eq2.set_color_by_tex("x-y", self.COLOR_WARN)
        eq3 = MathTex(r"(x-y)^2=0").scale(1.26)
        eq3.set_color(self.COLOR_ACCENT)

        t3 = Tex(r"Therefore,", color=self.COLOR_NOTE).scale(0.78)
        eq4 = MathTex(r"x=y=1").scale(1.36)
        eq4.set_color(self.COLOR_ACCENT)

        group = VGroup(t1, eq1, t2, eq2, eq3, t3, eq4).arrange(DOWN, buff=0.29).move_to(ORIGIN)

        self.slow_write(group[0], run_time=2.1)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_FACTOR, fade_out=True), run_time=2.1)
        self.slow_write(group[2], run_time=1.1)
        self.slow_write(group[3], run_time=2.0)
        self.slow_write(group[4], run_time=1.8)
        self.slow_write(group[5], run_time=1.1)
        self.play(Write(eq4), Circumscribe(eq4, color=self.COLOR_ACCENT, fade_out=True), run_time=2.2)
        self.wait(1.8)
        self.clear_board()

    def conclusion(self):
        title = Tex("Conclusion", color=BLUE_B).scale(1.16).to_edge(UP)
        t1 = Tex(r"Hence,", color=self.COLOR_NOTE).scale(0.80)
        eq1 = MathTex(r"p=1^4+4\cdot 1^4=5").scale(1.34)
        eq1.set_color_by_tex("p", self.COLOR_MAIN)
        eq1.set_color_by_tex("5", self.COLOR_ACCENT)

        t2 = Tex(r"So the only prime number", color=self.COLOR_NOTE).scale(0.78)
        t3 = Tex(r"of the required form is", color=self.COLOR_NOTE).scale(0.78)
        final = MathTex(r"5").scale(1.90)
        final.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, eq1, t2, t3, final).arrange(DOWN, buff=0.32).move_to(ORIGIN)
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
            buff=0.35,
            stroke_width=8.0,
            stroke_opacity=0.18,
            corner_radius=0.18,
        )

        self.slow_write(group[0], run_time=1.0)
        self.slow_write(group[1], run_time=1.1)
        self.slow_write(group[2], run_time=2.4)
        self.slow_write(group[3], run_time=1.5)
        self.slow_write(group[4], run_time=1.5)
        self.slow_write(group[5], run_time=1.4)
        self.play(FadeIn(glow_box, scale=0.92), Create(final_frame), run_time=2.3)
        self.wait(3.0)

    def celebration_fadeout(self):
        colors = [YELLOW, BLUE_B, GREEN_B, RED_B, PURPLE_B]
        rng = np.random.default_rng(13)
        for i in range(8):
            cx = float(rng.uniform(-6.0, 6.0))
            cy = float(rng.uniform(-3.0, 3.1))
            center = np.array([cx, cy, 0.0])
            color = colors[i % len(colors)]
            rays = VGroup(
                *[
                    Line(center, center + 0.65 * rotate_vector(RIGHT, a), color=color, stroke_width=2.3)
                    for a in np.linspace(0, TAU, 12, endpoint=False)
                ]
            )
            sparks = VGroup(*[Dot(ray.get_end(), color=color, radius=0.03) for ray in rays])
            burst = VGroup(rays, sparks)
            self.play(
                LaggedStart(*[Create(ray) for ray in rays], lag_ratio=0.03),
                LaggedStart(*[FadeIn(dot, scale=0.4) for dot in sparks], lag_ratio=0.03),
                run_time=0.42,
            )
            self.play(FadeOut(burst, scale=1.16), run_time=0.22)

        foreground = [
            mobj
            for mobj in self.mobjects
            if mobj is not self.background_glows and mobj not in self.background_glows
        ]
        if foreground:
            self.play(FadeOut(Group(*foreground)), run_time=2.0)
        self.wait(1.4)
