from manim import *
import numpy as np

config.pixel_width = 3840
config.pixel_height = 2160
config.frame_rate = 60


class ChipColorInvariantCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_RED = "#FF6B6B"
    COLOR_WHITE = "#F8F9FA"
    COLOR_BLUE = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"

    def chip(self, color, radius=0.15):
        stroke = "#E5E7EB" if color == self.COLOR_WHITE else WHITE
        return Circle(
            radius=radius,
            stroke_width=1.8,
            stroke_color=stroke,
            fill_color=color,
            fill_opacity=0.96,
        )

    def chip_stack(self, color, count, label):
        chips = VGroup()
        cols = 6
        rows = int(np.ceil(count / cols))
        spacing = 0.18
        for index in range(count):
            row = index // cols
            col = index % cols
            chip = self.chip(color, radius=0.072)
            chip.move_to(
                np.array(
                    [
                        (col - (cols - 1) / 2) * spacing,
                        ((rows - 1) / 2 - row) * spacing,
                        0,
                    ]
                )
            )
            chips.add(chip)

        chips_frame = RoundedRectangle(
            corner_radius=0.09,
            width=1.30,
            height=1.05,
            stroke_color="#2A3346",
            stroke_width=1.2,
            fill_color="#0F172A",
            fill_opacity=0.55,
        )
        chips.move_to(chips_frame.get_center())

        number = MathTex(str(count)).scale(0.76)
        number.set_color(color if color != self.COLOR_WHITE else self.COLOR_TEXT)
        name = Tex(label, color=self.COLOR_NOTE).scale(0.38)
        return VGroup(VGroup(chips_frame, chips), number, name).arrange(DOWN, buff=0.09)

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.5, fill_opacity=0.10, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.5 * LEFT + 1.6 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.8 * RIGHT + 2.0 * DOWN)
        glow_center = Circle(radius=2.45, fill_opacity=0.07, stroke_opacity=0, fill_color="#1E40AF")
        glow_center.shift(1.7 * RIGHT + 0.15 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("Chip Replacement Game", color=self.COLOR_TEXT).scale(1.20)
        subtitle = Tex("Can two colours ever match?", color=self.COLOR_NOTE).scale(0.64)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.18)
        title_group.to_edge(UP, buff=0.46)

        statement = VGroup(
            Tex(r"Start with $11$ red chips, $30$ white chips,", color=self.COLOR_TEXT).scale(0.50),
            Tex(r"and $19$ blue chips.", color=self.COLOR_TEXT).scale(0.50),
            Tex(r"Replace any two different colours", color=self.COLOR_NOTE).scale(0.46),
            Tex(r"by two chips of the third colour.", color=self.COLOR_NOTE).scale(0.46),
            MathTex(r"\text{Can two counts become equal?}", color=self.COLOR_ACCENT).scale(0.72),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)

        statement_panel = RoundedRectangle(
            corner_radius=0.16,
            width=6.85,
            height=3.75,
            stroke_color="#2A3346",
            stroke_width=1.7,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.93,
        )
        statement_group = VGroup(statement_panel, statement)
        statement.move_to(statement_panel.get_center()).shift(0.05 * UP)
        statement_group.to_edge(LEFT, buff=0.48).shift(0.16 * DOWN)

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

        stacks = VGroup(
            self.chip_stack(self.COLOR_RED, 11, "red"),
            self.chip_stack(self.COLOR_WHITE, 30, "white"),
            self.chip_stack(self.COLOR_BLUE, 19, "blue"),
        ).arrange(RIGHT, buff=0.52)

        question = VGroup(
            MathTex(r"r=w?", color=self.COLOR_ACCENT).scale(0.86),
            MathTex(r"w=b?", color=self.COLOR_ACCENT).scale(0.86),
            MathTex(r"r=b?", color=self.COLOR_ACCENT).scale(0.86),
        ).arrange(RIGHT, buff=0.38)

        visual_content = VGroup(stacks, question).arrange(DOWN, buff=0.44)

        visual_card = RoundedRectangle(
            corner_radius=0.18,
            width=5.95,
            height=4.10,
            stroke_color="#2A3346",
            stroke_width=2.0,
            fill_color="#101827",
            fill_opacity=0.90,
        )
        visual_glow = RoundedRectangle(
            corner_radius=0.20,
            width=6.25,
            height=4.40,
            stroke_color=self.COLOR_BLUE,
            stroke_width=12,
            stroke_opacity=0.10,
            fill_opacity=0,
        )
        visual_content.move_to(visual_card.get_center()).shift(0.03 * UP)
        visual_panel = VGroup(visual_glow, visual_card, visual_content)
        visual_panel.to_edge(RIGHT, buff=0.42).shift(0.12 * DOWN)

        arrow = Arrow(
            statement_group.get_right() + 0.22 * RIGHT + 0.04 * DOWN,
            visual_panel.get_left() + 0.16 * LEFT,
            buff=0.18,
            color=self.COLOR_BLUE,
            stroke_width=4.8,
            max_tip_length_to_length_ratio=0.12,
        )

        swap_hint = VGroup(
            self.chip(self.COLOR_RED, radius=0.12),
            Text("+", color=self.COLOR_NOTE).scale(0.38),
            self.chip(self.COLOR_WHITE, radius=0.12),
            MathTex(r"\longmapsto", color=self.COLOR_NOTE).scale(0.55),
            self.chip(self.COLOR_BLUE, radius=0.12),
            self.chip(self.COLOR_BLUE, radius=0.12),
        ).arrange(RIGHT, buff=0.10)
        swap_hint.next_to(visual_panel, DOWN, buff=0.24)

        self.add(
            title_group,
            badge,
            statement_group,
            arrow,
            visual_panel,
            swap_hint,
        )
