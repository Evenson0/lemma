from manim import *


class DigitSum1000NoSolutionCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_SUM = "#90BE6D"
    COLOR_MOD = "#F4A261"
    COLOR_ALERT = "#FF6B6B"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.5, fill_opacity=0.10, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.5 * LEFT + 1.6 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.8 * RIGHT + 2.0 * DOWN)
        glow_center = Circle(radius=2.4, fill_opacity=0.08, stroke_opacity=0, fill_color="#3B82F6")
        glow_center.shift(1.9 * RIGHT + 0.2 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("Digit Sum Equation", color=self.COLOR_TEXT).scale(1.26)
        title.to_edge(UP, buff=0.52)

        statement = VGroup(
            Tex(r"Let $s(n)$ be the sum of the digits of $n$.", color=self.COLOR_TEXT).scale(0.54),
            Tex(r"Find all integers $n$ such that", color=self.COLOR_TEXT).scale(0.54),
            MathTex(r"n+s(n)+s(s(n))=1000", color=self.COLOR_MAIN).scale(0.84),
            Tex(r"Find all integer solutions.", color=self.COLOR_ACCENT).scale(0.58),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        statement[2].set_color_by_tex("n", self.COLOR_MAIN)
        statement[2].set_color_by_tex("s(n)", self.COLOR_SUM)
        statement[2].set_color_by_tex("s(s(n))", self.COLOR_SUM)
        statement[2].set_color_by_tex("1000", self.COLOR_ACCENT)

        statement_panel = RoundedRectangle(
            corner_radius=0.16,
            width=8.70,
            height=4.20,
            stroke_color="#2A3346",
            stroke_width=1.8,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.92,
        )
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.06 * UP)
        statement_group.move_to(ORIGIN).shift(0.15 * DOWN)

        badge = VGroup(
            Tex("NUMBER THEORY", color=BLACK).scale(0.37)
        )
        badge_bg = RoundedRectangle(
            corner_radius=0.12,
            width=2.25,
            height=0.52,
            stroke_width=0,
            fill_color=self.COLOR_ACCENT,
            fill_opacity=1.0,
        )
        badge.move_to(badge_bg.get_center())
        badge_group = VGroup(badge_bg, badge)
        badge_group.next_to(statement_group, UP, buff=0.18, aligned_edge=LEFT)

        self.add(
            title,
            badge_group,
            statement_group,
        )
