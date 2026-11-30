from manim import *
import itertools
from pathlib import Path
import numpy as np


class RoundRobinIdentity(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_W = "#4CC9F0"
    COLOR_L = "#FF6B6B"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.3)
        self.wait(0.35)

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
        glow_left = Circle(radius=3.3, fill_opacity=0.12, stroke_opacity=0, fill_color="#1D3557")
        glow_left.shift(4.3 * LEFT + 1.2 * UP)
        glow_right = Circle(radius=2.7, fill_opacity=0.10, stroke_opacity=0, fill_color="#2A9D8F")
        glow_right.shift(4.0 * RIGHT + 1.8 * DOWN)
        self.add(glow_left, glow_right)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        step_cards = []
        self.intro_visual_tournament(step_cards)
        self.proof_with_clean_boards(step_cards)
        self.celebration_fadeout()

    def intro_visual_tournament(self, step_cards):
        title = Tex("Round-Robin Tournament", color=BLUE_B).scale(1.05).to_edge(UP)
        statement = VGroup(
            Tex(
                r"In a round-robin tournament with $n$ players $P_1,P_2,\ldots,P_n$,",
                color=self.COLOR_NOTE,
            ).scale(0.5),
            Tex(
                r"each player plays exactly one match against every other player.",
                color=self.COLOR_NOTE,
            ).scale(0.5),
            Tex(
                r"There are no ties, so every match gives one win and one loss.",
                color=self.COLOR_NOTE,
            ).scale(0.5),
            Tex(
                r"Let $W_k$ be the wins of $P_k$, and $L_k$ be the losses of $P_k$.",
                color=self.COLOR_NOTE,
            ).scale(0.5),
            MathTex(r"\text{Show that } \sum_{k=1}^{n} W_k^2 = \sum_{k=1}^{n} L_k^2.").scale(0.70),
        ).arrange(DOWN, buff=0.10)
        statement.next_to(title, DOWN, buff=0.28)
        statement.set_x(0)
        subtitle = Tex("Each arrow goes from winner to loser", color=self.COLOR_NOTE).scale(0.58)
        subtitle.next_to(statement, DOWN, buff=0.16)
        self.play(FadeIn(title, shift=0.2 * DOWN), run_time=1.1)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in statement], lag_ratio=0.16), run_time=5.2)
        self.wait(1.3)
        self.play(FadeOut(statement, shift=0.1 * UP), run_time=0.9)
        self.play(FadeIn(subtitle, shift=0.15 * DOWN), run_time=0.7)
        subtitle.shift(0.25 * UP)
        self.wait(0.9)

        n_players = 6
        radius = 2.25
        center = 0.25 * DOWN
        angles = np.linspace(0, TAU, n_players, endpoint=False)
        positions = [center + radius * np.array([np.cos(a), np.sin(a), 0]) for a in angles]

        nodes = VGroup()
        labels = VGroup()
        for i, pos in enumerate(positions):
            node_color = interpolate_color(BLUE_D, TEAL_C, i / (n_players - 1))
            dot = Circle(radius=0.18, color=WHITE, fill_color=node_color, fill_opacity=1.0, stroke_width=2)
            dot.move_to(pos)
            label = MathTex(f"P_{{{i+1}}}").scale(0.54).move_to(dot.get_center())
            nodes.add(dot)
            labels.add(label)

        ring = Circle(radius=radius, color=GRAY_B, stroke_opacity=0.28).move_to(center)
        self.play(Create(ring), run_time=1.0)
        self.play(
            LaggedStart(*[GrowFromCenter(node) for node in nodes], lag_ratio=0.12),
            LaggedStart(*[FadeIn(label, shift=0.1 * UP) for label in labels], lag_ratio=0.07),
            run_time=2.0,
        )

        table_title = Tex("Counters", color=self.COLOR_NOTE).scale(0.58)
        score_lines = VGroup()
        wins = [0 for _ in range(n_players)]
        losses = [0 for _ in range(n_players)]
        for i in range(n_players):
            line = MathTex(rf"P_{{{i+1}}}:~W={wins[i]},~L={losses[i]}").scale(0.45)
            line.set_color_by_tex("W", self.COLOR_W)
            line.set_color_by_tex("L", self.COLOR_L)
            score_lines.add(line)
        score_lines.arrange(DOWN, aligned_edge=LEFT, buff=0.11)

        counter_group = VGroup(table_title, score_lines).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        panel = RoundedRectangle(corner_radius=0.14, width=3.2, height=2.55, stroke_color=GRAY_C, stroke_opacity=0.45)
        panel.set_fill("#111827", opacity=0.76)
        panel.move_to(counter_group.get_center())
        counter_group.move_to(panel.get_center())
        counter_panel = VGroup(panel, counter_group).to_corner(UR).shift(0.55 * DOWN + 0.25 * LEFT)

        self.play(FadeIn(counter_panel), run_time=0.9)

        matchups = list(itertools.combinations(range(n_players), 2))
        edge_store = VGroup()
        for a, b in matchups:
            winner, loser = (a, b) if ((a + 2 * b) % 3) else (b, a)
            edge = CurvedArrow(
                positions[winner],
                positions[loser],
                angle=0.25,
                tip_length=0.16,
                stroke_width=2.8,
                color=self.COLOR_ACCENT,
            )
            edge_store.add(edge)
            self.play(Create(edge), run_time=0.4)

            wins[winner] += 1
            losses[loser] += 1

            new_winner = MathTex(rf"P_{{{winner+1}}}:~W={wins[winner]},~L={losses[winner]}").scale(0.45)
            new_winner.set_color_by_tex("W", self.COLOR_W)
            new_winner.set_color_by_tex("L", self.COLOR_L)
            new_winner.move_to(score_lines[winner], aligned_edge=LEFT)

            new_loser = MathTex(rf"P_{{{loser+1}}}:~W={wins[loser]},~L={losses[loser]}").scale(0.45)
            new_loser.set_color_by_tex("W", self.COLOR_W)
            new_loser.set_color_by_tex("L", self.COLOR_L)
            new_loser.move_to(score_lines[loser], aligned_edge=LEFT)

            self.play(
                Transform(score_lines[winner], new_winner),
                Transform(score_lines[loser], new_loser),
                Indicate(nodes[winner], color=GREEN_B, scale_factor=1.1),
                Indicate(nodes[loser], color=RED_B, scale_factor=1.1),
                run_time=0.34,
            )

        self.play(edge_store.animate.set_stroke(opacity=0.32), run_time=0.6)
        self.play(FadeOut(subtitle, shift=0.1 * UP), run_time=0.5)
        self.play(self.camera.frame.animate.scale(1.16).move_to(0.25 * DOWN), run_time=1.4)

        equal_totals = MathTex(r"\sum_{k=1}^{n} W_k = \sum_{k=1}^{n} L_k").scale(0.92)
        equal_totals.next_to(ring, DOWN, buff=0.42)
        equal_totals.set_color_by_tex("W", self.COLOR_W)
        equal_totals.set_color_by_tex("L", self.COLOR_L)
        self.slow_write(equal_totals, run_time=3.0)
        self.pulse_tex(equal_totals, "W", self.COLOR_W, run_time=0.7)
        self.pulse_tex(equal_totals, "L", self.COLOR_L, run_time=0.7)
        self.wait(1.1)

        card0 = VGroup(
            Tex("Visual fact").scale(0.42),
            MathTex(r"\sum W_k = \sum L_k").scale(0.55),
        ).arrange(DOWN, buff=0.08)
        step_cards.append(card0)
        self.clear_board()

    def proof_with_clean_boards(self, step_cards):
        board1_title = Tex("Solution", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex("The identity to be shown can be written as").scale(0.66)
        eq1 = MathTex(r"\sum_{k=1}^{n}(W_k-L_k)(W_k+L_k)=0").scale(1.02)
        eq1.set_color_by_tex("W_k-L_k", "#F4A261")
        eq1.set_color_by_tex("W_k+L_k", "#90BE6D")
        t2 = Tex(
            r"For each player $P_k$, the quantity $W_k+L_k$ represents the total number of matches played by that player.",
        ).scale(0.62)
        t3 = Tex(
            r"Since each player faces all other $n-1$ opponents, we have",
        ).scale(0.62)
        eq2 = MathTex(r"W_k+L_k=n-1").scale(1.02)
        eq2.set_color_by_tex("W", self.COLOR_W)
        eq2.set_color_by_tex("L", self.COLOR_L)
        group1 = VGroup(board1_title, t1, eq1, t2, t3, eq2).arrange(DOWN, buff=0.34).move_to(ORIGIN)

        self.slow_write(group1[0], run_time=1.8)
        self.slow_write(group1[1], run_time=2.3)
        self.slow_write(group1[2], run_time=3.8)
        self.pulse_tex(eq1, "W_k-L_k", "#F4A261", run_time=0.8)
        self.pulse_tex(eq1, "W_k+L_k", "#90BE6D", run_time=0.8)
        self.slow_write(group1[3], run_time=3.2)
        self.slow_write(group1[4], run_time=2.6)
        self.slow_write(group1[5], run_time=2.8)
        self.wait(1.2)
        self.clear_board()

        t4 = Tex(r"Factoring out $n-1$, the identity becomes").scale(0.66)
        eq3 = MathTex(r"(n-1)\sum_{k=1}^{n}(W_k-L_k)=0").scale(1.02)
        eq3.set_color_by_tex("W_k-L_k", "#F4A261")
        t5 = Tex(r"Since $n-1\neq 0$, this reduces to").scale(0.66)
        eq4 = MathTex(r"\sum_{k=1}^{n}(W_k-L_k)=0").scale(1.02)
        eq4.set_color_by_tex("W_k-L_k", "#F4A261")
        t6 = Tex("Equivalently,").scale(0.66)
        eq5 = MathTex(r"\sum_{k=1}^{n}W_k=\sum_{k=1}^{n}L_k").scale(1.02)
        eq5.set_color_by_tex("W", self.COLOR_W)
        eq5.set_color_by_tex("L", self.COLOR_L)
        group2 = VGroup(t4, eq3, t5, eq4, t6, eq5).arrange(DOWN, buff=0.38).move_to(ORIGIN)

        self.slow_write(group2[0], run_time=2.6)
        self.wait(0.6)
        self.slow_write(group2[1], run_time=4.2)
        self.wait(0.6)
        self.slow_write(group2[2], run_time=2.8)
        self.wait(0.6)
        self.slow_write(group2[3], run_time=3.6)
        self.wait(0.6)
        self.slow_write(group2[4], run_time=2.2)
        self.wait(0.5)
        self.slow_write(group2[5], run_time=3.6)
        self.wait(1.2)
        self.clear_board()

        t7 = Tex(
            r"This equality is immediate: in every match exactly one player wins and one player loses,",
        ).scale(0.62)
        t8 = Tex(r"so each victory corresponds to exactly one loss.").scale(0.62)
        t9 = Tex("Hence,").scale(0.66)
        eq6 = MathTex(r"\boxed{\sum_{k=1}^{n}W_k^2=\sum_{k=1}^{n}L_k^2}").scale(1.15)
        eq6.set_color(self.COLOR_ACCENT)
        qed = MathTex(r"\mathrm{QED}", color=GREEN_B).next_to(eq6, RIGHT, buff=0.28)
        group3 = VGroup(t7, t8, t9, eq6, qed).arrange(DOWN, buff=0.40).move_to(ORIGIN)

        self.slow_write(group3[0], run_time=3.4)
        self.slow_write(group3[1], run_time=2.7)
        self.slow_write(group3[2], run_time=1.9)
        self.play(Write(group3[3]), FadeIn(group3[4], shift=0.1 * RIGHT), run_time=3.2)
        self.wait(1.2)

    def celebration_fadeout(self):
        colors = [YELLOW, BLUE_B, GREEN_B, RED_B, PURPLE_B]
        rng = np.random.default_rng(7)
        for i in range(10):
            cx = float(rng.uniform(-6.2, 6.2))
            cy = float(rng.uniform(-2.9, 3.3))
            center = np.array([cx, cy, 0.0])
            color = colors[i % len(colors)]
            rays = VGroup(
                *[
                    Line(center, center + 0.85 * rotate_vector(RIGHT, a), color=color, stroke_width=2.6)
                    for a in np.linspace(0, TAU, 14, endpoint=False)
                ]
            )
            sparks = VGroup(*[Dot(ray.get_end(), color=color, radius=0.035) for ray in rays])
            burst = VGroup(rays, sparks)
            self.play(
                LaggedStart(*[Create(ray) for ray in rays], lag_ratio=0.03),
                LaggedStart(*[FadeIn(dot, scale=0.4) for dot in sparks], lag_ratio=0.03),
                run_time=0.35,
            )
            self.play(FadeOut(burst, scale=1.2), run_time=0.15)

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
            FadeOut(visible, run_time=3.6),
            fade_layer.animate.set_fill(opacity=1.0),
            run_time=3.6,
        )
        self.wait(0.8)
