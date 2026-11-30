from manim import *


class SophieGermainPrimeFormCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_FACTOR = "#90BE6D"
    COLOR_WARN = "#F4A261"

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.5, fill_opacity=0.10, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.5 * LEFT + 1.6 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.8 * RIGHT + 2.0 * DOWN)
        self.add(glow_left, glow_right)

        title = Tex("Prime of the Form", color=self.COLOR_TEXT).scale(1.36)
        subtitle = MathTex(r"p=x^4+4y^4", color=self.COLOR_ACCENT).scale(1.22)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.16)
        title_group.to_edge(UP, buff=0.45)

        problem_title = Tex("Problem", color=self.COLOR_NOTE).scale(0.90)
        problem = VGroup(
            Tex(r"Find all primes $p$", color=self.COLOR_TEXT).scale(0.82),
            Tex(r"that can be written as", color=self.COLOR_TEXT).scale(0.72),
            MathTex(r"p=x^4+4y^4", color=self.COLOR_ACCENT).scale(1.34),
            Tex(r"with $x,y$ positive integers.", color=self.COLOR_NOTE).scale(0.66),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        problem[2].set_color_by_tex("p", self.COLOR_MAIN)
        problem[2].set_color_by_tex("x", self.COLOR_WARN)
        problem[2].set_color_by_tex("y", self.COLOR_FACTOR)

        problem_content = VGroup(problem_title, problem).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        problem_panel = RoundedRectangle(
            corner_radius=0.16,
            width=6.65,
            height=4.45,
            stroke_color="#2A3346",
            stroke_width=1.8,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.93,
        )
        problem_content.move_to(problem_panel.get_center()).shift(0.04 * UP)
        problem_group = VGroup(problem_panel, problem_content)
        problem_group.to_edge(LEFT, buff=0.38).shift(0.25 * DOWN)

        definition_title = Tex("Definition", color=self.COLOR_NOTE).scale(0.90)
        definition = VGroup(
            Tex(r"For prime $p$,", color=self.COLOR_TEXT).scale(0.82),
            MathTex(r"p=ab").scale(1.42),
            Tex(r"forces", color=self.COLOR_NOTE).scale(0.70),
            MathTex(r"a=1\quad \text{or}\quad b=1").scale(1.24),
        ).arrange(DOWN, buff=0.22)
        definition[1].set_color_by_tex("p", self.COLOR_MAIN)
        definition[3].set_color_by_tex("a=1", self.COLOR_FACTOR)
        definition[3].set_color_by_tex("b=1", self.COLOR_WARN)

        definition_content = VGroup(definition_title, definition).arrange(DOWN, buff=0.24)
        definition_panel = RoundedRectangle(
            corner_radius=0.16,
            width=5.98,
            height=4.45,
            stroke_color="#2A3346",
            stroke_width=1.8,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.93,
        )
        definition_content.move_to(definition_panel.get_center()).shift(0.04 * UP)
        definition_group = VGroup(definition_panel, definition_content)
        definition_group.to_edge(RIGHT, buff=0.38).shift(0.25 * DOWN)

        self.add(
            title_group,
            problem_group,
            definition_group,
        )
