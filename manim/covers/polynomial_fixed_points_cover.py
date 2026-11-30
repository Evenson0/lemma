from manim import *
import math


class PolynomialFixedPointsCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_GRID_1 = "#243041"
    COLOR_GRID_2 = "#3D4A63"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#5DA9E9"
    COLOR_ACCENT = "#F4D35E"
    COLOR_POINT = "#7BD389"
    COLOR_SPECIAL = "#FF9F1C"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.5, fill_opacity=0.10, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.5 * LEFT + 1.6 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.8 * RIGHT + 2.0 * DOWN)
        self.add(glow_left, glow_right)

        title = Tex("Polynomial Problem", color=self.COLOR_TEXT).scale(1.20)
        subtitle = Tex("Can you predict $P(-1)$?", color=self.COLOR_NOTE).scale(0.64)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.18)
        title_group.to_edge(UP, buff=0.55)

        statement = VGroup(
            Tex(r"Let $P(x)$ be a polynomial of degree $n$ satisfying", color=self.COLOR_TEXT).scale(0.54),
            MathTex(r"P(k)=k \quad \text{for } k=1,2,\ldots,n", color=self.COLOR_MAIN).scale(0.79),
            MathTex(r"P(0)=1", color=self.COLOR_ACCENT).scale(0.79),
            Tex(r"Find the value of $P(-1)$.", color=self.COLOR_TEXT).scale(0.56),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)

        statement_panel = RoundedRectangle(
            corner_radius=0.16,
            width=6.45,
            height=3.35,
            stroke_color="#2A3346",
            stroke_width=1.6,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.92,
        )
        statement_panel.set_gloss(0.08)
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.05 * UP)
        statement_group.to_edge(LEFT, buff=0.55).shift(0.25 * DOWN)

        n = 5

        def poly(x):
            prod = 1.0
            for k in range(1, n + 1):
                prod *= (x - k)
            return x - prod / math.factorial(n)

        axes = Axes(
            x_range=[-1.2, 5.8, 1],
            y_range=[-3.0, 7.0, 1],
            x_length=6.3,
            y_length=4.2,
            axis_config={"color": "#BFC7D5", "include_numbers": True, "font_size": 24, "stroke_width": 2.0},
            tips=False,
        )
        axes.to_edge(RIGHT, buff=0.65).shift(0.35 * DOWN)

        secondary_grid = NumberPlane(
            x_range=[-1.2, 5.8, 0.5],
            y_range=[-3.0, 7.0, 0.5],
            x_length=6.3,
            y_length=4.2,
            background_line_style={
                "stroke_color": self.COLOR_GRID_1,
                "stroke_opacity": 0.55,
                "stroke_width": 0.6,
            },
            axis_config={"stroke_opacity": 0},
            faded_line_ratio=1,
        ).move_to(axes)

        grid = NumberPlane(
            x_range=[-1.2, 5.8, 1],
            y_range=[-3.0, 7.0, 1],
            x_length=6.3,
            y_length=4.2,
            background_line_style={
                "stroke_color": self.COLOR_GRID_2,
                "stroke_opacity": 0.45,
                "stroke_width": 1.0,
            },
            axis_config={"stroke_opacity": 0},
            faded_line_ratio=1,
        ).move_to(axes)

        axis_labels = VGroup(
            MathTex("x", color=self.COLOR_TEXT).scale(0.54).next_to(axes.x_axis, RIGHT, buff=0.10),
            MathTex("y", color=self.COLOR_TEXT).scale(0.54).next_to(axes.y_axis, UP, buff=0.10),
        )

        diagonal = axes.plot(
            lambda x: x,
            x_range=[-1.05, 5.65],
            color=self.COLOR_MAIN,
            stroke_width=2.8,
            stroke_opacity=0.7,
        )

        curve_shadow = axes.plot(
            poly,
            x_range=[-1.05, 5.65],
            color=self.COLOR_ACCENT,
            stroke_width=8,
            stroke_opacity=0.12,
            use_smoothing=True,
        )
        curve = axes.plot(
            poly,
            x_range=[-1.05, 5.65],
            color=self.COLOR_ACCENT,
            stroke_width=3.6,
            use_smoothing=True,
        )

        points = VGroup()
        for x_val, y_val in [(0, 1)] + [(k, k) for k in range(1, n + 1)]:
            color = self.COLOR_SPECIAL if x_val == 0 else self.COLOR_POINT
            ring = Dot(axes.c2p(x_val, y_val), color="#E5E9F0", radius=0.10, fill_opacity=0.0, stroke_width=1.6)
            dot = Dot(axes.c2p(x_val, y_val), color=color, radius=0.06)
            points.add(VGroup(ring, dot))

        hint = VGroup(
            Tex("Visual hint", color=self.COLOR_NOTE).scale(0.44),
            MathTex(r"P(-1)=5 \quad \text{when } n=5", color=self.COLOR_ACCENT).scale(0.72),
            Tex("so the pattern suggests $P(-1)=n$", color=self.COLOR_TEXT).scale(0.42),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
        hint.next_to(statement_group, DOWN, buff=0.36, aligned_edge=LEFT)

        arrow = Arrow(
            statement_group.get_right() + 0.2 * RIGHT + 0.2 * DOWN,
            axes.get_left() + 0.2 * LEFT + 0.6 * DOWN,
            buff=0.18,
            color="#5DA9E9",
            stroke_width=4,
            max_tip_length_to_length_ratio=0.12,
        )

        self.add(
            title_group,
            statement_group,
            hint,
            arrow,
            secondary_grid,
            grid,
            axes,
            axis_labels,
            diagonal,
            curve_shadow,
            curve,
            points,
        )
