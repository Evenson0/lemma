from manim import *
config.pixel_width = 3840
config.pixel_height = 2160
config.frame_rate = 60


class IncreasingFunctionFFN3NCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_SOFT = "#90BE6D"
    COLOR_WARN = "#F4A261"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.6, fill_opacity=0.11, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.6 * LEFT + 1.5 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(5.0 * RIGHT + 1.8 * DOWN)
        glow_center = Circle(radius=2.5, fill_opacity=0.08, stroke_opacity=0, fill_color="#1E40AF")
        glow_center.shift(2.0 * RIGHT + 0.15 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("Increasing Function", color=self.COLOR_TEXT).scale(1.28)
        title.to_edge(UP, buff=0.52)

        statement = VGroup(
            Tex(r"Consider the following problem.", color=self.COLOR_NOTE).scale(0.58),
            Tex(r"Let $f$ be a function from the positive integers", color=self.COLOR_TEXT).scale(0.50),
            Tex(r"into the positive integers such that", color=self.COLOR_TEXT).scale(0.50),
            MathTex(r"f(n+1)>f(n)", color=self.COLOR_MAIN).scale(0.86),
            MathTex(r"f(f(n))=3n", color=self.COLOR_ACCENT).scale(0.92),
            Tex(r"for all positive integers $n$.", color=self.COLOR_NOTE).scale(0.50),
            Tex(r"Find $f(100)$.", color=self.COLOR_TEXT).scale(0.62),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)

        statement_panel = RoundedRectangle(
            corner_radius=0.18,
            width=8.4,
            height=4.85,
            stroke_color="#2A3346",
            stroke_width=1.9,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.93,
        )
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.05 * UP)
        statement_group.move_to(ORIGIN).shift(0.10 * DOWN)

        question_glow = RoundedRectangle(
            corner_radius=0.22,
            width=8.72,
            height=5.17,
            stroke_color=self.COLOR_MAIN,
            stroke_width=12,
            stroke_opacity=0.10,
            fill_opacity=0,
        )
        statement_visual = VGroup(question_glow, statement_group)

        self.add(
            title,
            statement_visual,
        )
