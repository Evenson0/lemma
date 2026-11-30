from manim import *
from pathlib import Path
import numpy as np


class IncreasingFunctionFFN3N(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_SOFT = "#90BE6D"
    COLOR_WARN = "#F4A261"

    def slow_write(self, mobj, run_time=2.0):
        self.play(Write(mobj), run_time=run_time * 1.45)
        self.wait(0.4)

    def clear_board(self):
        if self.mobjects:
            self.play(FadeOut(Group(*self.mobjects)), run_time=1.05)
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
        self.add(glow_left, glow_right)

    def add_optional_music(self):
        music_path = Path(__file__).resolve().parents[1] / "assets" / "music" / "bg_music.mp3"
        if music_path.exists():
            self.add_sound(str(music_path), gain=-12)

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.goal_formula()
        self.monotone_inequality()
        self.find_first_values()
        self.induction_step()
        self.block_argument()
        self.compute_f100()
        self.celebration_fadeout()

    def intro_problem(self):
        title = Tex("Problem", color=BLUE_B).scale(1.02).to_edge(UP)
        lines = VGroup(
            Tex(
                r"Consider the following problem.",
                color=self.COLOR_NOTE,
            ).scale(0.60),
            Tex(
                r"Let $f$ be a function from the positive integers into the positive integers such that",
                color=self.COLOR_NOTE,
            ).scale(0.54),
            MathTex(r"f(n+1)>f(n)").scale(0.90),
            MathTex(r"f(f(n))=3n").scale(0.96),
            Tex(r"for all positive integers $n$.", color=self.COLOR_NOTE).scale(0.54),
            Tex(r"Find $f(100)$.", color=self.COLOR_NOTE).scale(0.68),
        ).arrange(DOWN, buff=0.16)
        lines.next_to(title, DOWN, buff=0.32)
        lines[2].set_color_by_tex("f", self.COLOR_MAIN)
        lines[3].set_color_by_tex("f", self.COLOR_MAIN)
        lines[3].set_color_by_tex("3n", self.COLOR_ACCENT)

        self.play(FadeIn(title, shift=0.18 * DOWN), run_time=0.95)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.14), run_time=3.8)
        self.wait(1.0)
        self.clear_board()

    def goal_formula(self):
        t1 = Tex(
            r"We will show that for any integers $k\ge 0$ and $0\le m<3^k$,",
            color=self.COLOR_NOTE,
        ).scale(0.58)
        eq1 = MathTex(r"f(3^k+m)=2\cdot 3^k+m").scale(1.10)
        eq1.set_color(self.COLOR_ACCENT)
        group = VGroup(t1, eq1).arrange(DOWN, buff=0.26).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.8)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_ACCENT, fade_out=True), run_time=2.0)
        self.wait(0.9)
        self.clear_board()

    def monotone_inequality(self):
        t1 = Tex(
            r"Since $f(n+1)>f(n)$, the function is strictly increasing.",
            color=self.COLOR_NOTE,
        ).scale(0.58)
        t2 = Tex(
            r"This implies that for any positive integers $n$ and $m$,",
            color=self.COLOR_NOTE,
        ).scale(0.58)
        eq1 = MathTex(r"f(n+m)\ge f(n)+m").scale(1.08)
        eq1.set_color_by_tex("f", self.COLOR_MAIN)
        eq1.set_color_by_tex("+m", self.COLOR_WARN)
        group = VGroup(t1, t2, eq1).arrange(DOWN, buff=0.24).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.5)
        self.slow_write(group[1], run_time=1.5)
        self.slow_write(group[2], run_time=1.8)
        self.pulse_tex(eq1, "f(n+m)", self.COLOR_MAIN, run_time=0.6)
        self.wait(0.9)
        self.clear_board()

    def find_first_values(self):
        eq1 = MathTex(r"f(f(1))=3").scale(1.08)
        eq1.set_color_by_tex("f", self.COLOR_MAIN)
        eq1.set_color_by_tex("3", self.COLOR_ACCENT)

        t1 = Tex(r"Suppose $f(1)>2$. Then", color=self.COLOR_NOTE).scale(0.58)
        eq2 = MathTex(
            r"3=f(f(1))\ge f(f(1)-1)+1\ge f(2)+1\ge f(1)+2"
        ).scale(0.84)
        eq2.set_color_by_tex("f(1)", self.COLOR_MAIN)
        eq2.set_color_by_tex("3", self.COLOR_ACCENT)

        t2 = Tex(r"which is impossible.", color=self.COLOR_NOTE).scale(0.58)
        t3 = Tex(r"If $f(1)=1$, then", color=self.COLOR_NOTE).scale(0.58)
        eq3 = MathTex(r"f(f(1))=f(1)=1").scale(1.02)
        eq3.set_color_by_tex("f(1)", self.COLOR_MAIN)
        t4 = Tex(r"again a contradiction.", color=self.COLOR_NOTE).scale(0.58)
        eq4 = MathTex(r"f(1)=2").scale(1.14)
        eq4.set_color(self.COLOR_ACCENT)
        eq5 = MathTex(r"f(2)=f(f(1))=3").scale(1.08)
        eq5.set_color(self.COLOR_SOFT)

        group = VGroup(eq1, t1, eq2, t2, t3, eq3, t4, eq4, eq5).arrange(DOWN, buff=0.18).move_to(ORIGIN)
        group.shift(0.05 * DOWN)

        self.slow_write(group[0], run_time=1.4)
        self.slow_write(group[1], run_time=1.2)
        self.slow_write(group[2], run_time=2.4)
        self.slow_write(group[3], run_time=1.0)
        self.slow_write(group[4], run_time=1.0)
        self.slow_write(group[5], run_time=1.6)
        self.slow_write(group[6], run_time=1.0)
        self.play(Write(eq4), Circumscribe(eq4, color=self.COLOR_ACCENT, fade_out=True), run_time=1.8)
        self.play(Write(eq5), Circumscribe(eq5, color=self.COLOR_SOFT, fade_out=True), run_time=1.8)
        self.wait(1.0)
        self.clear_board()

    def induction_step(self):
        t1 = Tex(
            r"We prove by induction that for every nonnegative integer $k$,",
            color=self.COLOR_NOTE,
        ).scale(0.56)
        eq1 = MathTex(r"f(2\cdot 3^k)=3^{k+1}").scale(1.02)
        eq2 = MathTex(r"f(3^k)=2\cdot 3^k").scale(1.02)
        eq1.set_color_by_tex("3^k", self.COLOR_SOFT)
        eq1.set_color_by_tex(r"3^{k+1}", self.COLOR_SOFT)
        eq2.set_color_by_tex("3^k", self.COLOR_SOFT)

        t2 = Tex(r"For $k=0$ this is already known:", color=self.COLOR_NOTE).scale(0.56)
        eq3 = MathTex(r"f(1)=2,\qquad f(2)=3").scale(1.04)
        eq3.set_color(self.COLOR_ACCENT)

        t3 = Tex(r"Assume both statements hold for some $k$.", color=self.COLOR_NOTE).scale(0.56)
        eq4 = MathTex(r"f(3^{k+1})=f(f(2\cdot 3^k))=3\cdot 2\cdot 3^k=2\cdot 3^{k+1}").scale(0.86)
        eq5 = MathTex(r"f(2\cdot 3^{k+1})=f(f(3^{k+1}))=3\cdot 3^{k+1}=3^{k+2}").scale(0.86)
        eq4.set_color_by_tex(r"3^{k+1}", self.COLOR_SOFT)
        eq5.set_color_by_tex(r"3^{k+1}", self.COLOR_SOFT)
        eq5.set_color_by_tex(r"3^{k+2}", self.COLOR_SOFT)
        t4 = Tex(r"This completes the induction.", color=self.COLOR_NOTE).scale(0.56)

        group = VGroup(t1, eq1, eq2, t2, eq3, t3, eq4, eq5, t4).arrange(DOWN, buff=0.17).move_to(ORIGIN)
        group.shift(0.04 * DOWN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.5)
        self.slow_write(group[2], run_time=1.5)
        self.slow_write(group[3], run_time=1.2)
        self.slow_write(group[4], run_time=1.4)
        self.slow_write(group[5], run_time=1.2)
        self.slow_write(group[6], run_time=2.2)
        self.slow_write(group[7], run_time=2.2)
        self.slow_write(group[8], run_time=1.1)
        self.wait(1.0)
        self.clear_board()

    def block_argument(self):
        t1 = Tex(r"Now consider the values", color=self.COLOR_NOTE).scale(0.56)
        eq1 = MathTex(r"f(3^k+m)").scale(1.04)
        eq1.set_color_by_tex("3^k", self.COLOR_SOFT)
        t2 = Tex(r"for", color=self.COLOR_NOTE).scale(0.56)
        eq2 = MathTex(r"m=0,1,\dots,3^k-1").scale(1.00)
        eq2.set_color_by_tex("3^k", self.COLOR_SOFT)
        t3 = Tex(
            r"These values must form a strictly increasing sequence of $3^k$ integers.",
            color=self.COLOR_NOTE,
        ).scale(0.55)
        t4 = Tex(r"From the previous step we know that", color=self.COLOR_NOTE).scale(0.56)
        eq3 = MathTex(r"f(3^k)=2\cdot 3^k").scale(1.00)
        eq4 = MathTex(r"f(2\cdot 3^k)=3^{k+1}").scale(1.00)
        eq3.set_color_by_tex("3^k", self.COLOR_SOFT)
        eq4.set_color_by_tex("3^k", self.COLOR_SOFT)
        eq4.set_color_by_tex(r"3^{k+1}", self.COLOR_SOFT)
        t5 = Tex(r"Therefore the values $f(3^k+m)$ must lie inside the interval", color=self.COLOR_NOTE).scale(0.54)
        eq5 = MathTex(r"[2\cdot 3^k,\; 3\cdot 3^k-1]").scale(1.04)
        eq5.set_color(self.COLOR_WARN)
        t6 = Tex(r"This interval contains exactly $3^k$ integers.", color=self.COLOR_NOTE).scale(0.56)
        t7 = Tex(
            r"Since we need a strictly increasing sequence of exactly $3^k$ integers in this interval,",
            color=self.COLOR_NOTE,
        ).scale(0.51)
        t8 = Tex(r"they must fill the entire interval.", color=self.COLOR_NOTE).scale(0.56)
        eq6 = MathTex(r"f(3^k+m)=2\cdot 3^k+m").scale(1.10)
        eq6.set_color(self.COLOR_ACCENT)

        first_board = VGroup(t1, eq1, t2, eq2, t3, t4, eq3, eq4).arrange(DOWN, buff=0.16).move_to(ORIGIN)
        first_board.shift(0.06 * DOWN)

        self.slow_write(first_board[0], run_time=1.0)
        self.slow_write(first_board[1], run_time=1.4)
        self.slow_write(first_board[2], run_time=0.9)
        self.slow_write(first_board[3], run_time=1.3)
        self.slow_write(first_board[4], run_time=1.4)
        self.slow_write(first_board[5], run_time=1.0)
        self.slow_write(first_board[6], run_time=1.2)
        self.slow_write(first_board[7], run_time=1.2)
        self.wait(0.8)
        self.clear_board()

        second_board = VGroup(t5, eq5, t6, t7, t8, eq6).arrange(DOWN, buff=0.18).move_to(ORIGIN)
        second_board.shift(0.10 * DOWN)

        self.slow_write(second_board[0], run_time=1.2)
        self.slow_write(second_board[1], run_time=1.3)
        self.slow_write(second_board[2], run_time=1.0)
        self.slow_write(second_board[3], run_time=1.2)
        self.slow_write(second_board[4], run_time=1.0)
        self.play(Write(eq6), Circumscribe(eq6, color=self.COLOR_ACCENT, fade_out=True), run_time=2.0)
        self.wait(1.0)
        self.clear_board()

    def compute_f100(self):
        title = Tex("Computing $f(100)$", color=BLUE_B).scale(0.98).to_edge(UP)
        t1 = Tex(r"We write", color=self.COLOR_NOTE).scale(0.60)
        eq1 = MathTex(r"100=3^4+19").scale(1.10)
        eq2 = MathTex(r"3^4=81").scale(1.10)
        eq1.set_color_by_tex(r"3^4", self.COLOR_SOFT)
        eq2.set_color_by_tex(r"3^4", self.COLOR_SOFT)

        t2 = Tex(r"Using the formula,", color=self.COLOR_NOTE).scale(0.60)
        eq3 = MathTex(r"f(100)=f(3^4+19)=2\cdot 3^4+19").scale(1.04)
        eq3.set_color_by_tex("f(100)", self.COLOR_MAIN)
        eq3.set_color_by_tex(r"3^4", self.COLOR_SOFT)

        t3 = Tex(r"Therefore,", color=self.COLOR_NOTE).scale(0.60)
        eq4 = MathTex(r"f(100)=2\cdot 81+19=162+19=181").scale(1.12)
        eq4.set_color_by_tex("f(100)", self.COLOR_MAIN)

        final_box = MathTex(r"\boxed{f(100)=181}").scale(1.34)
        final_box.set_color(self.COLOR_ACCENT)
        final_box.to_edge(DOWN).shift(0.18 * UP)
        frame = SurroundingRectangle(
            final_box,
            color=self.COLOR_ACCENT,
            buff=0.22,
            stroke_width=3.0,
            corner_radius=0.12,
        )
        glow = SurroundingRectangle(
            final_box,
            color=YELLOW,
            buff=0.32,
            stroke_width=8.0,
            stroke_opacity=0.18,
            corner_radius=0.18,
        )

        first_board = VGroup(title, t1, eq1, eq2).arrange(DOWN, buff=0.24).move_to(ORIGIN)
        first_board.shift(0.35 * UP)

        self.slow_write(first_board[0], run_time=1.2)
        self.slow_write(first_board[1], run_time=0.9)
        self.slow_write(first_board[2], run_time=1.4)
        self.slow_write(first_board[3], run_time=1.2)
        self.wait(0.9)
        self.clear_board()

        second_board = VGroup(t2, eq3, t3, eq4).arrange(DOWN, buff=0.24).move_to(ORIGIN)
        second_board.shift(0.55 * UP)

        self.slow_write(second_board[0], run_time=0.9)
        self.slow_write(second_board[1], run_time=1.8)
        self.slow_write(second_board[2], run_time=0.9)
        self.slow_write(second_board[3], run_time=1.8)
        self.play(FadeIn(glow, scale=0.92), Create(frame), Write(final_box), run_time=2.2)
        self.wait(2.2)

    def celebration_fadeout(self):
        colors = [YELLOW, BLUE_B, GREEN_B, RED_B, PURPLE_B]
        rng = np.random.default_rng(17)
        for i in range(10):
            cx = float(rng.uniform(-6.1, 6.1))
            cy = float(rng.uniform(-3.0, 3.1))
            center = np.array([cx, cy, 0.0])
            color = colors[i % len(colors)]
            rays = VGroup(
                *[
                    Line(center, center + 0.82 * rotate_vector(RIGHT, a), color=color, stroke_width=2.5)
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
            self.play(FadeOut(burst, scale=1.18), run_time=0.20)
