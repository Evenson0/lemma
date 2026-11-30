from manim import *
from pathlib import Path
import numpy as np


class CircularAdjacentProductMaximum(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_GOOD = "#90BE6D"
    COLOR_WARN = "#F4A261"
    COLOR_BAD = "#FF6B6B"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.45)
        self.wait(0.45)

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

    def build_circle_arrangement(self, values, radius=2.2, center=ORIGIN):
        n = len(values)
        ring = Circle(radius=radius, color=GRAY_B, stroke_opacity=0.30).move_to(center)
        angles = np.linspace(PI / 2, PI / 2 - TAU, n, endpoint=False)

        nodes = VGroup()
        labels = VGroup()
        edges = VGroup()
        product_labels = VGroup()

        positions = []
        for value, angle in zip(values, angles):
            pos = center + radius * np.array([np.cos(angle), np.sin(angle), 0.0])
            positions.append(pos)

            fill = interpolate_color(BLUE_D, TEAL_C, (value - 1) / max(1, n - 1))
            node = Circle(
                radius=0.28,
                stroke_color=WHITE,
                stroke_width=2.0,
                fill_color=fill,
                fill_opacity=1.0,
            ).move_to(pos)
            label = MathTex(str(value)).scale(0.72).move_to(pos)
            nodes.add(node)
            labels.add(label)

        for i in range(n):
            start = positions[i]
            end = positions[(i + 1) % n]
            edge = Line(start, end, color=GRAY_C, stroke_width=2.2, stroke_opacity=0.65)
            midpoint = 0.5 * (start + end)
            direction = midpoint - center
            norm = np.linalg.norm(direction)
            if norm > 1e-8:
                midpoint = midpoint + 0.22 * direction / norm
            prod = values[i] * values[(i + 1) % n]
            prod_label = MathTex(str(prod)).scale(0.48).set_color(self.COLOR_NOTE).move_to(midpoint)
            edges.add(edge)
            product_labels.add(prod_label)

        return VGroup(ring, edges, nodes, labels, product_labels)

    def circle_positions(self, n, radius=2.2, center=ORIGIN):
        angles = np.linspace(PI / 2, PI / 2 - TAU, n, endpoint=False)
        return [
            center + radius * np.array([np.cos(angle), np.sin(angle), 0.0])
            for angle in angles
        ]

    def highlight_path(self, values, indices, radius=1.8, center=ORIGIN, color=None):
        n = len(values)
        if color is None:
            color = self.COLOR_ACCENT
        positions = self.circle_positions(n, radius=radius, center=center)
        segments = VGroup()
        for i in range(len(indices) - 1):
            start = positions[indices[i]]
            end = positions[indices[i + 1]]
            seg = Line(start, end, color=color, stroke_width=8.0, stroke_opacity=0.75)
            segments.add(seg)
        return segments

    def make_circle_state(self, values, radius=1.45, center=ORIGIN, scale=1.0):
        layout = self.build_circle_arrangement(values, radius=radius, center=center)
        layout.scale(scale)
        state = {
            "group": layout,
            "ring": layout[0],
            "edges": layout[1],
            "nodes": layout[2],
            "labels": layout[3],
            "products": layout[4],
        }
        return state

    def orbit_point(self, n, index, radius=1.45, center=ORIGIN, scale=1.0):
        pos = self.circle_positions(n, radius=radius, center=center)[index]
        return center + scale * (pos - center)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.swap_argument()
        self.forced_pattern()
        self.compute_maximum()
        self.final_answer()
        self.celebration_finish()

    def intro_problem(self):
        title = Tex("Maximum Circular Sum", color=BLUE_B).scale(1.00).to_edge(UP)
        lines = VGroup(
            Tex(r"Let $\{x_1,\dots,x_n\}=\{1,2,\dots,n\}$.", color=self.COLOR_NOTE).scale(0.62),
            Tex(r"Arrange the numbers on a circle and maximize", color=self.COLOR_NOTE).scale(0.60),
            MathTex(r"x_1x_2+x_2x_3+\cdots+x_nx_1").scale(0.96),
            Tex(r"So every edge contributes the product of two neighbors.", color=self.COLOR_NOTE).scale(0.58),
        ).arrange(DOWN, buff=0.18)
        lines.next_to(title, DOWN, buff=0.32)
        lines[2].set_color_by_tex(r"x_1x_2", self.COLOR_MAIN)
        lines[2].set_color_by_tex(r"x_nx_1", self.COLOR_ACCENT)

        sample = self.build_circle_arrangement([1, 3, 5, 6, 4, 2], radius=1.75)
        sample.next_to(lines, DOWN, buff=0.34)
        sample.shift(0.10 * DOWN)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=0.95)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.15), run_time=3.0)
        self.play(FadeIn(sample[0], scale=0.96), run_time=0.7)
        self.play(
            LaggedStart(*[GrowFromCenter(node) for node in sample[2]], lag_ratio=0.08),
            LaggedStart(*[FadeIn(label, shift=0.05 * UP) for label in sample[3]], lag_ratio=0.06),
            LaggedStart(*[Create(edge) for edge in sample[1]], lag_ratio=0.04),
            LaggedStart(*[FadeIn(prod, scale=0.7) for prod in sample[4]], lag_ratio=0.03),
            run_time=2.8,
        )
        self.wait(1.1)
        self.clear_board()

    def swap_argument(self):
        title = Tex("The Key Local Move", color=self.COLOR_NOTE).to_edge(UP)

        t1 = Tex(
            r"View the numbers on a circle.",
            color=self.COLOR_NOTE,
        ).scale(0.62)
        t2 = Tex(
            r"Suppose four consecutive entries are $a,b,c,d$, with",
            color=self.COLOR_NOTE,
        ).scale(0.56)
        cond = MathTex(r"a<d \qquad \text{and} \qquad b>c").scale(1.00)
        cond.set_color_by_tex("a<d", self.COLOR_GOOD)
        cond.set_color_by_tex("b>c", self.COLOR_WARN)

        board1 = VGroup(title, t1, t2, cond).arrange(DOWN, buff=0.24).move_to(ORIGIN)
        board1.shift(0.12 * DOWN)

        self.slow_write(title, run_time=1.2)
        self.slow_write(t1, run_time=1.6)
        self.slow_write(t2, run_time=1.7)
        self.slow_write(cond, run_time=1.9)
        self.wait(1.0)
        self.clear_board()

        title2 = Tex("A Concrete Example", color=self.COLOR_NOTE).to_edge(UP)
        ex1 = Tex(r"Take $n=8$ and look at the circle", color=self.COLOR_NOTE).scale(0.58)
        before = self.build_circle_arrangement([1, 8, 3, 6, 7, 5, 4, 2], radius=1.70)
        before.scale(0.92)
        ex2 = MathTex(r"(1,\;8,\;3,\;6,\;7,\;5,\;4,\;2)").scale(0.92)
        ex2.set_color(self.COLOR_MAIN)
        ex3 = Tex(
            r"Here the four consecutive entries $a,b,c,d=(1,8,3,6)$ satisfy $a<d$ and $b>c$.",
            color=self.COLOR_NOTE,
        ).scale(0.52)
        ex4 = Tex(
            r"We focus only on the two boundary products $ab$ and $cd$.",
            color=self.COLOR_NOTE,
        ).scale(0.53)
        board2 = VGroup(title2, ex1, before, ex2, ex3, ex4).arrange(DOWN, buff=0.18).move_to(ORIGIN)
        board2.shift(0.06 * DOWN)

        self.slow_write(title2, run_time=1.2)
        self.slow_write(ex1, run_time=1.5)
        self.play(FadeIn(before[0], scale=0.96), run_time=0.8)
        self.play(
            LaggedStart(*[GrowFromCenter(node) for node in before[2]], lag_ratio=0.07),
            LaggedStart(*[FadeIn(label, shift=0.04 * UP) for label in before[3]], lag_ratio=0.05),
            LaggedStart(*[Create(edge) for edge in before[1]], lag_ratio=0.04),
            LaggedStart(*[FadeIn(prod, scale=0.7) for prod in before[4]], lag_ratio=0.03),
            run_time=2.4,
        )
        self.slow_write(ex2, run_time=1.5)
        self.slow_write(ex3, run_time=1.7)
        self.slow_write(ex4, run_time=1.6)
        self.wait(1.0)
        self.clear_board()

        title3 = Tex("Reverse the Middle Segment", color=self.COLOR_NOTE).to_edge(UP)
        subtitle3 = Tex(
            r"We reverse the block from $b$ to $c$, so the boundary products $ab$ and $cd$ become $ac$ and $bd$.",
            color=self.COLOR_NOTE,
        ).scale(0.53)
        subtitle3.next_to(title3, DOWN, buff=0.18)

        values_before = [1, 8, 3, 6, 7, 5, 4, 2]
        values_after = [1, 3, 8, 6, 7, 5, 4, 2]
        center_left = 3.0 * LEFT + 0.55 * UP
        center_right = 3.0 * RIGHT + 0.55 * UP
        radius_small = 1.45
        scale_small = 0.84

        before_state = self.make_circle_state(values_before, radius=radius_small, center=center_left, scale=scale_small)
        before_highlight = self.highlight_path(values_before, [0, 1, 2, 3], radius=radius_small, center=center_left).scale(scale_small)
        before_highlight.move_to(before_state["group"])

        before_label = Tex("Before", color=self.COLOR_BAD).scale(0.54).next_to(before_state["group"], UP, buff=0.18)
        after_label = Tex("After", color=self.COLOR_GOOD).scale(0.54)
        after_label.move_to(before_label)
        arrow = Arrow(LEFT, RIGHT, color=self.COLOR_ACCENT, buff=0.08).move_to(0.25 * DOWN)

        local_before = MathTex(r"ab+cd").scale(0.96)
        local_before.set_color(self.COLOR_BAD)
        local_before.next_to(before_state["group"], DOWN, buff=0.22)
        local_after = MathTex(r"ac+bd").scale(0.96)
        local_after.set_color(self.COLOR_GOOD)
        local_after.move_to(center_right + 1.55 * DOWN)

        eq1 = MathTex(r"ac+bd-ab-cd=(d-a)(b-c)>0").scale(1.00)
        eq1.set_color_by_tex("ac+bd", self.COLOR_GOOD)
        eq1.set_color_by_tex("ab-cd", self.COLOR_BAD)
        eq1.set_color_by_tex("ab", self.COLOR_BAD)
        eq1.set_color_by_tex("cd", self.COLOR_BAD)
        eq1.set_color_by_tex(r"(d-a)(b-c)", self.COLOR_ACCENT)
        eq1b = MathTex(r"1\cdot3+8\cdot6-1\cdot8-3\cdot6=25>0").scale(0.90)
        eq1b.set_color_by_tex(r"1\cdot3+8\cdot6", self.COLOR_GOOD)
        eq1b.set_color_by_tex(r"1\cdot8", self.COLOR_BAD)
        eq1b.set_color_by_tex(r"3\cdot6", self.COLOR_BAD)

        t3 = Tex(
            r"So reversing the segment between $b$ and $c$ strictly increases the sum.",
            color=self.COLOR_NOTE,
        ).scale(0.55)
        t4 = Tex(
            r"Therefore such a configuration cannot occur in an optimal arrangement.",
            color=self.COLOR_NOTE,
        ).scale(0.55)
        equations = VGroup(eq1, eq1b, t3, t4).arrange(DOWN, buff=0.20)
        equations.to_edge(DOWN, buff=0.28)

        self.slow_write(title3, run_time=1.2)
        self.slow_write(subtitle3, run_time=1.5)
        self.play(FadeIn(before_label, shift=0.08 * DOWN), FadeIn(before_state["ring"]), run_time=0.8)
        self.play(
            LaggedStart(*[Create(edge) for edge in before_state["edges"]], lag_ratio=0.04),
            LaggedStart(*[GrowFromCenter(node) for node in before_state["nodes"]], lag_ratio=0.05),
            LaggedStart(*[FadeIn(label, shift=0.04 * UP) for label in before_state["labels"]], lag_ratio=0.04),
            run_time=2.2,
        )
        self.play(FadeIn(local_before, shift=0.08 * UP), run_time=0.7)
        self.play(Create(before_highlight), run_time=0.8)
        self.play(GrowArrow(arrow), run_time=0.8)

        ring_target = Circle(radius=radius_small * scale_small, color=GRAY_B, stroke_opacity=0.30).move_to(center_right)
        target_positions = [
            self.orbit_point(len(values_after), i, radius=radius_small, center=center_right, scale=scale_small)
            for i in range(len(values_after))
        ]

        moving_nodes = before_state["nodes"].copy()
        moving_labels = before_state["labels"].copy()
        self.add(moving_nodes, moving_labels)

        movers = [1, 2]
        self.play(
            FadeIn(ring_target),
            FadeIn(after_label, shift=0.08 * DOWN),
            FadeOut(before_label, shift=0.08 * UP),
            FadeOut(local_before, shift=0.08 * DOWN),
            before_state["ring"].animate.set_stroke(opacity=0.12),
            before_state["edges"].animate.set_stroke(opacity=0.10),
            MoveAlongPath(
                moving_nodes[movers[0]],
                ArcBetweenPoints(
                    moving_nodes[movers[0]].get_center(),
                    target_positions[2],
                    angle=-PI / 2,
                ),
            ),
            MoveAlongPath(
                moving_labels[movers[0]],
                ArcBetweenPoints(
                    moving_labels[movers[0]].get_center(),
                    target_positions[2],
                    angle=-PI / 2,
                ),
            ),
            MoveAlongPath(
                moving_nodes[movers[1]],
                ArcBetweenPoints(
                    moving_nodes[movers[1]].get_center(),
                    target_positions[1],
                    angle=PI / 2,
                ),
            ),
            MoveAlongPath(
                moving_labels[movers[1]],
                ArcBetweenPoints(
                    moving_labels[movers[1]].get_center(),
                    target_positions[1],
                    angle=PI / 2,
                ),
            ),
            run_time=2.0,
        )

        static_group = VGroup(
            *[moving_nodes[i] for i in range(len(values_before)) if i not in movers],
            *[moving_labels[i] for i in range(len(values_before)) if i not in movers],
        )
        self.play(static_group.animate.shift(6.0 * RIGHT), run_time=1.0)

        after_state = self.make_circle_state(values_after, radius=radius_small, center=center_right, scale=scale_small)
        after_highlight = self.highlight_path(values_after, [0, 1, 2], radius=radius_small, center=center_right, color=self.COLOR_GOOD).scale(scale_small)
        after_highlight.move_to(after_state["group"])
        self.play(
            FadeOut(VGroup(moving_nodes, moving_labels), run_time=0.3),
            FadeOut(before_highlight, run_time=0.3),
            FadeIn(after_state["nodes"]),
            FadeIn(after_state["labels"]),
            run_time=0.6,
        )
        self.play(
            LaggedStart(*[Create(edge) for edge in after_state["edges"]], lag_ratio=0.04),
            run_time=1.8,
        )
        self.play(FadeIn(local_after, shift=0.08 * UP), Create(after_highlight), run_time=0.8)
        self.slow_write(eq1, run_time=2.5)
        self.slow_write(eq1b, run_time=1.8)
        self.pulse_tex(eq1, "ac+bd", self.COLOR_GOOD, run_time=0.8)
        self.pulse_tex(eq1, r"(d-a)(b-c)", self.COLOR_ACCENT, run_time=0.8)
        self.slow_write(t3, run_time=1.6)
        self.slow_write(t4, run_time=1.6)
        self.wait(1.0)
        self.clear_board()

    def forced_pattern(self):
        title = Tex("What the Rule Forces", color=self.COLOR_NOTE).to_edge(UP)

        t1 = Tex(
            r"Now fix an optimal arrangement and rotate the circle so that $n$ is at the top.",
            color=self.COLOR_NOTE,
        ).scale(0.55)
        t2 = Tex(
            r"The local lemma can now be applied repeatedly near $n$.",
            color=self.COLOR_NOTE,
        ).scale(0.56)
        board1 = VGroup(title, t1, t2).arrange(DOWN, buff=0.24).move_to(ORIGIN)
        board1.shift(0.10 * DOWN)

        self.slow_write(title, run_time=1.2)
        self.slow_write(t1, run_time=1.7)
        self.slow_write(t2, run_time=1.6)
        self.wait(1.0)
        self.clear_board()

        title2 = Tex("Start from $n$", color=self.COLOR_NOTE).to_edge(UP)
        t3 = Tex(
            r"The two neighbors of $n$ must be $n-1$ and $n-2$.",
            color=self.COLOR_NOTE,
        ).scale(0.58)
        example_circle = self.build_circle_arrangement([1, 2, 4, 6, 8, 7, 5, 3], radius=1.85).scale(0.96)
        t4 = Tex(
            r"Otherwise, a larger entry farther away could be brought next to $n$ by the swap move.",
            color=self.COLOR_NOTE,
        ).scale(0.53)
        neigh_highlight = self.highlight_path([1, 2, 4, 6, 8, 7, 5, 3], [3, 4, 5], radius=1.85, color=self.COLOR_ACCENT).scale(0.96)
        neigh_highlight.move_to(example_circle)
        side_note = MathTex(r"\text{for } n=8:\quad 6,\;8,\;7").scale(0.82)
        side_note.set_color(self.COLOR_ACCENT)
        board2 = VGroup(title2, t3, example_circle, side_note, t4).arrange(DOWN, buff=0.20).move_to(ORIGIN)
        board2.shift(0.08 * DOWN)

        self.slow_write(title2, run_time=1.2)
        self.slow_write(t3, run_time=1.6)
        self.play(FadeIn(example_circle[0], scale=0.96), run_time=0.8)
        self.play(
            LaggedStart(*[GrowFromCenter(node) for node in example_circle[2]], lag_ratio=0.06),
            LaggedStart(*[FadeIn(label, shift=0.04 * UP) for label in example_circle[3]], lag_ratio=0.05),
            LaggedStart(*[Create(edge) for edge in example_circle[1]], lag_ratio=0.04),
            LaggedStart(*[FadeIn(prod, scale=0.7) for prod in example_circle[4]], lag_ratio=0.03),
            run_time=2.4,
        )
        self.play(Create(neigh_highlight), FadeIn(side_note, shift=0.08 * UP), run_time=1.2)
        self.slow_write(t4, run_time=1.6)
        self.wait(1.0)
        self.clear_board()

        title3 = Tex("Repeat Outward", color=self.COLOR_NOTE).to_edge(UP)
        s1 = Tex(
            r"Once $n-1$ and $n-2$ are fixed next to $n$, the same argument applies one step farther out.",
            color=self.COLOR_NOTE,
        ).scale(0.53)
        s2 = MathTex(r"\text{next to } n-1 \text{ must come } n-3,\qquad \text{next to } n-2 \text{ must come } n-4").scale(0.74)
        s2.set_color(self.COLOR_GOOD)
        s3 = Tex(
            r"Continuing inductively determines every entry of the circle.",
            color=self.COLOR_NOTE,
        ).scale(0.55)
        chain_left = MathTex(r"n,\;n-1,\;n-3,\;n-5,\dots,3,1").scale(0.88)
        chain_right = MathTex(r"1,\;2,\;4,\;6,\dots,n-2,\;n").scale(0.88)
        chain_left.set_color(self.COLOR_GOOD)
        chain_right.set_color(self.COLOR_MAIN)
        board3 = VGroup(title3, s1, s2, s3, chain_left, chain_right).arrange(DOWN, buff=0.22).move_to(ORIGIN)
        board3.shift(0.10 * DOWN)

        self.slow_write(title3, run_time=1.2)
        self.slow_write(s1, run_time=1.6)
        self.play(Write(s2), Circumscribe(s2, color=self.COLOR_GOOD, fade_out=True), run_time=2.0)
        self.slow_write(s3, run_time=1.5)
        self.slow_write(chain_left, run_time=1.8)
        self.slow_write(chain_right, run_time=1.8)
        self.wait(1.0)
        self.clear_board()

        title4 = Tex("The Forced Pattern", color=self.COLOR_NOTE).to_edge(UP)
        u1 = Tex(
            r"So, up to rotation and reversal, the optimal arrangement is uniquely forced:",
            color=self.COLOR_NOTE,
        ).scale(0.55)
        pattern = MathTex(r"(1,2,4,6,\dots,n,\;n-1,n-3,\dots,3)").scale(1.00)
        pattern.set_color(self.COLOR_ACCENT)
        u2 = Tex(
            r"Rotation changes only the starting point, and reversal changes only the orientation of the same circle.",
            color=self.COLOR_NOTE,
        ).scale(0.51)
        board4 = VGroup(title4, u1, pattern, u2).arrange(DOWN, buff=0.24).move_to(ORIGIN)
        board4.shift(0.10 * DOWN)

        self.slow_write(title4, run_time=1.2)
        self.slow_write(u1, run_time=1.6)
        self.play(Write(pattern), Circumscribe(pattern, color=self.COLOR_ACCENT, fade_out=True), run_time=2.2)
        self.slow_write(u2, run_time=1.5)
        self.wait(1.0)
        self.clear_board()

    def compute_maximum(self):
        title = Tex("Computing the Maximum", color=self.COLOR_NOTE).to_edge(UP)

        t1 = Tex(
            r"For the optimal arrangement, the maximum value is",
            color=self.COLOR_NOTE,
        ).scale(0.58)
        eq1 = MathTex(r"S_{\max}=\frac{2n^3+3n^2-11n+18}{6}").scale(1.08)
        eq1.set_color_by_tex(r"S_{\max}", self.COLOR_MAIN)
        eq1.set_color_by_tex(r"2n^3+3n^2-11n+18", self.COLOR_ACCENT)
        t2 = Tex(
            r"attained by the arrangement already found.",
            color=self.COLOR_NOTE,
        ).scale(0.54)
        board1 = VGroup(title, t1, eq1, t2).arrange(DOWN, buff=0.24).move_to(ORIGIN)
        board1.shift(0.12 * DOWN)

        self.slow_write(title, run_time=1.2)
        self.slow_write(t1, run_time=1.6)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_ACCENT, fade_out=True), run_time=2.4)
        self.slow_write(t2, run_time=1.5)
        self.wait(1.0)
        self.clear_board()

        title2 = Tex("A Numerical Check for $n=6$", color=self.COLOR_NOTE).to_edge(UP)
        t3 = Tex(
            r"Up to rotation and reversal, there are exactly $60$ circular arrangements.",
            color=self.COLOR_NOTE,
        ).scale(0.56)
        t4 = Tex(
            r"Checking all of them shows that $(1,2,4,6,5,3)$ is the unique maximizer up to symmetry.",
            color=self.COLOR_NOTE,
        ).scale(0.52)
        intro_block = VGroup(t3, t4).arrange(DOWN, buff=0.16)
        intro_block.next_to(title2, DOWN, buff=0.22)
        circle6 = self.build_circle_arrangement([1, 2, 4, 6, 5, 3], radius=1.40).scale(0.88)
        circle6.to_edge(LEFT, buff=0.90).shift(0.52 * DOWN)

        leaderboard_title = Tex("Best sums among the 60 cases", color=self.COLOR_NOTE).scale(0.48)
        leaderboard_rows = VGroup(
            MathTex(r"(1,2,4,6,5,3)\ \mapsto\ 82").scale(0.66),
            MathTex(r"(1,2,3,5,6,4)\ \mapsto\ 81").scale(0.66),
            MathTex(r"(1,2,4,5,6,3)\ \mapsto\ 81").scale(0.66),
            MathTex(r"(1,2,5,6,4,3)\ \mapsto\ 81").scale(0.66),
            MathTex(r"(1,2,3,4,5,6)\ \mapsto\ 76").scale(0.66),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        leaderboard_rows[0].set_color(self.COLOR_ACCENT)
        leaderboard_panel = VGroup(leaderboard_title, leaderboard_rows).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        frame = RoundedRectangle(
            corner_radius=0.16,
            width=4.6,
            height=3.0,
            stroke_color=GRAY_C,
            stroke_opacity=0.42,
        )
        frame.set_fill("#111827", opacity=0.76)
        frame.move_to(leaderboard_panel.get_center())
        leaderboard_panel.move_to(frame.get_center())
        leaderboard = VGroup(frame, leaderboard_panel)
        leaderboard.to_edge(RIGHT, buff=0.85).shift(0.12 * DOWN)

        eq2 = MathTex(r"S=1\cdot2+2\cdot4+4\cdot6+6\cdot5+5\cdot3+3\cdot1=82").scale(0.78)
        eq2.set_color_by_tex("82", self.COLOR_ACCENT)
        eq2.to_edge(DOWN, buff=0.42)

        self.slow_write(title2, run_time=1.2)
        self.slow_write(t3, run_time=1.9)
        self.slow_write(t4, run_time=2.0)
        self.wait(3.2)
        self.play(FadeIn(circle6[0], scale=0.96), run_time=0.8)
        self.play(
            LaggedStart(*[GrowFromCenter(node) for node in circle6[2]], lag_ratio=0.07),
            LaggedStart(*[FadeIn(label, shift=0.04 * UP) for label in circle6[3]], lag_ratio=0.05),
            LaggedStart(*[Create(edge) for edge in circle6[1]], lag_ratio=0.04),
            LaggedStart(*[FadeIn(prod, scale=0.7) for prod in circle6[4]], lag_ratio=0.03),
            run_time=2.6,
        )
        self.play(FadeIn(leaderboard, shift=0.12 * LEFT), run_time=1.3)
        self.slow_write(eq2, run_time=2.0)
        self.wait(1.0)
        self.clear_board()

    def final_answer(self):
        title = Tex("Conclusion", color=BLUE_B).scale(1.00).to_edge(UP)
        t1 = Tex(
            r"The maximum is reached by the circular arrangement",
            color=self.COLOR_NOTE,
        ).scale(0.60)
        eq1 = MathTex(r"(1,2,4,6,\dots,n,\; n-1,n-3,\dots,3)").scale(0.98)
        eq1.set_color(self.COLOR_GOOD)

        t2 = Tex(r"And the maximal value is", color=self.COLOR_NOTE).scale(0.60)
        final_box = MathTex(r"\boxed{\frac{2n^3+3n^2-11n+18}{6}}").scale(1.24)
        final_box.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, eq1, t2, final_box).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        group.shift(0.10 * DOWN)

        glow_box = SurroundingRectangle(
            final_box,
            color=YELLOW,
            buff=0.30,
            stroke_width=8.0,
            stroke_opacity=0.16,
            corner_radius=0.18,
        )
        frame = SurroundingRectangle(
            final_box,
            color=self.COLOR_ACCENT,
            buff=0.20,
            stroke_width=3.0,
            corner_radius=0.12,
        )

        self.slow_write(title, run_time=1.2)
        self.slow_write(t1, run_time=1.6)
        self.slow_write(eq1, run_time=2.0)
        self.slow_write(t2, run_time=1.5)
        self.slow_write(final_box, run_time=2.0)
        self.play(FadeIn(glow_box, scale=0.92), Create(frame), run_time=2.0)
        self.wait(2.2)

    def celebration_finish(self):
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
                run_time=0.42,
            )
            self.play(FadeOut(burst, scale=1.18), run_time=0.22)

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
            FadeOut(visible, run_time=3.0),
            fade_layer.animate.set_fill(opacity=1.0),
            run_time=3.0,
        )
        self.wait(0.8)
