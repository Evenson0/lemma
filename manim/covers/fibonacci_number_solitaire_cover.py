from manim import *

config.pixel_width = 3840
config.pixel_height = 2160
config.frame_rate = 60


class FibonacciNumberSolitaireCover(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_SOFT = "#90BE6D"
    COLOR_WARN = "#F4A261"

    def make_cell(self, value, active=False, ghost=False):
        color = self.COLOR_WARN if active else self.COLOR_MAIN
        if ghost:
            color = self.COLOR_NOTE

        box = RoundedRectangle(
            corner_radius=0.13,
            width=0.76,
            height=0.56,
            stroke_color=color,
            stroke_width=2.0,
            stroke_opacity=0.35 if ghost else 1.0,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.28 if ghost else 0.88,
        )
        label = MathTex(str(value)).scale(0.58).set_color(color)
        label.set_opacity(0.42 if ghost else 1.0)
        label.move_to(box.get_center())
        return VGroup(box, label)

    def construct(self):
        self.camera.background_color = self.COLOR_BG

        glow_left = Circle(radius=3.6, fill_opacity=0.11, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.6 * LEFT + 1.5 * UP)
        glow_right = Circle(radius=3.0, fill_opacity=0.08, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(5.0 * RIGHT + 1.8 * DOWN)
        glow_center = Circle(radius=2.5, fill_opacity=0.08, stroke_opacity=0, fill_color="#1E40AF")
        glow_center.shift(2.0 * RIGHT + 0.15 * UP)
        self.add(glow_left, glow_right, glow_center)

        title = Tex("Number Solitaire", color=self.COLOR_TEXT).scale(1.32)
        subtitle = Tex("A hidden Fibonacci invariant", color=self.COLOR_NOTE).scale(0.66)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.18)
        title_group.to_edge(UP, buff=0.44)

        statement = VGroup(
            Tex(r"Start with a finite set $S$ of distinct integers,", color=self.COLOR_TEXT).scale(0.42),
            Tex(r"with smallest element $0$ and largest element $n$.", color=self.COLOR_TEXT).scale(0.42),
            Tex(r"If $m,m+1\in S$ but $m+2\notin S$, then we may", color=self.COLOR_NOTE).scale(0.39),
            Tex(r"remove $m$ and $m+1$ from $S$ and replace them by $m+2$.", color=self.COLOR_NOTE).scale(0.37),
            Tex(r"Show that we can continue until all integers", color=self.COLOR_TEXT).scale(0.39),
            Tex(r"differ by at least $2$, and whose largest element", color=self.COLOR_TEXT).scale(0.39),
            Tex(r"is either $n$ or $n+1$.", color=self.COLOR_ACCENT).scale(0.46),
        )
        statement.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        statement[2:].shift(0.20 * DOWN)
        statement[4:].shift(0.22 * DOWN)

        statement_panel = RoundedRectangle(
            corner_radius=0.18,
            width=7.55,
            height=5.15,
            stroke_color="#2A3346",
            stroke_width=1.8,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.93,
        )
        statement.move_to(statement_panel.get_center()).shift(0.05 * UP)
        statement_group = VGroup(statement_panel, statement)
        statement_group.to_edge(LEFT, buff=0.48).shift(0.16 * DOWN)

        row_before = VGroup(
            self.make_cell(0),
            self.make_cell(1),
            self.make_cell(2, active=True),
            self.make_cell(3, active=True),
            self.make_cell(4, ghost=True),
            self.make_cell(6),
        ).arrange(RIGHT, buff=0.13)

        arrow = MathTex(r"\Longrightarrow", color=self.COLOR_NOTE).scale(0.82)

        row_after = VGroup(
            self.make_cell(0),
            self.make_cell(1),
            self.make_cell(4, active=True),
            self.make_cell(6),
        ).arrange(RIGHT, buff=0.13)

        move_label = MathTex(r"2,\;3\longmapsto 4", color=self.COLOR_WARN).scale(0.84)
        move_visual = VGroup(row_before, arrow, row_after, move_label).arrange(DOWN, buff=0.32)

        visual_card = RoundedRectangle(
            corner_radius=0.18,
            width=5.85,
            height=4.20,
            stroke_color="#2A3346",
            stroke_width=2.0,
            fill_color="#101827",
            fill_opacity=0.90,
        )
        visual_glow = RoundedRectangle(
            corner_radius=0.22,
            width=6.18,
            height=4.52,
            stroke_color=self.COLOR_MAIN,
            stroke_width=12,
            stroke_opacity=0.10,
            fill_opacity=0,
        )
        move_visual.move_to(visual_card.get_center())
        visual_panel = VGroup(visual_glow, visual_card, move_visual)
        visual_panel.to_edge(RIGHT, buff=0.46).shift(0.12 * DOWN)

        connector = Arrow(
            statement_group.get_right() + 0.22 * RIGHT,
            visual_panel.get_left() + 0.16 * LEFT,
            buff=0.18,
            color=self.COLOR_MAIN,
            stroke_width=4.8,
            max_tip_length_to_length_ratio=0.12,
        )

        self.add(
            title_group,
            statement_group,
            connector,
            visual_panel,
        )
