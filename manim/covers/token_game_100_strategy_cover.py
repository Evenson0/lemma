from manim import *
import numpy as np


class TokenGame100StrategyCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_P1 = "#90BE6D"
    COLOR_P2 = "#F4A261"

    def make_token_grid(self, cols=10, rows=10, radius=0.08, spacing=0.26):
        tokens = VGroup()
        for row in range(rows):
            for col in range(cols):
                dot = Circle(
                    radius=radius,
                    stroke_width=1.1,
                    stroke_color=WHITE,
                    fill_color=self.COLOR_MAIN,
                    fill_opacity=0.96,
                )
                dot.move_to(np.array([(col - (cols - 1) / 2) * spacing, ((rows - 1) / 2 - row) * spacing, 0]))
                tokens.add(dot)
        return tokens

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.6, fill_opacity=0.11, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.6 * LEFT + 1.5 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(5.0 * RIGHT + 1.8 * DOWN)
        glow_center = Circle(radius=2.5, fill_opacity=0.08, stroke_opacity=0, fill_color="#1E40AF")
        glow_center.shift(1.9 * RIGHT + 0.1 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("100-Token Game", color=self.COLOR_TEXT).scale(1.28)
        subtitle = Tex("Can you force the win?", color=self.COLOR_NOTE).scale(0.66)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.18)
        title_group.to_edge(UP, buff=0.42)

        statement = VGroup(
            Tex(r"There are $100$ tokens on the table.", color=self.COLOR_TEXT).scale(0.52),
            Tex(r"Each turn removes $5,6,7,8,9$ or $10$ tokens.", color=self.COLOR_TEXT).scale(0.48),
            Tex(r"The player who removes the last token wins.", color=self.COLOR_NOTE).scale(0.46),
            MathTex(r"\text{Who has the winning strategy?}", color=self.COLOR_ACCENT).scale(0.74),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)

        statement_panel = RoundedRectangle(
            corner_radius=0.18,
            width=6.95,
            height=3.55,
            stroke_color="#2A3346",
            stroke_width=1.7,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.93,
        )
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.05 * UP)
        statement_group.to_edge(LEFT, buff=0.45).shift(0.22 * DOWN)

        tokens = self.make_token_grid()
        frame = RoundedRectangle(
            corner_radius=0.20,
            width=5.7,
            height=4.55,
            stroke_color="#2A3346",
            stroke_width=2.0,
            fill_color="#101827",
            fill_opacity=0.90,
        )
        outer_glow = RoundedRectangle(
            corner_radius=0.22,
            width=5.98,
            height=4.85,
            stroke_color=self.COLOR_MAIN,
            stroke_width=12,
            stroke_opacity=0.10,
            fill_opacity=0,
        )

        top_band = VGroup(*tokens[:40])
        mid_band = VGroup(*tokens[40:80])
        low_band = VGroup(*tokens[80:])
        top_band.set_fill(self.COLOR_MAIN, opacity=0.96)
        mid_band.set_fill("#6FB7D5", opacity=0.96)
        low_band.set_fill(self.COLOR_P2, opacity=0.96)

        question = Tex("Who wins?", color=self.COLOR_ACCENT).scale(0.92)
        prompt = Tex("Find the winning strategy", color=self.COLOR_NOTE).scale(0.50)
        moves = MathTex(r"5,\ 6,\ 7,\ 8,\ 9,\ 10").scale(0.98)
        moves.set_color(self.COLOR_TEXT)

        right_content = VGroup(tokens, question, prompt, moves).arrange(DOWN, buff=0.24)
        right_content.move_to(frame.get_center()).shift(0.05 * UP)
        right_panel = VGroup(outer_glow, frame, right_content)
        right_panel.to_edge(RIGHT, buff=0.42).shift(0.05 * DOWN)

        badge_bg = RoundedRectangle(
            corner_radius=0.12,
            width=2.0,
            height=0.50,
            stroke_width=0,
            fill_color=self.COLOR_ACCENT,
            fill_opacity=1.0,
        )
        badge_text = Tex("MATH PUZZLE", color=BLACK).scale(0.38)
        badge_text.move_to(badge_bg.get_center())
        badge = VGroup(badge_bg, badge_text)
        badge.next_to(statement_group, UP, buff=0.18, aligned_edge=LEFT)

        arrow = Arrow(
            statement_group.get_right() + 0.22 * RIGHT + 0.08 * DOWN,
            right_panel.get_left() + 0.18 * LEFT,
            buff=0.18,
            color=self.COLOR_MAIN,
            stroke_width=4.8,
            max_tip_length_to_length_ratio=0.12,
        )

        sparks = VGroup(
            Star(n=6, outer_radius=0.11, inner_radius=0.055, color=self.COLOR_ACCENT, fill_opacity=1.0).shift(5.65 * RIGHT + 2.35 * UP),
            Star(n=6, outer_radius=0.09, inner_radius=0.045, color=self.COLOR_P2, fill_opacity=1.0).shift(4.8 * RIGHT + 1.65 * UP),
            Star(n=6, outer_radius=0.08, inner_radius=0.04, color=self.COLOR_P1, fill_opacity=1.0).shift(5.95 * RIGHT + 1.00 * DOWN),
        )

        self.add(
            title_group,
            badge,
            statement_group,
            arrow,
            right_panel,
            sparks,
        )
