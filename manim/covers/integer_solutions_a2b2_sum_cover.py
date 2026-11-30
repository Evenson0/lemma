from manim import *


class IntegerSolutionsA2B2SumCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_ODD = "#F4A261"
    COLOR_EVEN = "#90BE6D"
    COLOR_ALERT = "#FF6B6B"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.5, fill_opacity=0.10, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.5 * LEFT + 1.6 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.8 * RIGHT + 2.0 * DOWN)
        glow_center = Circle(radius=2.4, fill_opacity=0.08, stroke_opacity=0, fill_color="#1E40AF")
        glow_center.shift(2.2 * RIGHT + 0.1 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("Integer Solutions", color=self.COLOR_TEXT).scale(1.28)
        subtitle = Tex("Can you solve this Diophantine equation?", color=self.COLOR_NOTE).scale(0.62)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.18)
        title_group.to_edge(UP, buff=0.44)

        statement = VGroup(
            Tex(r"Find all integer triples $(a,b,c)$ such that", color=self.COLOR_TEXT).scale(0.50),
            MathTex(r"a^2+b^2+c^2=a^2b^2", color=self.COLOR_MAIN).scale(0.88),
            Tex(r"Determine all solutions in integers.", color=self.COLOR_NOTE).scale(0.50),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)

        statement_panel = RoundedRectangle(
            corner_radius=0.18,
            width=7.05,
            height=3.25,
            stroke_color="#2A3346",
            stroke_width=1.8,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.92,
        )
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.05 * UP)
        statement_group.move_to(ORIGIN).shift(0.10 * DOWN)

        badge_bg = RoundedRectangle(
            corner_radius=0.12,
            width=2.05,
            height=0.50,
            stroke_width=0,
            fill_color=self.COLOR_ACCENT,
            fill_opacity=1.0,
        )
        badge_text = Tex("NUMBER THEORY", color=BLACK).scale(0.34)
        badge_text.move_to(badge_bg.get_center())
        badge = VGroup(badge_bg, badge_text)
        badge.next_to(statement_group, UP, buff=0.18, aligned_edge=LEFT)

        self.add(
            title_group,
            badge,
            statement_group,
        )
