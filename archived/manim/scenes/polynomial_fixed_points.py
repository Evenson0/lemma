from manim import *
from pathlib import Path
import math
import numpy as np


class PolynomialFixedPoints(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_Q = "#F4A261"
    COLOR_ROOT = "#90BE6D"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.25)
        self.wait(0.3)

    def clear_board(self):
        if self.mobjects:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.85)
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
        self.add(glow_left, glow_right)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.build_qx()
        self.find_constant()
        self.evaluate_at_minus_one_setup()
        self.evaluate_at_minus_one_finish()
        fade_layer = self.celebration_fadeout()
        self.interpolation_showcase(fade_layer)

    def intro_problem(self):
        title = Tex("Polynomial Interpolation", color=BLUE_B).scale(1.0).to_edge(UP)
        lines = VGroup(
            Tex(r"Let $P(x)$ be a polynomial of degree $n$ such that", color=self.COLOR_NOTE).scale(0.60),
            MathTex(r"P(k)=k\quad \text{for } k=1,2,\ldots,n").scale(0.88),
            MathTex(r"P(0)=1").scale(0.88),
            Tex(r"Find the value of $P(-1)$.", color=self.COLOR_NOTE).scale(0.68),
        ).arrange(DOWN, buff=0.18)
        lines.next_to(title, DOWN, buff=0.35)

        self.play(FadeIn(title, shift=0.2 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.16), run_time=2.8)
        self.wait(0.8)
        self.clear_board()

    def build_qx(self):
        title = Tex("Step 1", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Define", color=self.COLOR_NOTE).scale(0.68)
        eq1 = MathTex(r"Q(x)=P(x)-x").scale(1.10)
        eq1.set_color_by_tex("Q(x)", self.COLOR_Q)
        eq1.set_color_by_tex("P(x)", self.COLOR_MAIN)

        t2 = Tex(r"For every $k=1,\ldots,n$ :", color=self.COLOR_NOTE).scale(0.66)
        eq2 = MathTex(r"Q(k)=P(k)-k=0").scale(1.08)
        eq2.set_color_by_tex("Q(k)", self.COLOR_Q)

        t3 = Tex(r"So $1,2,\ldots,n$ are roots of $Q$.", color=self.COLOR_NOTE).scale(0.64)
        eq3 = MathTex(r"Q(x)=c\prod_{k=1}^{n}(x-k)").scale(1.10)
        eq3.set_color_by_tex("Q(x)", self.COLOR_Q)
        eq3.set_color_by_tex(r"\prod_{k=1}^{n}(x-k)", self.COLOR_ROOT)

        eq4 = MathTex(r"P(x)=x+c\prod_{k=1}^{n}(x-k)").scale(1.10)
        eq4.set_color_by_tex("P(x)", self.COLOR_MAIN)
        eq4.set_color_by_tex(r"\prod_{k=1}^{n}(x-k)", self.COLOR_ROOT)

        group = VGroup(title, t1, eq1, t2, eq2, t3, eq3, eq4).arrange(DOWN, buff=0.24).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.4)
        self.slow_write(group[2], run_time=1.8)
        self.slow_write(group[3], run_time=1.5)
        self.slow_write(group[4], run_time=1.9)
        self.pulse_tex(eq2, "Q(k)", self.COLOR_Q, run_time=0.7)
        self.slow_write(group[5], run_time=1.6)
        self.slow_write(group[6], run_time=2.2)
        self.pulse_tex(eq3, r"\prod_{k=1}^{n}(x-k)", self.COLOR_ROOT, run_time=0.8)
        self.slow_write(group[7], run_time=2.0)
        self.wait(0.8)
        self.clear_board()

    def find_constant(self):
        title = Tex("Step 2", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Use the condition $P(0)=1$ :", color=self.COLOR_NOTE).scale(0.64)
        eq1 = MathTex(r"1=P(0)=c\prod_{k=1}^{n}(0-k)").scale(1.08)
        eq1.set_color_by_tex(r"\prod_{k=1}^{n}(0-k)", self.COLOR_ROOT)

        t2 = Tex(r"But", color=self.COLOR_NOTE).scale(0.68)
        eq2 = MathTex(r"\prod_{k=1}^{n}(0-k)=(-1)^n n!").scale(1.08)
        eq2.set_color_by_tex(r"\prod_{k=1}^{n}(0-k)", self.COLOR_ROOT)

        eq3 = MathTex(r"c=\frac{(-1)^n}{n!}").scale(1.16)
        eq3.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, eq1, t2, eq2, eq3).arrange(DOWN, buff=0.28).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.4)
        self.slow_write(group[2], run_time=2.2)
        self.pulse_tex(eq1, r"\prod_{k=1}^{n}(0-k)", self.COLOR_ROOT, run_time=0.8)
        self.slow_write(group[3], run_time=1.2)
        self.slow_write(group[4], run_time=2.0)
        self.play(Write(eq3), Circumscribe(eq3, color=self.COLOR_ACCENT, fade_out=True), run_time=1.8)
        self.wait(0.8)
        self.clear_board()

    def evaluate_at_minus_one_setup(self):
        title = Tex("Step 3", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Evaluate at $x=-1$ :", color=self.COLOR_NOTE).scale(0.68)
        eq1 = MathTex(
            r"P(-1)=-1+\frac{(-1)^n}{n!}\prod_{k=1}^{n}(-1-k)"
        ).scale(1.00)
        eq1.set_color_by_tex("P(-1)", self.COLOR_MAIN)
        eq1.set_color_by_tex(r"\prod_{k=1}^{n}(-1-k)", self.COLOR_ROOT)

        eq3 = MathTex(r"\prod_{k=1}^{n}(-1-k)=(-1)^n (n+1)!").scale(1.08)
        eq3.set_color_by_tex(r"\prod_{k=1}^{n}(-1-k)", self.COLOR_ROOT)
        group = VGroup(title, t1, eq1, eq3).arrange(DOWN, buff=0.30).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.4)
        self.slow_write(group[2], run_time=2.4)
        self.pulse_tex(eq1, r"\prod_{k=1}^{n}(-1-k)", self.COLOR_ROOT, run_time=0.8)
        self.slow_write(group[3], run_time=2.0)
        self.wait(0.8)
        self.clear_board()

    def evaluate_at_minus_one_finish(self):
        title = Tex("Step 4", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Substitute back and simplify :", color=self.COLOR_NOTE).scale(0.66)
        eq1 = MathTex(r"P(-1)=-1+\frac{(-1)^n}{n!}\,(-1)^n(n+1)!").scale(1.02)
        eq1.set_color_by_tex("P(-1)", self.COLOR_MAIN)

        eq2 = MathTex(r"P(-1)=-1+(n+1)=n").scale(1.16)
        eq2.set_color_by_tex("P(-1)", self.COLOR_MAIN)

        final_box = MathTex(r"\boxed{P(-1)=n}").scale(1.28)
        final_box.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, eq1, eq2, final_box).arrange(DOWN, buff=0.30).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.4)
        self.slow_write(group[2], run_time=2.1)
        self.slow_write(group[3], run_time=1.8)
        self.play(Write(final_box), FadeIn(SurroundingRectangle(final_box, color=self.COLOR_ACCENT, buff=0.18), scale=1.02), run_time=2.2)
        self.wait(1.4)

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
                run_time=0.34,
            )
            self.play(FadeOut(burst, scale=1.18), run_time=0.16)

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
        return fade_layer

    def interpolation_showcase(self, fade_layer):
        n = 5

        def poly(x):
            prod = 1.0
            for k in range(1, n + 1):
                prod *= (x - k)
            return x - prod / math.factorial(n)

        title = Tex("Polynomial interpolation, $n=5$", color=BLUE_B).scale(0.90).to_edge(UP)
        subtitle = Tex(r"The polynomial is determined by the prescribed points.", color=self.COLOR_NOTE).scale(0.50)
        subtitle.next_to(title, DOWN, buff=0.18)

        axes = Axes(
            x_range=[-1.2, 5.8, 1],
            y_range=[-3.0, 7.0, 1],
            x_length=7.4,
            y_length=4.75,
            axis_config={"color": "#BFC7D5", "include_numbers": True, "font_size": 24, "stroke_width": 2.0},
            tips=False,
        ).shift(0.02 * DOWN)

        grid = NumberPlane(
            x_range=[-1.2, 5.8, 1],
            y_range=[-3.0, 7.0, 1],
            x_length=7.4,
            y_length=4.75,
            background_line_style={
                "stroke_color": "#3D4A63",
                "stroke_opacity": 0.45,
                "stroke_width": 1.0,
            },
            axis_config={"stroke_opacity": 0},
            faded_line_ratio=1,
        ).move_to(axes)

        secondary_grid = NumberPlane(
            x_range=[-1.2, 5.8, 0.5],
            y_range=[-3.0, 7.0, 0.5],
            x_length=7.4,
            y_length=4.75,
            background_line_style={
                "stroke_color": "#243041",
                "stroke_opacity": 0.55,
                "stroke_width": 0.6,
            },
            axis_config={"stroke_opacity": 0},
            faded_line_ratio=1,
        ).move_to(axes)

        axis_labels = VGroup(
            MathTex("x", color="#D8DEE9").scale(0.56).next_to(axes.x_axis, RIGHT, buff=0.12),
            MathTex("y", color="#D8DEE9").scale(0.56).next_to(axes.y_axis, UP, buff=0.12),
        )

        diagonal = axes.plot(
            lambda x: x,
            x_range=[-1.05, 5.65],
            color="#5DA9E9",
            stroke_width=2.8,
            stroke_opacity=0.8,
        )
        curve_shadow = axes.plot(
            poly,
            x_range=[-1.05, 5.65],
            color="#F2C14E",
            stroke_width=7,
            stroke_opacity=0.12,
            use_smoothing=True,
        )
        curve = axes.plot(
            poly,
            x_range=[-1.05, 5.65],
            color="#F4D35E",
            stroke_width=3.2,
            use_smoothing=True,
        )

        points = VGroup()
        point_labels = VGroup()
        data = [(0, 1)] + [(k, k) for k in range(1, n + 1)]
        for x_val, y_val in data:
            color = "#FF9F1C" if x_val == 0 else "#7BD389"
            dot = Dot(axes.c2p(x_val, y_val), color=color, radius=0.065)
            ring = Dot(axes.c2p(x_val, y_val), color="#E5E9F0", radius=0.11, fill_opacity=0.0, stroke_width=1.8)
            if x_val == 0:
                label = MathTex("(0,1)", color="#D8DEE9").scale(0.40).next_to(dot, UL, buff=0.08)
            else:
                label = MathTex(f"({x_val},{y_val})", color="#D8DEE9").scale(0.38).next_to(dot, UR, buff=0.07)
            points.add(VGroup(ring, dot))
            point_labels.add(label)

        formula = MathTex(
            r"P(x)=x-\frac{1}{5!}(x-1)(x-2)(x-3)(x-4)(x-5)"
        ).scale(0.72)
        formula.set_color("#F4D35E")
        formula.to_edge(DOWN).shift(0.12 * UP)

        legend_line = Line(LEFT * 0.28, RIGHT * 0.28, color="#F4D35E", stroke_width=4)
        legend_text = Tex("$P(x)$", color="#D8DEE9").scale(0.48)
        legend = VGroup(legend_line, legend_text).arrange(RIGHT, buff=0.14)
        legend.next_to(subtitle, DOWN, buff=0.22).shift(3.0 * RIGHT)

        self.play(fade_layer.animate.set_fill(opacity=0.0), run_time=1.6)
        self.remove(fade_layer)

        self.play(FadeIn(title, shift=0.12 * DOWN), FadeIn(subtitle, shift=0.12 * DOWN), run_time=1.0)
        self.play(FadeIn(secondary_grid), FadeIn(grid), Create(axes), FadeIn(axis_labels), run_time=1.5)
        self.play(
            LaggedStart(*[GrowFromCenter(dot) for dot in points], lag_ratio=0.10),
            LaggedStart(*[FadeIn(label, shift=0.06 * UP) for label in point_labels], lag_ratio=0.08),
            run_time=1.8,
        )
        self.play(Create(diagonal), run_time=0.9)
        self.play(Create(curve_shadow), Create(curve), run_time=2.2)
        self.play(FadeIn(legend, shift=0.08 * LEFT), FadeIn(formula, shift=0.12 * UP), run_time=1.4)
        self.wait(2.0)
        final_group = VGroup(
            title,
            subtitle,
            secondary_grid,
            grid,
            axes,
            axis_labels,
            points,
            point_labels,
            diagonal,
            curve_shadow,
            curve,
            legend,
            formula,
        )
        self.play(FadeOut(final_group, run_time=2.0), run_time=2.0)
        self.wait(0.6)
