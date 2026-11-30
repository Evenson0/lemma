from manim import *
import numpy as np


class CircularAdjacentProductMaximumCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_GOOD = "#90BE6D"

    def build_circle_arrangement(self, values, radius=2.0, center=ORIGIN):
        n = len(values)
        ring = Circle(radius=radius, color=GRAY_B, stroke_opacity=0.28).move_to(center)
        angles = np.linspace(PI / 2, PI / 2 - TAU, n, endpoint=False)

        nodes = VGroup()
        labels = VGroup()
        edges = VGroup()
        products = VGroup()

        positions = []
        for value, angle in zip(values, angles):
            pos = center + radius * np.array([np.cos(angle), np.sin(angle), 0.0])
            positions.append(pos)
            fill = interpolate_color(BLUE_D, TEAL_C, (value - 1) / max(1, n - 1))
            node = Circle(
                radius=0.19,
                stroke_color=WHITE,
                stroke_width=2.0,
                fill_color=fill,
                fill_opacity=1.0,
            ).move_to(pos)
            label = MathTex(str(value), color=self.COLOR_TEXT).scale(0.56).move_to(pos)
            nodes.add(node)
            labels.add(label)

        for i in range(n):
            start = positions[i]
            end = positions[(i + 1) % n]
            edge = Line(start, end, color=GRAY_C, stroke_width=2.2, stroke_opacity=0.60)
            midpoint = 0.5 * (start + end)
            direction = midpoint - center
            norm = np.linalg.norm(direction)
            if norm > 1e-8:
                midpoint = midpoint + 0.18 * direction / norm
            prod = values[i] * values[(i + 1) % n]
            prod_label = MathTex(str(prod), color=self.COLOR_NOTE).scale(0.38).move_to(midpoint)
            edges.add(edge)
            products.add(prod_label)

        return VGroup(ring, edges, nodes, labels, products)

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.5, fill_opacity=0.10, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.5 * LEFT + 1.6 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.8 * RIGHT + 2.0 * DOWN)
        glow_center = Circle(radius=2.4, fill_opacity=0.08, stroke_opacity=0, fill_color="#1E3A8A")
        glow_center.shift(2.4 * RIGHT + 0.1 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("Maximum Circular Sum", color=self.COLOR_TEXT).scale(1.18)
        subtitle = Tex("Which arrangement gives the largest value?", color=self.COLOR_NOTE).scale(0.60)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.18)
        title_group.to_edge(UP, buff=0.50)

        statement = VGroup(
            Tex(r"Let $\{x_1,\dots,x_n\}=\{1,2,\dots,n\}$.", color=self.COLOR_TEXT).scale(0.49),
            Tex(r"Arrange the numbers on a circle and maximize", color=self.COLOR_TEXT).scale(0.46),
            MathTex(r"x_1x_2+x_2x_3+\cdots+x_nx_1", color=self.COLOR_ACCENT).scale(0.74),
            Tex(r"The key move is a local reversal that increases the sum.", color=self.COLOR_NOTE).scale(0.40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)

        statement_panel = RoundedRectangle(
            corner_radius=0.16,
            width=6.85,
            height=3.35,
            stroke_color="#2A3346",
            stroke_width=1.6,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.92,
        )
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.04 * UP)
        statement_group.to_edge(LEFT, buff=0.48).shift(0.18 * DOWN)

        badge_bg = RoundedRectangle(
            corner_radius=0.12,
            width=2.25,
            height=0.52,
            stroke_width=0,
            fill_color=self.COLOR_ACCENT,
            fill_opacity=1.0,
        )
        badge_text = Tex("OLYMPIAD STYLE", color=BLACK).scale(0.34)
        badge_text.move_to(badge_bg.get_center())
        badge = VGroup(badge_bg, badge_text)
        badge.next_to(statement_group, UP, buff=0.18, aligned_edge=LEFT)

        circle = self.build_circle_arrangement([1, 2, 4, 6, 8, 7, 5, 3], radius=1.85, center=3.55 * RIGHT + 0.10 * DOWN)
        highlight = VGroup(
            circle[2][3].copy().set_stroke(self.COLOR_ACCENT, width=4).set_fill(opacity=1),
            circle[2][4].copy().set_stroke(self.COLOR_ACCENT, width=4).set_fill(opacity=1),
            circle[2][5].copy().set_stroke(self.COLOR_ACCENT, width=4).set_fill(opacity=1),
        )

        arrow = Arrow(
            statement_group.get_right() + 0.22 * RIGHT + 0.06 * DOWN,
            circle.get_left() + 0.16 * LEFT,
            buff=0.18,
            color=self.COLOR_MAIN,
            stroke_width=4.2,
            max_tip_length_to_length_ratio=0.12,
        )

        self.add(
            title_group,
            badge,
            statement_group,
            arrow,
            circle,
            highlight,
        )
