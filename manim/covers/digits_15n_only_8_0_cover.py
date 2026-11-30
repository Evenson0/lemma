from manim import *


class Digits15nOnly80Cover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_EIGHT = "#F4A261"
    COLOR_ZERO = "#90BE6D"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.5, fill_opacity=0.10, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.5 * LEFT + 1.6 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.8 * RIGHT + 2.0 * DOWN)
        glow_center = Circle(radius=2.4, fill_opacity=0.08, stroke_opacity=0, fill_color="#3B82F6")
        glow_center.shift(1.9 * RIGHT + 0.2 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("Digits of $15n$", color=self.COLOR_TEXT).scale(1.30)
        subtitle = Tex("Only 8 and 0 allowed", color=self.COLOR_NOTE).scale(0.68)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.18)
        title_group.to_edge(UP, buff=0.42)

        statement = VGroup(
            Tex(r"Find the smallest positive integer $n$ such that", color=self.COLOR_TEXT).scale(0.53),
            MathTex(r"\text{every digit of } 15n \text{ is } 8 \text{ or } 0", color=self.COLOR_MAIN).scale(0.82),
            Tex(r"No other digit may appear.", color=self.COLOR_NOTE).scale(0.48),
            Tex(r"What is the first such multiple of $15$?", color=self.COLOR_ACCENT).scale(0.58),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        statement[1].set_color_by_tex("8", self.COLOR_EIGHT)
        statement[1].set_color_by_tex("0", self.COLOR_ZERO)

        statement_panel = RoundedRectangle(
            corner_radius=0.16,
            width=7.15,
            height=3.85,
            stroke_color="#2A3346",
            stroke_width=1.8,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.92,
        )
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.06 * UP)
        statement_group.to_edge(LEFT, buff=0.40).shift(0.12 * DOWN)

        digits_top = VGroup(
            MathTex("8", color=self.COLOR_EIGHT).scale(2.4),
            MathTex("0", color=self.COLOR_ZERO).scale(2.4),
            MathTex("8", color=self.COLOR_EIGHT).scale(2.4),
            MathTex("8", color=self.COLOR_EIGHT).scale(2.4),
            MathTex("0", color=self.COLOR_ZERO).scale(2.4),
            MathTex("8", color=self.COLOR_EIGHT).scale(2.4),
            MathTex("8", color=self.COLOR_EIGHT).scale(2.4),
            MathTex("0", color=self.COLOR_ZERO).scale(2.4),
            MathTex("8", color=self.COLOR_EIGHT).scale(2.4),
        ).arrange(RIGHT, buff=0.28)
        digits_top.scale(0.88)

        digits_bottom = VGroup(
            Tex("Smallest $n$ ?", color=self.COLOR_NOTE).scale(0.68),
            MathTex(r"15n = \ ?\ ?\ ?\ ?", color=self.COLOR_ACCENT).scale(1.10),
        ).arrange(DOWN, buff=0.18)
        digits_bottom[1].set_color_by_tex("15n", self.COLOR_MAIN)

        digit_card = RoundedRectangle(
            corner_radius=0.18,
            width=5.95,
            height=3.55,
            stroke_color="#2A3346",
            stroke_width=2.0,
            fill_color="#101827",
            fill_opacity=0.90,
        )
        digit_glow = RoundedRectangle(
            corner_radius=0.18,
            width=6.25,
            height=3.85,
            stroke_color=self.COLOR_MAIN,
            stroke_width=12,
            stroke_opacity=0.10,
            fill_opacity=0,
        )
        digit_content = VGroup(digits_top, digits_bottom).arrange(DOWN, buff=0.42)
        digit_content.move_to(digit_card.get_center())
        digit_panel = VGroup(digit_glow, digit_card, digit_content)
        digit_panel.to_edge(RIGHT, buff=0.42).shift(0.05 * DOWN)

        badge = VGroup(
            Tex("MATH PUZZLE", color=BLACK).scale(0.42)
        )
        badge_bg = RoundedRectangle(
            corner_radius=0.12,
            width=2.05,
            height=0.52,
            stroke_width=0,
            fill_color=self.COLOR_ACCENT,
            fill_opacity=1.0,
        )
        badge.move_to(badge_bg.get_center())
        badge_group = VGroup(badge_bg, badge)
        badge_group.next_to(statement_group, UP, buff=0.18, aligned_edge=LEFT)

        arrow = Arrow(
            statement_group.get_right() + 0.22 * RIGHT + 0.05 * DOWN,
            digit_panel.get_left() + 0.16 * LEFT,
            buff=0.20,
            color=self.COLOR_MAIN,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.12,
        )

        sparks = VGroup(
            Star(n=6, outer_radius=0.12, inner_radius=0.06, color=self.COLOR_ACCENT, fill_opacity=1.0).shift(5.55 * RIGHT + 2.25 * UP),
            Star(n=6, outer_radius=0.09, inner_radius=0.045, color=self.COLOR_EIGHT, fill_opacity=1.0).shift(4.65 * RIGHT + 1.55 * UP),
            Star(n=6, outer_radius=0.08, inner_radius=0.04, color=self.COLOR_ZERO, fill_opacity=1.0).shift(5.9 * RIGHT + 0.95 * DOWN),
        )

        self.add(
            title_group,
            badge_group,
            statement_group,
            arrow,
            digit_panel,
            sparks,
        )
