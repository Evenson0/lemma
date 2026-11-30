from manim import *

config.pixel_width = 3840
config.pixel_height = 2160
config.frame_rate = 60


class CubicIntegerFactorizationCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_ROOT = "#90BE6D"
    COLOR_WARN = "#F4A261"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.4, fill_opacity=0.12, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.4 * LEFT + 1.1 * UP)
        glow_right = Circle(radius=2.8, fill_opacity=0.10, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.0 * RIGHT + 1.9 * DOWN)
        self.add(glow_left, glow_right)

        title = Tex("Problem", color=BLUE_B).scale(1.42).to_edge(UP, buff=0.42)

        statement = VGroup(
            Tex(r"Let $a,b,c$ be distinct integers.", color=self.COLOR_NOTE).scale(0.98),
            Tex(r"Can the polynomial", color=self.COLOR_NOTE).scale(0.98),
            MathTex(r"(x-a)(x-b)(x-c)-1").scale(1.68),
            Tex(r"be factored into the product of two polynomials", color=self.COLOR_NOTE).scale(0.86),
            Tex(r"with integer coefficients?", color=self.COLOR_NOTE).scale(0.86),
        ).arrange(DOWN, buff=0.26)
        statement.move_to(ORIGIN).shift(0.10 * DOWN)
        statement[2].set_color_by_tex("a", self.COLOR_ROOT)
        statement[2].set_color_by_tex("b", self.COLOR_ROOT)
        statement[2].set_color_by_tex("c", self.COLOR_ROOT)
        statement[2].set_color_by_tex("-1", self.COLOR_WARN)

        self.add(
            title,
            statement,
        )
