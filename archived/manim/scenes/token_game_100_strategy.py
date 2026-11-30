from manim import *
from pathlib import Path
import numpy as np


class TokenGame100Strategy(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_P1 = "#90BE6D"
    COLOR_P2 = "#F4A261"
    COLOR_ALERT = "#FF6B6B"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.25)
        self.wait(0.3)

    def clear_board(self):
        if self.mobjects:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.85)
        self.play(self.camera.frame.animate.scale(1.0).move_to(ORIGIN), run_time=0.35)

    def pulse_tex(self, eq, tex, color, run_time=0.9):
        parts = eq.get_parts_by_tex(tex)
        if not parts:
            return
        group = VGroup(*parts)
        self.play(group.animate.set_color(color), run_time=0.25)
        self.play(Circumscribe(group, color=color, fade_out=True, buff=0.08), run_time=run_time)

    def add_background_glow(self):
        glow_left = Circle(radius=3.4, fill_opacity=0.12, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.4 * LEFT + 1.1 * UP)
        glow_right = Circle(radius=2.8, fill_opacity=0.10, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.0 * RIGHT + 1.9 * DOWN)
        self.add(glow_left, glow_right)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def make_token_grid(self):
        tokens = VGroup()
        for row in range(10):
            for col in range(10):
                dot = Circle(
                    radius=0.10,
                    stroke_width=1.3,
                    stroke_color=WHITE,
                    fill_color=self.COLOR_MAIN,
                    fill_opacity=0.95,
                )
                dot.move_to(np.array([(col - 4.5) * 0.33, (4.5 - row) * 0.33, 0]))
                tokens.add(dot)
        return tokens

    def make_pair_table(self):
        header = VGroup(
            Tex("Opponent", color=self.COLOR_NOTE).scale(0.46),
            Tex("You", color=self.COLOR_NOTE).scale(0.46),
        ).arrange(RIGHT, buff=1.0)

        rows = VGroup()
        for n in range(5, 11):
            row = VGroup(
                MathTex(str(n)).scale(0.66).set_color(self.COLOR_P2),
                MathTex(str(15 - n)).scale(0.66).set_color(self.COLOR_P1),
            ).arrange(RIGHT, buff=1.5)
            rows.add(row)

        rows.arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        table = VGroup(header, rows).arrange(DOWN, buff=0.22)
        frame = RoundedRectangle(
            corner_radius=0.16,
            width=3.4,
            height=3.45,
            stroke_color=GRAY_C,
            stroke_opacity=0.45,
        )
        frame.set_fill("#111827", opacity=0.78)
        frame.move_to(table.get_center())
        table.move_to(frame.get_center())
        return VGroup(frame, table)

    def make_remaining_bar(self, value, color):
        width = 3.3
        height = 0.28
        frame = RoundedRectangle(
            corner_radius=0.08,
            width=width,
            height=height,
            stroke_color=GRAY_B,
            stroke_width=1.4,
            stroke_opacity=0.55,
        )
        frame.set_fill("#111827", opacity=0.80)

        fill = RoundedRectangle(
            corner_radius=0.08,
            width=max(0.08, width * value / 100),
            height=height,
            stroke_opacity=0,
            fill_color=color,
            fill_opacity=0.92,
        )
        fill.align_to(frame, LEFT)
        fill.shift((fill.width - frame.width) / 2 * RIGHT)

        label = MathTex(str(value)).scale(0.54)
        label.set_color(color)
        label.next_to(frame, LEFT, buff=0.16)

        return VGroup(label, frame, fill)

    def make_tokens_with_counter(self, count, highlight_color):
        tokens = self.make_token_grid().scale(0.72)
        active = VGroup(*tokens[:count])
        removed = VGroup(*tokens[count:])
        if len(removed) > 0:
            removed.set_fill(opacity=0.12)
            removed.set_stroke(opacity=0.14)

        active.set_fill(highlight_color, opacity=0.95)
        active.set_stroke(WHITE, opacity=1.0)

        number = MathTex(str(count)).scale(0.92).set_color(highlight_color)
        label = Tex("tokens left", color=self.COLOR_NOTE).scale(0.42)
        counter = VGroup(number, label).arrange(DOWN, buff=0.04)

        frame = RoundedRectangle(
            corner_radius=0.16,
            width=3.5,
            height=3.45,
            stroke_color=GRAY_C,
            stroke_opacity=0.42,
        )
        frame.set_fill("#111827", opacity=0.42)
        visual = VGroup(tokens, counter)
        visual.arrange(DOWN, buff=0.18)
        visual.move_to(frame.get_center())

        return VGroup(frame, visual)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.simulation_losing_line()
        self.simulation_winning_line()
        self.first_move_visual()
        self.general_strategy()
        self.why_it_works()
        self.final_conclusion()
        self.celebration_fadeout()

    def intro_problem(self):
        title = Tex("100-Token Game", color=BLUE_B).scale(1.02).to_edge(UP)
        lines = VGroup(
            Tex(r"There are $100$ tokens on the table.", color=self.COLOR_NOTE).scale(0.62),
            Tex(r"At each turn, a player removes $5,6,7,8,9$ or $10$ tokens.", color=self.COLOR_NOTE).scale(0.62),
            Tex(r"The player who removes the last token wins.", color=self.COLOR_NOTE).scale(0.62),
            Tex(r"Which player has a winning strategy?", color=self.COLOR_ACCENT).scale(0.72),
        ).arrange(DOWN, buff=0.18)
        lines.next_to(title, DOWN, buff=0.34)

        self.play(FadeIn(title, shift=0.2 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.16), run_time=3.0)
        self.wait(0.9)
        self.clear_board()

    def simulation_losing_line(self):
        title = Tex("A wrong start", color=self.COLOR_ALERT).scale(0.92).to_edge(UP)
        subtitle = Tex(
            r"Suppose the first player starts with $7$ instead of $10$.",
            color=self.COLOR_NOTE,
        ).scale(0.58)
        subtitle.next_to(title, DOWN, buff=0.18)

        t1 = Tex(r"Then $93$ tokens remain.", color=self.COLOR_NOTE).scale(0.62)
        eq1 = MathTex(r"100-7=93").scale(1.05)
        eq1.set_color_by_tex("100", self.COLOR_MAIN)
        eq1.set_color_by_tex("7", self.COLOR_P1)
        eq1.set_color_by_tex("93", self.COLOR_ALERT)

        t2 = Tex(r"The second player can now aim for totals of $15$.", color=self.COLOR_NOTE).scale(0.58)
        seq = VGroup(
            MathTex("93").set_color(self.COLOR_ALERT),
            MathTex(r"\to"),
            MathTex("78").set_color(self.COLOR_P2),
            MathTex(r"\to"),
            MathTex("63").set_color(self.COLOR_P2),
            MathTex(r"\to"),
            MathTex("48").set_color(self.COLOR_P2),
            MathTex(r"\to"),
            MathTex("33").set_color(self.COLOR_P2),
            MathTex(r"\to"),
            MathTex("18").set_color(self.COLOR_P2),
            MathTex(r"\to"),
            MathTex("3").set_color(self.COLOR_P2),
        ).arrange(RIGHT, buff=0.18).scale(0.92)

        t3 = Tex(
            r"From $3$, the first player cannot move, since the minimum move is $5$.",
            color=self.COLOR_ALERT,
        ).scale(0.58)

        states = [
            self.make_tokens_with_counter(100, self.COLOR_MAIN),
            self.make_tokens_with_counter(93, self.COLOR_ALERT),
            self.make_tokens_with_counter(78, self.COLOR_P2),
            self.make_tokens_with_counter(63, self.COLOR_P2),
            self.make_tokens_with_counter(48, self.COLOR_P2),
            self.make_tokens_with_counter(33, self.COLOR_P2),
            self.make_tokens_with_counter(18, self.COLOR_P2),
            self.make_tokens_with_counter(3, self.COLOR_P2),
        ]
        state_group = VGroup(*states)
        for state in state_group:
            state.to_edge(RIGHT, buff=0.58).shift(0.22 * DOWN)

        left = VGroup(t1, eq1, t2, seq, t3).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        left.to_edge(LEFT, buff=0.75).shift(0.28 * DOWN)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=0.9)
        self.play(FadeIn(subtitle, shift=0.1 * DOWN), run_time=0.8)
        self.slow_write(t1, run_time=1.4)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_ALERT, fade_out=True), run_time=1.8)
        self.slow_write(t2, run_time=1.4)
        self.play(FadeIn(states[0], shift=0.10 * LEFT), run_time=1.0)
        self.play(TransformMatchingShapes(states[0], states[1]), run_time=1.25)
        self.play(LaggedStart(*[FadeIn(item, shift=0.06 * UP) for item in seq], lag_ratio=0.08), run_time=2.0)
        current_state = states[1]
        for next_state in states[2:]:
            self.play(TransformMatchingShapes(current_state, next_state), run_time=1.0)
            current_state = next_state
        self.slow_write(t3, run_time=1.6)
        self.play(Circumscribe(current_state, color=self.COLOR_ALERT, fade_out=True), run_time=1.0)
        self.wait(0.9)
        self.clear_board()

    def simulation_winning_line(self):
        title = Tex("A good start", color=self.COLOR_P1).scale(0.92).to_edge(UP)
        subtitle = Tex(
            r"Now start by removing $10$ tokens.",
            color=self.COLOR_NOTE,
        ).scale(0.60)
        subtitle.next_to(title, DOWN, buff=0.18)

        t1 = Tex(r"This leaves $90$ tokens.", color=self.COLOR_NOTE).scale(0.62)
        eq1 = MathTex(r"100-10=90").scale(1.08)
        eq1.set_color_by_tex("100", self.COLOR_MAIN)
        eq1.set_color_by_tex("10", self.COLOR_P1)
        eq1.set_color_by_tex("90", self.COLOR_ACCENT)

        t2 = Tex(r"If the opponent removes $6$, remove $9$.", color=self.COLOR_NOTE).scale(0.60)
        eq2 = MathTex(r"6+9=15").scale(1.02)
        eq2.set_color_by_tex("6", self.COLOR_P2)
        eq2.set_color_by_tex("9", self.COLOR_P1)
        eq2.set_color_by_tex("15", self.COLOR_ACCENT)

        seq = VGroup(
            MathTex("90").set_color(self.COLOR_ACCENT),
            MathTex(r"\to"),
            MathTex("75").set_color(self.COLOR_MAIN),
            MathTex(r"\to"),
            MathTex("60").set_color(self.COLOR_MAIN),
            MathTex(r"\to"),
            MathTex("45").set_color(self.COLOR_MAIN),
            MathTex(r"\to"),
            MathTex("30").set_color(self.COLOR_MAIN),
            MathTex(r"\to"),
            MathTex("15").set_color(self.COLOR_ACCENT),
            MathTex(r"\to"),
            MathTex("0").set_color(self.COLOR_P1),
        ).arrange(RIGHT, buff=0.18).scale(0.94)

        t3 = Tex(r"This already suggests the right invariant: complete blocks of $15$.", color=self.COLOR_P1).scale(0.58)

        states = [
            self.make_tokens_with_counter(100, self.COLOR_MAIN),
            self.make_tokens_with_counter(90, self.COLOR_ACCENT),
            self.make_tokens_with_counter(75, self.COLOR_MAIN),
            self.make_tokens_with_counter(60, self.COLOR_MAIN),
            self.make_tokens_with_counter(45, self.COLOR_MAIN),
            self.make_tokens_with_counter(30, self.COLOR_MAIN),
            self.make_tokens_with_counter(15, self.COLOR_ACCENT),
            self.make_tokens_with_counter(0, self.COLOR_P1),
        ]
        state_group = VGroup(*states)
        for state in state_group:
            state.to_edge(RIGHT, buff=0.58).shift(0.22 * DOWN)

        left = VGroup(t1, eq1, t2, eq2, seq, t3).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        left.to_edge(LEFT, buff=0.75).shift(0.22 * DOWN)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=0.9)
        self.play(FadeIn(subtitle, shift=0.1 * DOWN), run_time=0.8)
        self.slow_write(t1, run_time=1.4)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_ACCENT, fade_out=True), run_time=1.8)
        self.slow_write(t2, run_time=1.4)
        self.play(Write(eq2), run_time=1.3)
        self.pulse_tex(eq2, "15", self.COLOR_ACCENT, run_time=0.7)
        self.play(FadeIn(states[0], shift=0.10 * LEFT), run_time=1.0)
        self.play(TransformMatchingShapes(states[0], states[1]), run_time=1.25)
        self.play(LaggedStart(*[FadeIn(item, shift=0.06 * UP) for item in seq], lag_ratio=0.08), run_time=2.0)
        current_state = states[1]
        for next_state in states[2:]:
            self.play(TransformMatchingShapes(current_state, next_state), run_time=1.0)
            current_state = next_state
        self.slow_write(t3, run_time=1.5)
        self.play(Circumscribe(current_state, color=self.COLOR_P1, fade_out=True), run_time=1.0)
        self.wait(0.9)
        self.clear_board()

    def first_move_visual(self):
        title = Tex("The right first move", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"The strategy begins by removing $10$ tokens.", color=self.COLOR_NOTE).scale(0.64)
        t1.next_to(title, DOWN, buff=0.25)

        tokens = self.make_token_grid().shift(0.9 * LEFT + 0.25 * DOWN)
        counter = MathTex(r"100").scale(1.18).set_color(self.COLOR_MAIN)
        counter_label = Tex("tokens", color=self.COLOR_NOTE).scale(0.54)
        counter_group = VGroup(counter, counter_label).arrange(DOWN, buff=0.06)
        counter_group.next_to(tokens, RIGHT, buff=1.0)

        eq = MathTex(r"100-10=90").scale(1.06)
        eq.set_color_by_tex("100", self.COLOR_MAIN)
        eq.set_color_by_tex("10", self.COLOR_P1)
        eq.set_color_by_tex("90", self.COLOR_ACCENT)
        eq.next_to(counter_group, DOWN, buff=0.32)
        eq.shift(0.55 * RIGHT)

        removed = VGroup(*tokens[-10:])
        removed_target = removed.copy().set_fill(self.COLOR_P1).set_stroke(self.COLOR_P1)

        self.slow_write(title, run_time=1.2)
        self.slow_write(t1, run_time=1.6)
        self.play(LaggedStart(*[GrowFromCenter(tok) for tok in tokens], lag_ratio=0.01), run_time=2.3)
        self.play(FadeIn(counter_group, shift=0.1 * LEFT), run_time=0.8)
        self.wait(0.4)
        self.play(removed.animate.become(removed_target), run_time=0.5)
        self.play(
            LaggedStart(*[FadeOut(tok, scale=0.7) for tok in removed], lag_ratio=0.04),
            Transform(counter, MathTex(r"90").scale(1.18).set_color(self.COLOR_ACCENT).move_to(counter)),
            run_time=1.5,
        )
        self.play(Write(eq), run_time=2.4)
        self.play(Circumscribe(eq, color=self.COLOR_ACCENT, fade_out=True), run_time=1.1)
        self.wait(0.9)
        self.clear_board()

    def general_strategy(self):
        title = Tex("General strategy", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"After that, control each pair of moves.", color=self.COLOR_NOTE).scale(0.68)
        eq1 = MathTex(r"\text{Opponent removes } n,\qquad 5 \le n \le 10").scale(0.90)
        eq1.set_color_by_tex("n", self.COLOR_P2)
        eq1.set_color_by_tex("5", self.COLOR_P2)
        eq1.set_color_by_tex("10", self.COLOR_P2)

        eq2 = MathTex(r"\text{Then remove } 15-n").scale(1.06)
        eq2.set_color_by_tex("15-n", self.COLOR_P1)

        eq3 = MathTex(r"5 \le 15-n \le 10").scale(0.96)
        eq3.set_color_by_tex("15-n", self.COLOR_P1)

        eq4 = MathTex(r"n+(15-n)=15").scale(1.10)
        eq4.set_color_by_tex("n", self.COLOR_P2)
        eq4.set_color_by_tex("15-n", self.COLOR_P1)
        eq4.set_color_by_tex("15", self.COLOR_ACCENT)

        left_group = VGroup(title, t1, eq1, eq2, eq3, eq4).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        left_group.to_edge(LEFT, buff=0.8).shift(0.25 * DOWN)

        pair_table = self.make_pair_table()
        pair_table.to_edge(RIGHT, buff=0.95).shift(0.12 * DOWN)

        brace_text = Tex(r"Every answer completes $15$", color=self.COLOR_NOTE).scale(0.48)
        brace = Brace(pair_table, DOWN, color=GRAY_B)
        brace_text.next_to(brace, DOWN, buff=0.08)

        self.slow_write(title, run_time=1.2)
        self.slow_write(t1, run_time=1.5)
        self.slow_write(eq1, run_time=1.7)
        self.slow_write(eq2, run_time=1.6)
        self.pulse_tex(eq2, "15-n", self.COLOR_P1, run_time=0.7)
        self.slow_write(eq3, run_time=1.5)
        self.slow_write(eq4, run_time=1.6)
        self.play(FadeIn(pair_table, shift=0.15 * LEFT), run_time=0.9)
        self.play(GrowFromCenter(brace), FadeIn(brace_text, shift=0.08 * UP), run_time=0.8)
        self.pulse_tex(eq4, "15", self.COLOR_ACCENT, run_time=0.8)
        self.wait(1.0)
        self.clear_board()

    def why_it_works(self):
        title = Tex("Why it works", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"After the first move, $90$ tokens remain.", color=self.COLOR_NOTE).scale(0.66)
        eq1 = MathTex(r"90 = 6 \times 15").scale(1.14)
        eq1.set_color_by_tex("90", self.COLOR_MAIN)
        eq1.set_color_by_tex("15", self.COLOR_ACCENT)

        t2 = Tex(r"Each full pair of turns removes exactly $15$ tokens.", color=self.COLOR_NOTE).scale(0.62)

        sequence = VGroup(
            MathTex("90").set_color(self.COLOR_MAIN),
            MathTex(r"\to"),
            MathTex("75").set_color(self.COLOR_MAIN),
            MathTex(r"\to"),
            MathTex("60").set_color(self.COLOR_MAIN),
            MathTex(r"\to"),
            MathTex("45").set_color(self.COLOR_MAIN),
            MathTex(r"\to"),
            MathTex("30").set_color(self.COLOR_MAIN),
            MathTex(r"\to"),
            MathTex("15").set_color(self.COLOR_ACCENT),
            MathTex(r"\to"),
            MathTex("0").set_color(self.COLOR_P1),
        ).arrange(RIGHT, buff=0.18).scale(0.94)

        t3 = Tex(r"The first player always finishes each block of $15$.", color=self.COLOR_NOTE).scale(0.62)
        t4 = Tex(r"So the last move is also made by the first player.", color=self.COLOR_P1).scale(0.70)

        group = VGroup(title, t1, eq1, t2, sequence, t3, t4).arrange(DOWN, buff=0.28).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.5)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_ACCENT, fade_out=True), run_time=1.9)
        self.slow_write(group[3], run_time=1.5)
        self.play(LaggedStart(*[FadeIn(item, shift=0.08 * UP) for item in sequence], lag_ratio=0.08), run_time=2.2)
        self.pulse_tex(eq1, "15", self.COLOR_ACCENT, run_time=0.8)
        self.slow_write(group[5], run_time=1.7)
        self.slow_write(group[6], run_time=1.7)
        self.wait(1.0)
        self.clear_board()

    def final_conclusion(self):
        title = Tex("Conclusion", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"The first player has a winning strategy:", color=self.COLOR_NOTE).scale(0.68)
        rule1 = Tex(r"1. Remove $10$ tokens on the first move.").scale(0.68)
        rule2 = Tex(r"2. If the opponent removes $n$, remove $15-n$.").scale(0.68)
        rule2.set_color_by_tex(r"$n$", self.COLOR_P2)
        rule2.set_color_by_tex(r"$15-n$", self.COLOR_P1)

        final_box = MathTex(r"\boxed{\text{First player wins}}").scale(1.14)
        final_box.set_color(self.COLOR_ACCENT)

        note = Tex(r"This keeps every pair of moves equal to $15$.", color=self.COLOR_NOTE).scale(0.58)
        note2 = Tex(r"Hence the first player takes the last token.", color=self.COLOR_P1).scale(0.62)
        top_group = VGroup(title, t1, rule1, rule2, note, note2).arrange(DOWN, buff=0.24).move_to(ORIGIN)
        top_group.shift(0.45 * UP)
        final_box.next_to(top_group, DOWN, buff=0.72)

        frame = SurroundingRectangle(
            final_box,
            color=self.COLOR_ACCENT,
            buff=0.20,
            stroke_width=3.0,
            corner_radius=0.12,
        )
        glow_box = SurroundingRectangle(
            final_box,
            color=YELLOW,
            buff=0.32,
            stroke_width=8.0,
            stroke_opacity=0.18,
            corner_radius=0.18,
        )

        self.slow_write(title, run_time=1.2)
        self.slow_write(t1, run_time=1.5)
        self.slow_write(rule1, run_time=1.6)
        self.slow_write(rule2, run_time=1.7)
        self.slow_write(note, run_time=1.4)
        self.slow_write(note2, run_time=1.5)
        self.play(
            Write(final_box),
            FadeIn(glow_box, scale=0.92),
            Create(frame),
            run_time=2.1,
        )
        self.wait(1.8)

    def celebration_fadeout(self):
        colors = [YELLOW, BLUE_B, GREEN_B, RED_B, PURPLE_B]
        rng = np.random.default_rng(11)
        for i in range(10):
            cx = float(rng.uniform(-6.0, 6.0))
            cy = float(rng.uniform(-3.0, 3.1))
            center = np.array([cx, cy, 0.0])
            color = colors[i % len(colors)]
            rays = VGroup(
                *[
                    Line(center, center + 0.8 * rotate_vector(RIGHT, a), color=color, stroke_width=2.5)
                    for a in np.linspace(0, TAU, 14, endpoint=False)
                ]
            )
            sparks = VGroup(*[Dot(ray.get_end(), color=color, radius=0.035) for ray in rays])
            burst = VGroup(rays, sparks)
            self.play(
                LaggedStart(*[Create(ray) for ray in rays], lag_ratio=0.03),
                LaggedStart(*[FadeIn(dot, scale=0.4) for dot in sparks], lag_ratio=0.03),
                run_time=0.48,
            )
            self.play(FadeOut(burst, scale=1.18), run_time=0.28)

        fade_layer = Rectangle(
            width=config.frame_width * 2.0,
            height=config.frame_height * 2.0,
            fill_color=BLACK,
            fill_opacity=0.0,
            stroke_opacity=0.0,
        ).move_to(ORIGIN)
        visible = Group(*self.mobjects)
        self.add(fade_layer)
        self.play(
            FadeOut(visible, run_time=3.2),
            fade_layer.animate.set_fill(opacity=1.0),
            run_time=3.2,
        )
        self.wait(1.0)
