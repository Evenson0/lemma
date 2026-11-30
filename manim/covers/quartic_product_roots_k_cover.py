from manim import *


class QuarticProductRootsKCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_PAIR = "#90BE6D"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.6, fill_opacity=0.11, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.6 * LEFT + 1.5 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(5.0 * RIGHT + 1.8 * DOWN)
        glow_center = Circle(radius=2.5, fill_opacity=0.08, stroke_opacity=0, fill_color="#1E40AF")
        glow_center.shift(1.8 * RIGHT + 0.15 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("Quartic Roots", color=self.COLOR_TEXT).scale(1.58)
        title.to_edge(UP, buff=0.42)

        statement = VGroup(
            Tex(r"The product of two zeros of", color=self.COLOR_TEXT).scale(0.72),
            MathTex(r"x^4-18x^3+kx^2+200x-1984=0").scale(0.96),
            Tex(r"is", color=self.COLOR_NOTE).scale(0.64),
            MathTex(r"-32").scale(1.36).set_color(self.COLOR_PAIR),
            Tex(r"Find $k$.", color=self.COLOR_ACCENT).scale(0.86),
        ).arrange(DOWN, buff=0.22)
        statement[1].set_color_by_tex("k", self.COLOR_ACCENT)

        panel = RoundedRectangle(
            corner_radius=0.18,
            width=10.45,
            height=4.95,
            stroke_color="#2A3346",
            stroke_width=1.9,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.93,
        )
        panel_glow = RoundedRectangle(
            corner_radius=0.22,
            width=10.78,
            height=5.28,
            stroke_color=self.COLOR_MAIN,
            stroke_width=12,
            stroke_opacity=0.10,
            fill_opacity=0,
        )

        statement.move_to(panel.get_center()).shift(0.03 * UP)
        panel_group = VGroup(panel_glow, panel, statement)
        panel_group.move_to(ORIGIN).shift(0.10 * DOWN)

        self.add(
            title,
            panel_group,
        )
