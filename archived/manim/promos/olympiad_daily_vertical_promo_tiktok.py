from manim import *
import numpy as np


config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 60


class OlympiadDailyVerticalPromoTikTok(Scene):
    COLOR_BG = "#0B1020"
    COLOR_PANEL = "#111827"
    COLOR_TEXT = "#E8EEF8"
    COLOR_NOTE = "#A8DADC"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_SOFT = "#90BE6D"
    COLOR_WARN = "#F4A261"

    def card(self, width, height, stroke_color="#2A3346"):
        return RoundedRectangle(
            corner_radius=0.18,
            width=width,
            height=height,
            stroke_color=stroke_color,
            stroke_width=2.0,
            fill_color=self.COLOR_PANEL,
            fill_opacity=0.95,
        )

    def chip(self, text, color):
        label = Tex(text, color=self.COLOR_TEXT).scale(0.48)
        box = RoundedRectangle(
            corner_radius=0.16,
            width=label.width + 0.42,
            height=label.height + 0.24,
            stroke_color=color,
            stroke_width=2.0,
            fill_color="#101827",
            fill_opacity=0.98,
        )
        label.move_to(box.get_center())
        return VGroup(box, label)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background()
        self.hook()
        self.flash_tools()
        self.daily_drop()
        self.cta()

    def add_background(self):
        glow_left = Circle(radius=3.1, fill_opacity=0.12, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(3.0 * LEFT + 4.8 * UP)
        glow_mid = Circle(radius=2.3, fill_opacity=0.10, stroke_opacity=0, fill_color="#2A9D8F")
        glow_mid.shift(2.4 * RIGHT + 0.7 * UP)
        glow_low = Circle(radius=2.7, fill_opacity=0.08, stroke_opacity=0, fill_color="#1E40AF")
        glow_low.shift(2.2 * LEFT + 4.9 * DOWN)
        self.add(glow_left, glow_mid, glow_low)

    def hook(self):
        title = Tex("Olympiad", " problems.", color=self.COLOR_TEXT).scale(1.22)
        title.set_color_by_tex("Olympiad", self.COLOR_ACCENT)
        title.to_edge(UP, buff=0.9)

        sub = Tex("Every day.", color=self.COLOR_MAIN).scale(0.86)
        sub.next_to(title, DOWN, buff=0.24)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=2.6)
        self.play(FadeIn(sub, shift=0.12 * DOWN), run_time=2.2)
        self.wait(1.5)

    def flash_tools(self):
        sum_tex = MathTex(r"\sum", color=self.COLOR_WARN).scale(1.8)
        int_tex = MathTex(r"\int", color=self.COLOR_MAIN).scale(2.0)
        pi_tex = MathTex(r"\pi", color=self.COLOR_ACCENT).scale(1.7)
        geo_tex = MathTex(r"\triangle", color=self.COLOR_SOFT).scale(1.65)
        e_tex = MathTex(r"e", color="#FF8FAB").scale(1.65)
        phi_tex = MathTex(r"\varphi", color="#C77DFF").scale(1.7)
        prime_tex = MathTex(r"\mathbb{P}", color="#FFD166").scale(1.55)

        board = VGroup()
        size = 0.22
        for r in range(4):
            for c in range(4):
                sq = Square(side_length=size, stroke_width=0.6, stroke_color="#E8EEF8")
                sq.set_fill("#E8EEF8" if (r + c) % 2 == 0 else "#3D4A63", opacity=0.95)
                sq.move_to(np.array([(c - 1.5) * size, (1.5 - r) * size, 0]))
                board.add(sq)
        knight = Tex("N", color=self.COLOR_ACCENT).scale(0.62)
        knight.move_to(board.get_center())
        chess_group = VGroup(board, knight).scale(1.1)

        row1 = VGroup(sum_tex, int_tex, pi_tex).arrange(RIGHT, buff=0.72)
        row2 = VGroup(e_tex, phi_tex, geo_tex).arrange(RIGHT, buff=0.78)
        row3 = VGroup(prime_tex, chess_group).arrange(RIGHT, buff=0.95)
        symbols = VGroup(row1, row2, row3).arrange(DOWN, buff=0.68)

        frame = self.card(6.8, 5.6, stroke_color=self.COLOR_MAIN)
        symbols.move_to(frame.get_center())
        group = VGroup(frame, symbols).move_to(ORIGIN + 0.55 * UP)

        tag = Tex("geometry  algebra  number theory  combinatorics", color=self.COLOR_NOTE).scale(0.50)
        tag.next_to(group, DOWN, buff=0.24)

        self.play(FadeIn(frame, scale=0.96), run_time=1.8)
        self.play(
            LaggedStart(
                FadeIn(sum_tex, scale=0.7),
                FadeIn(int_tex, scale=0.7),
                FadeIn(pi_tex, scale=0.7),
                FadeIn(e_tex, scale=0.7),
                FadeIn(phi_tex, scale=0.7),
                FadeIn(geo_tex, scale=0.7),
                FadeIn(prime_tex, scale=0.7),
                FadeIn(chess_group, scale=0.7),
                lag_ratio=0.12,
            ),
            run_time=3.1,
        )
        self.play(FadeIn(tag, shift=0.08 * DOWN), run_time=1.6)
        self.wait(1.6)
        self.play(FadeOut(VGroup(group, tag), scale=0.92), run_time=1.5)

    def daily_drop(self):
        card1 = self.card(7.0, 2.0, stroke_color=self.COLOR_ACCENT)
        txt1 = VGroup(
            Tex("I post", color=self.COLOR_TEXT).scale(0.88),
            Tex("daily.", color=self.COLOR_ACCENT).scale(1.18),
        ).arrange(DOWN, buff=0.12)
        txt1.move_to(card1.get_center())
        board1 = VGroup(card1, txt1).move_to(ORIGIN + 0.7 * UP)

        self.play(FadeIn(card1, scale=0.95), run_time=1.8)
        self.play(LaggedStart(*[FadeIn(m, shift=0.08 * UP) for m in txt1], lag_ratio=0.18), run_time=2.4)
        self.wait(1.4)
        self.play(FadeOut(board1, shift=0.1 * DOWN), run_time=1.4)

        card2 = self.card(7.2, 3.5, stroke_color=self.COLOR_MAIN)
        txt2 = VGroup(
            Tex("Hard problems.", color=self.COLOR_TEXT).scale(0.82),
            Tex("Clean ideas.", color=self.COLOR_SOFT).scale(0.86),
            Tex("Elegant proofs.", color=self.COLOR_WARN).scale(0.86),
        ).arrange(DOWN, buff=0.18)
        txt2.move_to(card2.get_center() + 0.35 * UP)

        chips = VGroup(
            self.chip("olympiad", self.COLOR_ACCENT),
            self.chip("proof", self.COLOR_MAIN),
            self.chip("trick", self.COLOR_WARN),
        ).arrange(RIGHT, buff=0.14).scale(0.95)
        chips.next_to(txt2, DOWN, buff=0.28)
        board2 = VGroup(card2, txt2, chips).move_to(ORIGIN + 0.55 * UP)

        self.play(FadeIn(card2, scale=0.95), run_time=1.8)
        self.play(LaggedStart(*[FadeIn(m, shift=0.08 * UP) for m in txt2], lag_ratio=0.16), run_time=2.8)
        self.play(LaggedStart(*[FadeIn(ch, shift=0.06 * UP) for ch in chips], lag_ratio=0.12), run_time=1.6)
        self.wait(2.0)

    def cta(self):
        cta_glow = RoundedRectangle(
            corner_radius=0.22,
            width=7.55,
            height=2.85,
            stroke_color=YELLOW,
            stroke_width=10,
            stroke_opacity=0.10,
            fill_opacity=0,
        )
        cta_card = self.card(7.25, 2.55, stroke_color=self.COLOR_ACCENT)
        cta_group = VGroup(
            Tex("Follow for more.", color=self.COLOR_ACCENT).scale(1.02),
            Tex("New olympiad-style problem tomorrow.", color=self.COLOR_TEXT).scale(0.50),
        ).arrange(DOWN, buff=0.18)
        cta_group.move_to(cta_card.get_center())

        footer = VGroup(cta_glow, cta_card, cta_group).to_edge(DOWN, buff=0.9)

        arrow = Arrow(
            1.0 * LEFT,
            1.0 * RIGHT,
            color=self.COLOR_MAIN,
            stroke_width=4.4,
            max_tip_length_to_length_ratio=0.12,
        ).scale(0.78)
        arrow.next_to(cta_group, DOWN, buff=0.18)

        original_card = cta_card.copy()
        original_glow = cta_glow.copy()
        bright_card = cta_card.copy().set_stroke(width=4.2).set_fill("#172036", opacity=1.0)
        bright_glow = cta_glow.copy().set_stroke(opacity=0.24)

        self.play(FadeIn(cta_glow, scale=0.95), FadeIn(cta_card, scale=0.96), run_time=1.8)
        self.play(LaggedStart(*[FadeIn(m, shift=0.08 * UP) for m in cta_group], lag_ratio=0.18), run_time=2.0)
        self.play(GrowArrow(arrow), run_time=1.3)
        self.wait(1.2)
        self.play(
            Transform(cta_card, bright_card),
            Transform(cta_glow, bright_glow),
            run_time=0.55,
        )
        self.play(
            Transform(cta_card, original_card.copy()),
            Transform(cta_glow, original_glow.copy()),
            run_time=0.55,
        )
        self.play(
            Transform(cta_card, bright_card.copy()),
            Transform(cta_glow, bright_glow.copy()),
            run_time=0.55,
        )
        self.play(
            Transform(cta_card, original_card.copy()),
            Transform(cta_glow, original_glow.copy()),
            run_time=0.55,
        )
        self.wait(5.2)
        self.play(FadeOut(VGroup(footer, arrow), shift=0.10 * DOWN), run_time=1.6)
