from manim import *
import numpy as np


config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 60


class OlympiadDailyVerticalPromo(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_SOFT = "#90BE6D"
    COLOR_WARN = "#F4A261"
    COLOR_GRID = "#243041"

    def make_card(self, width, height, stroke_color="#2A3346", fill_color=None, fill_opacity=0.92):
        if fill_color is None:
            fill_color = self.COLOR_PANEL
        return RoundedRectangle(
            corner_radius=0.18,
            width=width,
            height=height,
            stroke_color=stroke_color,
            stroke_width=1.8,
            fill_color=fill_color,
            fill_opacity=fill_opacity,
        )

    def glow_layer(self):
        glow_left = Circle(radius=3.1, fill_opacity=0.12, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(3.0 * LEFT + 4.6 * UP)
        glow_mid = Circle(radius=2.4, fill_opacity=0.09, stroke_opacity=0, fill_color="#2A9D8F")
        glow_mid.shift(2.4 * RIGHT + 0.8 * UP)
        glow_low = Circle(radius=2.8, fill_opacity=0.08, stroke_opacity=0, fill_color="#1E40AF")
        glow_low.shift(2.0 * LEFT + 4.8 * DOWN)
        return VGroup(glow_left, glow_mid, glow_low)

    def chip(self, text, color, scale=0.62):
        label = Tex(text, color=self.COLOR_TEXT).scale(scale)
        box = RoundedRectangle(
            corner_radius=0.16,
            width=label.width + 0.45,
            height=label.height + 0.28,
            stroke_color=color,
            stroke_width=2.0,
            fill_color="#101827",
            fill_opacity=0.96,
        )
        label.move_to(box.get_center())
        return VGroup(box, label)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add(self.glow_layer())

        self.opening_hook()
        self.math_tool_showcase()
        self.daily_message()
        self.olympiad_message()
        self.call_to_action()

    def opening_hook(self):
        title = Tex("Math tools.\\\nOlympiad energy.", color=self.COLOR_TEXT).scale(0.88)
        title.set_color_by_tex("Math", self.COLOR_MAIN)
        title.set_color_by_tex("Olympiad", self.COLOR_ACCENT)
        title.to_edge(UP, buff=0.9)

        subtitle = Tex("Short, sharp, elegant problems.", color=self.COLOR_NOTE).scale(0.46)
        subtitle.next_to(title, DOWN, buff=0.28)

        self.play(FadeIn(title, shift=0.25 * DOWN), run_time=1.0)
        self.play(FadeIn(subtitle, shift=0.12 * DOWN), run_time=0.8)
        self.wait(0.3)

    def math_tool_showcase(self):
        compass_body = Line(0.9 * UP, 0.1 * DOWN, color=self.COLOR_TEXT, stroke_width=5)
        compass_leg_l = Line(0.1 * DOWN, 0.7 * DOWN + 0.55 * LEFT, color=self.COLOR_MAIN, stroke_width=5)
        compass_leg_r = Line(0.1 * DOWN, 0.7 * DOWN + 0.55 * RIGHT, color=self.COLOR_ACCENT, stroke_width=5)
        compass_joint = Dot(0.9 * UP, color=self.COLOR_WARN, radius=0.08)
        compass_circle = Circle(radius=0.82, color=self.COLOR_SOFT, stroke_width=3).shift(0.82 * DOWN)
        compass = VGroup(compass_circle, compass_body, compass_leg_l, compass_leg_r, compass_joint).scale(0.82)

        ruler = Rectangle(width=2.5, height=0.38, stroke_color=self.COLOR_TEXT, fill_color="#162033", fill_opacity=0.9)
        ruler_ticks = VGroup(*[
            Line(
                ruler.get_left() + RIGHT * (0.22 + 0.18 * i),
                ruler.get_left() + RIGHT * (0.22 + 0.18 * i) + DOWN * (0.08 if i % 2 else 0.15),
                color=self.COLOR_NOTE,
                stroke_width=2,
            )
            for i in range(12)
        ])
        ruler_group = VGroup(ruler, ruler_ticks).rotate(10 * DEGREES).scale(0.95)

        axes = Axes(
            x_range=[-2, 2, 1],
            y_range=[-2, 2, 1],
            x_length=2.5,
            y_length=2.5,
            axis_config={"color": "#BFC7D5", "stroke_width": 2},
            tips=False,
        )
        parabola = axes.plot(lambda x: 0.45 * x * x - 1.0, x_range=[-1.9, 1.9], color=self.COLOR_MAIN, stroke_width=4)
        point = Dot(axes.c2p(1, -0.55), color=self.COLOR_ACCENT, radius=0.07)
        graph_group = VGroup(axes, parabola, point).scale(0.82)

        matrix = MobjectMatrix(
            [[MathTex("a"), MathTex("b")], [MathTex("c"), MathTex("d")]],
            left_bracket="(",
            right_bracket=")",
        ).scale(0.78)
        matrix.set_color(self.COLOR_SOFT)

        symbols = VGroup(
            MathTex(r"\sum", color=self.COLOR_WARN).scale(1.35),
            MathTex(r"\int", color=self.COLOR_MAIN).scale(1.45),
            MathTex(r"\pi", color=self.COLOR_ACCENT).scale(1.30),
        ).arrange(RIGHT, buff=0.35)

        top_row = VGroup(compass, ruler_group).arrange(RIGHT, buff=0.7)
        bottom_row = VGroup(graph_group, matrix).arrange(RIGHT, buff=0.8)
        tool_grid = VGroup(top_row, symbols, bottom_row).arrange(DOWN, buff=0.65)

        panel = self.make_card(width=7.6, height=7.3)
        tool_grid.move_to(panel.get_center())
        tool_group = VGroup(panel, tool_grid)
        tool_group.move_to(ORIGIN + 0.3 * UP)

        label = Tex("Geometry. Algebra. Number theory. Combinatorics.", color=self.COLOR_NOTE).scale(0.36)
        label.next_to(tool_group, DOWN, buff=0.28)

        self.play(
            FadeIn(panel, scale=0.96),
            LaggedStart(
                GrowFromCenter(compass),
                FadeIn(ruler_group, shift=0.15 * RIGHT),
                FadeIn(symbols, shift=0.10 * UP),
                FadeIn(graph_group, shift=0.15 * LEFT),
                FadeIn(matrix, shift=0.12 * RIGHT),
                lag_ratio=0.14,
            ),
            run_time=2.0,
        )
        self.play(FadeIn(label, shift=0.1 * DOWN), run_time=0.7)
        self.wait(0.4)

        self.play(
            tool_group.animate.scale(0.84).to_edge(UP, buff=2.7),
            FadeOut(label, shift=0.1 * DOWN),
            run_time=1.0,
        )

    def daily_message(self):
        card = self.make_card(width=7.3, height=2.5, stroke_color=self.COLOR_MAIN, fill_color="#101827", fill_opacity=0.95)
        line1 = Tex("I post", color=self.COLOR_TEXT).scale(0.76)
        line2 = Tex("every single day", color=self.COLOR_ACCENT).scale(0.94)
        group = VGroup(line1, line2).arrange(DOWN, buff=0.16)
        group.move_to(card.get_center())
        board = VGroup(card, group).move_to(ORIGIN + 1.0 * DOWN)

        self.play(FadeIn(card, scale=0.96), run_time=0.8)
        self.play(
            LaggedStart(
                FadeIn(line1, shift=0.10 * UP),
                FadeIn(line2, shift=0.10 * UP),
                lag_ratio=0.18,
            ),
            run_time=1.1,
        )
        self.wait(0.35)
        self.play(FadeOut(board, shift=0.12 * DOWN), run_time=0.7)

    def olympiad_message(self):
        card = self.make_card(width=7.4, height=4.0, stroke_color=self.COLOR_ACCENT, fill_color="#101827", fill_opacity=0.96)
        line1 = Tex("Olympiad-style", color=self.COLOR_MAIN).scale(0.86)
        line2 = Tex("problems,", color=self.COLOR_TEXT).scale(0.82)
        line3 = Tex("ideas,", color=self.COLOR_SOFT).scale(0.82)
        line4 = Tex("and elegant proofs.", color=self.COLOR_WARN).scale(0.82)
        text_group = VGroup(line1, line2, line3, line4).arrange(DOWN, buff=0.16)
        text_group.move_to(card.get_center() + 0.35 * UP)

        chips_row1 = VGroup(
            self.chip("proofs", self.COLOR_MAIN, scale=0.54),
            self.chip("ideas", self.COLOR_SOFT, scale=0.54),
        ).arrange(RIGHT, buff=0.16)
        chips_row2 = VGroup(
            self.chip("tricks", self.COLOR_WARN, scale=0.54),
            self.chip("beauty", self.COLOR_ACCENT, scale=0.54),
        ).arrange(RIGHT, buff=0.16)
        chips = VGroup(chips_row1, chips_row2).arrange(DOWN, buff=0.14)
        chips.next_to(text_group, DOWN, buff=0.30)

        board = VGroup(card, text_group, chips).move_to(ORIGIN + 0.85 * DOWN)

        self.play(FadeIn(card, scale=0.96), run_time=0.8)
        self.play(
            LaggedStart(
                FadeIn(line1, shift=0.10 * UP),
                FadeIn(line2, shift=0.10 * UP),
                FadeIn(line3, shift=0.10 * UP),
                FadeIn(line4, shift=0.10 * UP),
                lag_ratio=0.15,
            ),
            run_time=1.4,
        )
        self.play(
            LaggedStart(
                *[FadeIn(chip, shift=0.08 * UP) for chip in chips_row1],
                *[FadeIn(chip, shift=0.08 * UP) for chip in chips_row2],
                lag_ratio=0.10,
            ),
            run_time=1.0,
        )
        self.wait(0.35)
        self.play(board.animate.shift(0.35 * UP), run_time=0.7)

    def call_to_action(self):
        cta_card = self.make_card(width=7.4, height=2.8, stroke_color=self.COLOR_ACCENT, fill_color="#101827", fill_opacity=0.96)
        cta_glow = RoundedRectangle(
            corner_radius=0.20,
            width=7.7,
            height=3.1,
            stroke_color=YELLOW,
            stroke_width=10,
            stroke_opacity=0.10,
            fill_opacity=0,
        )

        cta1 = Tex("Follow me", color=self.COLOR_ACCENT).scale(1.06)
        cta2 = Tex("to see the next ones.", color=self.COLOR_TEXT).scale(0.64)
        cta3 = Tex("A new problem every day.", color=self.COLOR_NOTE).scale(0.46)
        cta_group = VGroup(cta1, cta2, cta3).arrange(DOWN, buff=0.18)
        cta_group.move_to(cta_card.get_center())

        footer = VGroup(cta_glow, cta_card, cta_group)
        footer.to_edge(DOWN, buff=0.9)

        swipe = Arrow(
            start=1.2 * LEFT,
            end=1.2 * RIGHT,
            color=self.COLOR_MAIN,
            stroke_width=4.5,
            max_tip_length_to_length_ratio=0.12,
        ).scale(0.7)
        swipe.next_to(cta3, DOWN, buff=0.22)

        self.play(FadeIn(cta_glow, scale=0.94), FadeIn(cta_card, scale=0.96), run_time=0.9)
        self.play(
            LaggedStart(
                FadeIn(cta1, shift=0.12 * UP),
                FadeIn(cta2, shift=0.10 * UP),
                FadeIn(cta3, shift=0.08 * UP),
                lag_ratio=0.15,
            ),
            run_time=1.2,
        )
        self.play(GrowArrow(swipe), run_time=0.8)
        self.wait(1.2)
