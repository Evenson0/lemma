from manim import *


class DifferenceProcessParityCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_WARN = "#F4A261"
    COLOR_EVEN = "#90BE6D"
    COLOR_ODD = "#FF6B6B"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.6, fill_opacity=0.11, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.6 * LEFT + 1.5 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(5.0 * RIGHT + 1.8 * DOWN)
        glow_center = Circle(radius=2.5, fill_opacity=0.08, stroke_opacity=0, fill_color="#1E40AF")
        glow_center.shift(2.0 * RIGHT + 0.15 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("Difference Process", color=self.COLOR_TEXT).scale(1.26)
        subtitle = Tex("Does the last number end even or odd?", color=self.COLOR_NOTE).scale(0.66)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.18)
        title_group.to_edge(UP, buff=0.44)

        statement = VGroup(
            Tex(r"Start with the set $\{1,2,\dots,n\}$.", color=self.COLOR_TEXT).scale(0.51),
            Tex(r"At each step, choose $a\le b$ and replace them by $b-a$.", color=self.COLOR_TEXT).scale(0.45),
            Tex(r"Continue until only one integer remains.", color=self.COLOR_NOTE).scale(0.44),
            MathTex(r"\text{Determine the parity of the final integer.}", color=self.COLOR_ACCENT).scale(0.70),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)

        statement_panel = RoundedRectangle(
            corner_radius=0.18,
            width=9.1,
            height=4.15,
            stroke_color="#2A3346",
            stroke_width=1.7,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.93,
        )
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.05 * UP)
        statement_group.move_to(ORIGIN).shift(0.15 * DOWN)

        question = MathTex(r"\text{even or odd?}", color=self.COLOR_ACCENT).scale(1.00)
        question.next_to(statement_group, DOWN, buff=0.34)

        self.add(
            title_group,
            statement_group,
            question,
        )
