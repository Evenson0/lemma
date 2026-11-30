from manim import *
from pathlib import Path
import numpy as np


class IntegerSolutionsA2B2Sum(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_ODD = "#F4A261"
    COLOR_EVEN = "#90BE6D"
    COLOR_ALERT = "#FF6B6B"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.45)
        self.wait(0.45)

    def clear_board(self):
        foreground = [m for m in self.mobjects if m not in getattr(self, "background_glows", VGroup())]
        if foreground:
            self.play(FadeOut(Group(*foreground)), run_time=1.00)
        self.play(self.camera.frame.animate.scale(1.0).move_to(ORIGIN), run_time=0.45)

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
        self.background_glows = VGroup(glow_left, glow_right)
        self.add(*self.background_glows)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.extract_power_of_two()
        self.mod_four_force_k_zero()
        self.final_parity_contradiction()
        self.final_conclusion()
        self.celebration_fadeout()

    def intro_problem(self):
        title = Tex("Integer Solutions", color=BLUE_B).scale(1.02).to_edge(UP)
        lines = VGroup(
            Tex(r"Find all integer triples $(a,b,c)$ such that", color=self.COLOR_NOTE).scale(0.62),
            MathTex(r"a^2+b^2+c^2=a^2b^2").scale(1.08),
            Tex(r"We will prove that the only solution is the trivial one.", color=self.COLOR_NOTE).scale(0.60),
        ).arrange(DOWN, buff=0.20)
        lines.next_to(title, DOWN, buff=0.34)
        lines[1].set_color_by_tex("a^2b^2", self.COLOR_MAIN)

        self.play(FadeIn(title, shift=0.2 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.16), run_time=3.0)
        self.wait(0.8)

        assumption = VGroup(
            Tex(r"Assume a nonzero solution exists.", color=self.COLOR_NOTE).scale(0.62),
            MathTex(r"(a,b,c)\neq (0,0,0)").scale(1.02),
        ).arrange(DOWN, buff=0.18)
        assumption.next_to(lines, DOWN, buff=0.36)
        assumption[1].set_color(self.COLOR_ALERT)

        self.play(FadeIn(assumption[0], shift=0.08 * DOWN), run_time=0.9)
        self.play(Write(assumption[1]), Circumscribe(assumption[1], color=self.COLOR_ALERT, fade_out=True), run_time=1.8)
        self.wait(0.8)
        self.clear_board()

    def extract_power_of_two(self):
        title = Tex("Factor out the greatest power of $2$", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(
            r"Let $2^k$ be the greatest power of $2$ dividing all three integers.",
            color=self.COLOR_NOTE,
        ).scale(0.58)
        eq1 = MathTex(
            r"a=2^k a_1,\qquad b=2^k b_1,\qquad c=2^k c_1"
        ).scale(1.00)
        eq1.set_color_by_tex("2^k", self.COLOR_ACCENT)

        t2 = Tex(
            r"Then $a_1,b_1,c_1$ are integers, and they are not all even.",
            color=self.COLOR_NOTE,
        ).scale(0.58)
        remark = VGroup(
            Tex(r"Remark.", color=self.COLOR_ACCENT).scale(0.54),
            Tex(
                r"If $a_1,b_1,c_1$ were all even, then $a,b,c$ would all be divisible by $2^{k+1}$.",
                color=self.COLOR_NOTE,
            ).scale(0.48),
            Tex(
                r"That contradicts the maximality of $k$.",
                color=self.COLOR_NOTE,
            ).scale(0.48),
        ).arrange(DOWN, buff=0.10, aligned_edge=LEFT)

        eq2 = MathTex(
            r"(2^k a_1)^2+(2^k b_1)^2+(2^k c_1)^2=(2^k a_1)^2(2^k b_1)^2"
        ).scale(0.90)
        eq2.set_color_by_tex("2^k", self.COLOR_ACCENT)

        eq3 = MathTex(
            r"2^{2k}(a_1^2+b_1^2+c_1^2)=2^{4k}a_1^2b_1^2"
        ).scale(0.98)
        eq3.set_color_by_tex("2^{2k}", self.COLOR_ACCENT)
        eq3.set_color_by_tex("2^{4k}", self.COLOR_MAIN)

        eq4 = MathTex(
            r"a_1^2+b_1^2+c_1^2=2^{2k}a_1^2b_1^2"
        ).scale(1.06)
        eq4.set_color_by_tex("2^{2k}", self.COLOR_MAIN)

        board1 = VGroup(title, t1, eq1, t2, remark).arrange(DOWN, buff=0.22).move_to(ORIGIN)
        board1.shift(0.08 * DOWN)

        self.slow_write(board1[0], run_time=1.3)
        self.slow_write(board1[1], run_time=1.8)
        self.slow_write(board1[2], run_time=2.2)
        self.pulse_tex(eq1, "2^k", self.COLOR_ACCENT, run_time=0.7)
        self.slow_write(board1[3], run_time=1.9)
        self.play(FadeIn(remark, shift=0.12 * DOWN), run_time=1.2)
        self.wait(1.0)
        self.clear_board()

        title2 = Tex("Substitute into the equation", color=self.COLOR_NOTE).to_edge(UP)
        board2 = VGroup(title2, eq2, eq3, eq4).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        board2.shift(0.12 * DOWN)

        self.slow_write(board2[0], run_time=1.3)
        self.slow_write(board2[1], run_time=2.6)
        self.slow_write(board2[2], run_time=2.3)
        self.play(Write(eq4), Circumscribe(eq4, color=self.COLOR_MAIN, fade_out=True), run_time=2.0)
        self.wait(1.0)
        self.clear_board()

    def mod_four_force_k_zero(self):
        title = Tex("First contradiction modulo $4$", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Every square is congruent to $0$ or $1$ modulo $4$.", color=self.COLOR_NOTE).scale(0.60)
        eq1 = MathTex(r"x^2\equiv 0 \text{ or } 1 \pmod{4}").scale(1.00)
        eq1.set_color_by_tex("0", self.COLOR_EVEN)
        eq1.set_color_by_tex("1", self.COLOR_ODD)

        t2 = Tex(
            r"Since $a_1,b_1,c_1$ are not all even, at least one of them is odd.",
            color=self.COLOR_NOTE,
        ).scale(0.56)
        eq2 = MathTex(
            r"a_1^2+b_1^2+c_1^2\equiv 1,2,\text{ or }3 \pmod{4}"
        ).scale(0.98)
        eq2.set_color_by_tex("1", self.COLOR_ODD)
        eq2.set_color_by_tex("2", self.COLOR_ACCENT)
        eq2.set_color_by_tex("3", self.COLOR_ALERT)

        t3 = Tex(r"If $k\ge 1$, then $2^{2k}$ is divisible by $4$.", color=self.COLOR_NOTE).scale(0.60)
        eq3 = MathTex(r"2^{2k}a_1^2b_1^2\equiv 0 \pmod{4}").scale(1.02)
        eq3.set_color_by_tex("0", self.COLOR_EVEN)

        contradiction = MathTex(
            r"1,2,\text{ or }3 \not\equiv 0 \pmod{4}"
        ).scale(1.06)
        contradiction.set_color(self.COLOR_ALERT)

        eq4 = MathTex(r"\therefore k=0").scale(1.18)
        eq4.set_color(self.COLOR_ACCENT)

        board1 = VGroup(title, t1, eq1, t2, eq2).arrange(DOWN, buff=0.22).move_to(ORIGIN)
        board1.shift(0.08 * DOWN)

        self.slow_write(board1[0], run_time=1.3)
        self.slow_write(board1[1], run_time=1.6)
        self.slow_write(board1[2], run_time=1.8)
        self.pulse_tex(eq1, "1", self.COLOR_ODD, run_time=0.6)
        self.pulse_tex(eq1, "0", self.COLOR_EVEN, run_time=0.6)
        self.slow_write(board1[3], run_time=1.9)
        self.slow_write(board1[4], run_time=2.2)
        self.wait(1.0)
        self.clear_board()

        title2 = Tex("Assume now that $k\\geq 1$", color=self.COLOR_NOTE).to_edge(UP)
        board2 = VGroup(title2, t3, eq3, contradiction, eq4).arrange(DOWN, buff=0.26).move_to(ORIGIN)
        board2.shift(0.10 * DOWN)

        self.slow_write(board2[0], run_time=1.3)
        self.slow_write(board2[1], run_time=1.7)
        self.slow_write(board2[2], run_time=1.8)
        self.play(Write(contradiction), Circumscribe(contradiction, color=self.COLOR_ALERT, fade_out=True), run_time=1.9)
        self.play(Write(eq4), Circumscribe(eq4, color=self.COLOR_ACCENT, fade_out=True), run_time=1.6)
        self.wait(1.0)
        self.clear_board()

    def final_parity_contradiction(self):
        title = Tex("Now use the case $k=0$", color=self.COLOR_NOTE).to_edge(UP)
        eq1 = MathTex(r"a_1^2+b_1^2+c_1^2=a_1^2b_1^2").scale(1.08)
        eq1.set_color_by_tex("a_1^2b_1^2", self.COLOR_MAIN)

        t1 = Tex(
            r"If $a_1$ or $b_1$ were even, then the right-hand side would be divisible by $4$.",
            color=self.COLOR_NOTE,
        ).scale(0.54)
        t2 = Tex(
            r"But the left-hand side contains at least one odd square, so it is $1,2,$ or $3 \pmod{4}$.",
            color=self.COLOR_NOTE,
        ).scale(0.52)
        eq2 = MathTex(r"\therefore a_1 \text{ and } b_1 \text{ are both odd}").scale(1.00)
        eq2.set_color(self.COLOR_ODD)

        eq3 = MathTex(r"a_1^2\equiv b_1^2\equiv 1 \pmod{4}").scale(1.00)
        eq3.set_color_by_tex("1", self.COLOR_ODD)

        eq4 = MathTex(r"a_1^2+b_1^2+c_1^2\equiv 2+c_1^2 \pmod{4}").scale(1.00)
        eq4.set_color_by_tex("2", self.COLOR_ACCENT)

        split = VGroup(
            Tex(r"If $c_1$ is even, then the left-hand side is $2 \pmod{4}$.", color=self.COLOR_NOTE).scale(0.52),
            Tex(r"If $c_1$ is odd, then the left-hand side is $3 \pmod{4}$.", color=self.COLOR_NOTE).scale(0.52),
        ).arrange(DOWN, buff=0.16)

        eq5 = MathTex(r"\text{LHS}\equiv 2 \text{ or }3 \pmod{4}").scale(1.00)
        eq5.set_color(self.COLOR_ALERT)
        eq6 = MathTex(r"\text{RHS}=a_1^2b_1^2\equiv 1 \pmod{4}").scale(1.00)
        eq6.set_color(self.COLOR_MAIN)

        contradiction = MathTex(r"2 \text{ or }3 \not\equiv 1 \pmod{4}").scale(1.08)
        contradiction.set_color(self.COLOR_ALERT)

        board1 = VGroup(title, eq1, t1, t2, eq2).arrange(DOWN, buff=0.20).move_to(ORIGIN)
        board1.shift(0.10 * DOWN)

        self.slow_write(board1[0], run_time=1.3)
        self.slow_write(board1[1], run_time=2.0)
        self.slow_write(board1[2], run_time=1.8)
        self.slow_write(board1[3], run_time=2.0)
        self.play(Write(eq2), Circumscribe(eq2, color=self.COLOR_ODD, fade_out=True), run_time=2.0)
        self.wait(1.0)
        self.clear_board()

        title2 = Tex("Then compare both sides modulo $4$", color=self.COLOR_NOTE).to_edge(UP)
        board2 = VGroup(title2, eq3, eq4, split, eq5, eq6, contradiction).arrange(DOWN, buff=0.20).move_to(ORIGIN)
        board2.shift(0.10 * DOWN)

        self.slow_write(board2[0], run_time=1.3)
        self.slow_write(board2[1], run_time=1.7)
        self.slow_write(board2[2], run_time=1.8)
        self.slow_write(board2[3], run_time=2.1)
        self.slow_write(board2[4], run_time=1.7)
        self.slow_write(board2[5], run_time=1.7)
        self.play(Write(contradiction), Circumscribe(contradiction, color=self.COLOR_ALERT, fade_out=True), run_time=1.9)
        self.wait(1.0)
        self.clear_board()

    def final_conclusion(self):
        title = Tex("Conclusion", color=BLUE_B).scale(0.98).to_edge(UP)
        t1 = Tex(
            r"The assumption of a nonzero integer solution leads to a contradiction.",
            color=self.COLOR_NOTE,
        ).scale(0.60)
        eq1 = MathTex(r"\boxed{(a,b,c)=(0,0,0)}").scale(1.28)
        eq1.set_color(self.COLOR_ACCENT)

        group = VGroup(title, t1, eq1).arrange(DOWN, buff=0.34).move_to(ORIGIN)

        glow_box = SurroundingRectangle(
            eq1,
            color=YELLOW,
            buff=0.34,
            stroke_width=8.0,
            stroke_opacity=0.18,
            corner_radius=0.18,
        )
        final_frame = SurroundingRectangle(
            eq1,
            color=self.COLOR_ACCENT,
            buff=0.24,
            stroke_width=3.0,
            corner_radius=0.12,
        )

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.7)
        self.slow_write(group[2], run_time=1.8)
        self.play(FadeIn(glow_box, scale=0.92), Create(final_frame), run_time=2.0)
        self.wait(2.2)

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
