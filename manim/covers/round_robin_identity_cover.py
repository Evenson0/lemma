from manim import *
import numpy as np


class RoundRobinIdentityCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_W = "#4CC9F0"
    COLOR_L = "#FF6B6B"
    COLOR_ACCENT = "#F9C74F"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.5, fill_opacity=0.10, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.5 * LEFT + 1.6 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.8 * RIGHT + 2.0 * DOWN)
        self.add(glow_left, glow_right)

        title = Tex("Round-Robin Identity", color=self.COLOR_TEXT).scale(1.16)
        subtitle = Tex("Can you spot why the totals match?", color=self.COLOR_NOTE).scale(0.60)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.18)
        title_group.to_edge(UP, buff=0.55)

        statement = VGroup(
            Tex(r"In a round-robin tournament with $n$ players,", color=self.COLOR_TEXT).scale(0.49),
            Tex(r"each player plays exactly one match against every other player.", color=self.COLOR_TEXT).scale(0.44),
            Tex(r"There are no ties, so every match gives one win and one loss.", color=self.COLOR_NOTE).scale(0.42),
            Tex(r"Let $W_k$ be the wins of $P_k$, and $L_k$ the losses.", color=self.COLOR_TEXT).scale(0.44),
            MathTex(r"\sum_{k=1}^{n} W_k^2 = \sum_{k=1}^{n} L_k^2", color=self.COLOR_ACCENT).scale(0.74),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)

        statement_panel = RoundedRectangle(
            corner_radius=0.16,
            width=6.9,
            height=3.8,
            stroke_color="#2A3346",
            stroke_width=1.6,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.92,
        )
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.06 * UP)
        statement_group.to_edge(LEFT, buff=0.5).shift(0.18 * DOWN)

        n_players = 6
        radius = 2.05
        center = 3.35 * RIGHT + 0.1 * DOWN
        angles = np.linspace(0, TAU, n_players, endpoint=False)
        positions = [center + radius * np.array([np.cos(a), np.sin(a), 0]) for a in angles]

        ring = Circle(radius=radius, color=GRAY_B, stroke_opacity=0.28).move_to(center)
        nodes = VGroup()
        labels = VGroup()
        for i, pos in enumerate(positions):
            node_color = interpolate_color(BLUE_D, TEAL_C, i / (n_players - 1))
            dot = Circle(radius=0.16, color=WHITE, fill_color=node_color, fill_opacity=1.0, stroke_width=2)
            dot.move_to(pos)
            label = MathTex(f"P_{{{i+1}}}", color=self.COLOR_TEXT).scale(0.48).move_to(dot.get_center())
            nodes.add(dot)
            labels.add(label)

        edges = VGroup()
        for a, b in [(0, 1), (0, 3), (1, 2), (2, 4), (4, 0), (5, 2), (3, 5), (1, 4)]:
            edge = CurvedArrow(
                positions[a],
                positions[b],
                angle=0.22,
                tip_length=0.14,
                stroke_width=2.4,
                color=self.COLOR_ACCENT,
            )
            edges.add(edge)

        eq_hint = VGroup(
            MathTex(r"\sum W_k=\sum L_k", color=self.COLOR_W).scale(0.74),
            Tex("One win, one loss in every match", color=self.COLOR_NOTE).scale(0.42),
        ).arrange(DOWN, buff=0.08)
        eq_hint.next_to(statement_group, DOWN, buff=0.32, aligned_edge=LEFT)

        self.add(
            title_group,
            statement_group,
            eq_hint,
            ring,
            edges,
            nodes,
            labels,
        )
