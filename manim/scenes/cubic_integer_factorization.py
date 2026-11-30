from manim import *
from pathlib import Path
import numpy as np


class CubicIntegerFactorization(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_ROOT = "#90BE6D"
    COLOR_WARN = "#F4A261"
    COLOR_BAD = "#FF6B6B"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.35)
        self.wait(0.35)

    def clear_board(self):
        visible = [mobj for mobj in self.mobjects if mobj is not self.background_glow]
        if visible:
            self.play(FadeOut(Group(*visible)), run_time=0.95)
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
        self.background_glow = VGroup(glow_left, glow_right)
        self.add(self.background_glow)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.factorization_setup()
        self.evaluate_roots()
        self.integer_values()
        self.pigeonhole_contradiction()
        self.final_conclusion()
        self.celebration_fadeout()

    def intro_problem(self):
        title = Tex("Problem", color=BLUE_B).scale(1.10).to_edge(UP)
        lines = VGroup(
            Tex(r"Let $a,b,c$ be distinct integers.", color=self.COLOR_NOTE).scale(0.72),
            Tex(r"Can the polynomial", color=self.COLOR_NOTE).scale(0.72),
            MathTex(r"(x-a)(x-b)(x-c)-1").scale(1.22),
            Tex(r"be factored into the product of two polynomials", color=self.COLOR_NOTE).scale(0.66),
            Tex(r"with integer coefficients?", color=self.COLOR_NOTE).scale(0.66),
        ).arrange(DOWN, buff=0.20)
        lines.next_to(title, DOWN, buff=0.34)
        lines[2].set_color_by_tex("a", self.COLOR_ROOT)
        lines[2].set_color_by_tex("b", self.COLOR_ROOT)
        lines[2].set_color_by_tex("c", self.COLOR_ROOT)
        lines[2].set_color_by_tex("-1", self.COLOR_WARN)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.16), run_time=4.0)
        self.wait(1.4)
        self.clear_board()

    def factorization_setup(self):
        title = Tex("Solution", color=self.COLOR_NOTE).scale(1.06).to_edge(UP)
        t1 = Tex(r"Assume, by contradiction, that", color=self.COLOR_NOTE).scale(0.70)
        eq1 = MathTex(r"(x-a)(x-b)(x-c)-1=p(x)q(x)").scale(1.04)
        eq1.set_color_by_tex("p(x)", self.COLOR_MAIN)
        eq1.set_color_by_tex("q(x)", self.COLOR_ACCENT)

        t2 = Tex(r"where $p(x)$ and $q(x)$ have integer coefficients.", color=self.COLOR_NOTE).scale(0.66)
        t3 = Tex(r"The degree is $3$, so one factor is linear", color=self.COLOR_NOTE).scale(0.66)
        t4 = Tex(r"and the other is quadratic.", color=self.COLOR_NOTE).scale(0.66)
        eq2 = MathTex(r"\text{Assume } p(x) \text{ is linear.}").scale(1.02)
        eq2.set_color_by_tex("p(x)", self.COLOR_MAIN)

        group = VGroup(title, t1, eq1, t2, t3, t4, eq2).arrange(DOWN, buff=0.25).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.3)
        self.slow_write(group[2], run_time=2.4)
        self.slow_write(group[3], run_time=1.6)
        self.slow_write(group[4], run_time=1.7)
        self.slow_write(group[5], run_time=1.5)
        self.play(Write(eq2), Circumscribe(eq2, color=self.COLOR_MAIN, fade_out=True), run_time=2.0)
        self.wait(1.0)
        self.clear_board()

    def evaluate_roots(self):
        t1 = Tex(r"Evaluate the assumed factorization at $x=a$.", color=self.COLOR_NOTE).scale(0.72)
        eq1 = MathTex(r"p(a)q(a)=(a-a)(a-b)(a-c)-1=-1").scale(0.98)
        eq1.set_color_by_tex("p(a)", self.COLOR_MAIN)
        eq1.set_color_by_tex("q(a)", self.COLOR_ACCENT)
        eq1.set_color_by_tex("a-a", self.COLOR_ROOT)
        eq1.set_color_by_tex("-1", self.COLOR_WARN)

        t2 = Tex(r"The same computation at $b$ and $c$ gives", color=self.COLOR_NOTE).scale(0.72)
        eq2 = MathTex(r"p(b)q(b)=-1,\qquad p(c)q(c)=-1").scale(1.02)
        eq2.set_color_by_tex("p(b)", self.COLOR_MAIN)
        eq2.set_color_by_tex("p(c)", self.COLOR_MAIN)
        eq2.set_color_by_tex("q(b)", self.COLOR_ACCENT)
        eq2.set_color_by_tex("q(c)", self.COLOR_ACCENT)

        eq3 = MathTex(r"p(a)q(a)=p(b)q(b)=p(c)q(c)=-1").scale(1.02)
        eq3.set_color_by_tex("p", self.COLOR_MAIN)
        eq3.set_color_by_tex("q", self.COLOR_ACCENT)
        eq3.set_color_by_tex("-1", self.COLOR_WARN)

        group = VGroup(t1, eq1, t2, eq2, eq3).arrange(DOWN, buff=0.34).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.5)
        self.slow_write(group[1], run_time=2.7)
        self.pulse_tex(eq1, "a-a", self.COLOR_ROOT, run_time=0.7)
        self.slow_write(group[2], run_time=1.5)
        self.slow_write(group[3], run_time=2.0)
        self.play(Write(eq3), Circumscribe(eq3, color=self.COLOR_WARN, fade_out=True), run_time=2.2)
        self.wait(1.1)
        self.clear_board()

    def integer_values(self):
        t1 = Tex(r"Integer-coefficient polynomials take integer values", color=self.COLOR_NOTE).scale(0.68)
        t2 = Tex(r"at integer inputs.", color=self.COLOR_NOTE).scale(0.68)
        eq1 = MathTex(r"p(a),p(b),p(c),q(a),q(b),q(c)\in\mathbb{Z}").scale(0.98)
        eq1.set_color_by_tex("p", self.COLOR_MAIN)
        eq1.set_color_by_tex("q", self.COLOR_ACCENT)

        t3 = Tex(r"If two integers multiply to $-1$, one is $1$ and the other is $-1$.", color=self.COLOR_NOTE).scale(0.60)
        eq2 = MathTex(r"p(a),p(b),p(c)\in\{-1,1\}").scale(1.12)
        eq2.set_color_by_tex("p", self.COLOR_MAIN)
        eq2.set_color_by_tex("-1", self.COLOR_WARN)
        eq2.set_color_by_tex("1", self.COLOR_ACCENT)

        group = VGroup(t1, t2, eq1, t3, eq2).arrange(DOWN, buff=0.33).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.4)
        self.slow_write(group[1], run_time=1.2)
        self.slow_write(group[2], run_time=2.0)
        self.slow_write(group[3], run_time=2.0)
        self.play(Write(eq2), Circumscribe(eq2, color=self.COLOR_ACCENT, fade_out=True), run_time=2.2)
        self.wait(1.2)
        self.clear_board()

    def pigeonhole_contradiction(self):
        t1 = Tex(r"There are three values", color=self.COLOR_NOTE).scale(0.72)
        values = MathTex(r"p(a),\qquad p(b),\qquad p(c)").scale(1.10)
        values.set_color_by_tex("p", self.COLOR_MAIN)
        t2 = Tex(r"but only two possible outputs:", color=self.COLOR_NOTE).scale(0.72)
        choices = MathTex(r"-1\qquad\text{and}\qquad 1").scale(1.14)
        choices.set_color_by_tex("-1", self.COLOR_WARN)
        choices.set_color_by_tex("1", self.COLOR_ACCENT)
        t3 = Tex(r"So $p$ takes the same value twice at two distinct inputs.", color=self.COLOR_NOTE).scale(0.64)
        t4 = Tex(r"But a first-degree polynomial cannot do that.", color=self.COLOR_BAD).scale(0.70)
        contradiction = MathTex(r"\text{Contradiction.}").scale(1.14).set_color(self.COLOR_BAD)

        group = VGroup(t1, values, t2, choices, t3, t4, contradiction).arrange(DOWN, buff=0.30).move_to(ORIGIN)
        group.shift(0.05 * DOWN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.8)
        self.slow_write(group[2], run_time=1.2)
        self.slow_write(group[3], run_time=1.6)
        self.slow_write(group[4], run_time=1.9)
        self.slow_write(group[5], run_time=1.8)
        self.play(Write(contradiction), Circumscribe(contradiction, color=self.COLOR_BAD, fade_out=True), run_time=1.8)
        self.wait(1.2)
        self.clear_board()

    def final_conclusion(self):
        title = Tex("Conclusion", color=self.COLOR_NOTE).scale(1.06).to_edge(UP)
        t1 = Tex(r"The assumed factorization leads to a contradiction.", color=self.COLOR_NOTE).scale(0.70)
        t2 = Tex(r"Therefore the polynomial cannot be factored into", color=self.COLOR_NOTE).scale(0.64)
        t3 = Tex(r"two nonconstant polynomials with integer coefficients.", color=self.COLOR_NOTE).scale(0.64)
        final = MathTex(r"\boxed{\text{No}.}").scale(1.46)
        final.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, t2, t3, final).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        final.shift(0.16 * DOWN)

        final_frame = SurroundingRectangle(
            final,
            color=self.COLOR_ACCENT,
            buff=0.22,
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

        self.slow_write(title, run_time=1.1)
        self.slow_write(t1, run_time=1.6)
        self.slow_write(t2, run_time=1.5)
        self.slow_write(t3, run_time=1.5)
        self.play(
            Write(final),
            FadeIn(glow_box, scale=0.92),
            Create(final_frame),
            run_time=2.2,
        )
        self.wait(2.2)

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
            FadeOut(visible, run_time=3.2),
            fade_layer.animate.set_fill(opacity=1.0),
            run_time=3.2,
        )
        self.wait(1.0)
