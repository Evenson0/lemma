from manim import *
from pathlib import Path
import numpy as np


class Digits15nOnly80WithCode(MovingCameraScene):
    COLOR_BG = "#0B1020"
    COLOR_MAIN = "#4CC9F0"
    COLOR_ACCENT = "#F9C74F"
    COLOR_NOTE = "#A8DADC"
    COLOR_EIGHT = "#F4A261"
    COLOR_ZERO = "#90BE6D"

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

    def construct(self):
        self.camera.background_color = self.COLOR_BG
        self.add_background_glow()
        self.add_optional_music()

        self.intro_problem()
        self.computational_illustration()
        self.step_divisible_by_5()
        self.step_divisible_by_3()
        self.step_smallest_candidate()
        self.final_answer()
        self.celebration_fadeout()

    def intro_problem(self):
        title = Tex("Digits of $15n$", color=BLUE_B).scale(1.02).to_edge(UP)
        lines = VGroup(
            Tex(r"Find the smallest positive integer $n$ such that", color=self.COLOR_NOTE).scale(0.62),
            MathTex(r"\text{every digit of } 15n \text{ is } 8 \text{ or } 0").scale(0.92),
            Tex(r"Set $N=15n$.", color=self.COLOR_NOTE).scale(0.66),
        ).arrange(DOWN, buff=0.22)
        lines.next_to(title, DOWN, buff=0.34)
        lines[1].set_color_by_tex("8", self.COLOR_EIGHT)
        lines[1].set_color_by_tex("0", self.COLOR_ZERO)
        lines[2].set_color_by_tex("N", self.COLOR_MAIN)

        self.play(FadeIn(title, shift=0.2 * DOWN), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(line, shift=0.08 * DOWN) for line in lines], lag_ratio=0.16), run_time=2.8)
        self.wait(2.5)
        self.clear_board()

    def computational_illustration(self):
        title = Tex("Python Check", color=self.COLOR_NOTE).to_edge(UP)
        code_lines = VGroup(
            Text("def contains_only_8_and_0(number: int) -> bool:", font="Menlo", font_size=20, color="#93C5FD"),
            Text('    return all(digit in {"8", "0"} for digit in str(number))', font="Menlo", font_size=20, color="#E5E7EB"),
            Text(" ", font="Menlo", font_size=20, color="#E5E7EB"),
            Text("def solve_bruteforce(verbose: bool = True) -> int:", font="Menlo", font_size=20, color="#93C5FD"),
            Text("    n = 1", font="Menlo", font_size=20, color="#E5E7EB"),
            Text("    while True:", font="Menlo", font_size=20, color="#FCD34D"),
            Text("        value = 15 * n", font="Menlo", font_size=20, color="#E5E7EB"),
            Text("        valid = contains_only_8_and_0(value)", font="Menlo", font_size=20, color="#E5E7EB"),
            Text("        if verbose:", font="Menlo", font_size=20, color="#FCD34D"),
            Text('            print(f"n = {n:>3} | 15n = {value:>5} | digits = {list(str(value))} | valid = {valid}")', font="Menlo", font_size=18, color="#E5E7EB"),
            Text("        if valid:", font="Menlo", font_size=20, color="#FCD34D"),
            Text('            print("\\nFound solution.")', font="Menlo", font_size=20, color="#E5E7EB"),
            Text('            print(f"Smallest n = {n}")', font="Menlo", font_size=20, color="#E5E7EB"),
            Text('            print(f"15n = {value}")', font="Menlo", font_size=20, color="#E5E7EB"),
            Text("            return n", font="Menlo", font_size=20, color="#E5E7EB"),
            Text("        n += 1", font="Menlo", font_size=20, color="#E5E7EB"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.07)

        code_panel = RoundedRectangle(
            corner_radius=0.12,
            width=12.0,
            height=5.9,
            stroke_color="#374151",
            stroke_opacity=0.65,
        )
        code_panel.set_fill("#111827", opacity=0.92)
        code_lines.move_to(code_panel.get_center())
        code_lines.align_to(code_panel.get_left() + 0.35 * RIGHT, LEFT)
        code_group = VGroup(code_panel, code_lines).next_to(title, DOWN, buff=0.28)

        self.slow_write(title, run_time=1.0)
        self.play(FadeIn(code_panel, shift=0.1 * DOWN), run_time=0.9)
        self.play(
            LaggedStart(*[FadeIn(line, shift=0.05 * DOWN) for line in code_lines], lag_ratio=0.12),
            run_time=5.8,
        )
        self.wait(1.4)
        self.play(self.camera.frame.animate.scale(0.92).move_to(code_group), run_time=0.8)
        self.wait(0.8)
        self.clear_board()

        title2 = Tex("Execution Trace", color=self.COLOR_NOTE).to_edge(UP)
        trace_lines = VGroup(
            Text("n = 590 | 15n =  8850 | digits = ['8', '8', '5', '0'] | valid = False", font="Menlo", font_size=20, color=GRAY_B),
            Text("n = 591 | 15n =  8865 | digits = ['8', '8', '6', '5'] | valid = False", font="Menlo", font_size=20, color=GRAY_B),
            Text("n = 592 | 15n =  8880 | digits = ['8', '8', '8', '0'] | valid = True", font="Menlo", font_size=20, color=self.COLOR_ACCENT),
            Text(" ", font="Menlo", font_size=18, color=self.COLOR_NOTE),
            Text("Found solution.", font="Menlo", font_size=24, color=self.COLOR_NOTE),
            Text("Smallest n = 592", font="Menlo", font_size=24, color=self.COLOR_MAIN),
            Text("15n = 8880", font="Menlo", font_size=24, color=self.COLOR_ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)

        trace_panel = RoundedRectangle(
            corner_radius=0.12,
            width=12.0,
            height=4.7,
            stroke_color=GRAY_C,
            stroke_opacity=0.45,
        )
        trace_panel.set_fill("#111827", opacity=0.80)
        trace_lines.move_to(trace_panel.get_center())
        trace_lines.align_to(trace_panel.get_left() + 0.35 * RIGHT, LEFT)
        trace_group = VGroup(trace_panel, trace_lines).next_to(title2, DOWN, buff=0.34)

        self.slow_write(title2, run_time=1.0)
        self.play(FadeIn(trace_panel, shift=0.10 * DOWN), run_time=0.9)
        self.play(FadeIn(trace_lines[0], shift=0.05 * DOWN), run_time=0.55)
        self.play(FadeIn(trace_lines[1], shift=0.05 * DOWN), run_time=0.55)
        self.play(
            FadeIn(trace_lines[2], shift=0.07 * DOWN),
            Circumscribe(trace_lines[2], color=self.COLOR_ACCENT, fade_out=True, buff=0.10),
            run_time=0.95,
        )
        self.play(FadeIn(trace_lines[3], shift=0.04 * DOWN), run_time=0.20)
        self.play(FadeIn(trace_lines[4], shift=0.05 * DOWN), run_time=0.45)
        self.play(FadeIn(trace_lines[5], shift=0.05 * DOWN), run_time=0.45)
        self.play(FadeIn(trace_lines[6], shift=0.05 * DOWN), run_time=0.45)
        self.play(self.camera.frame.animate.scale(1.06).move_to(trace_group), run_time=0.8)
        self.wait(2.5)
        self.clear_board()

    def step_divisible_by_5(self):
        title = Tex("Divisibility by $5$", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Since $N=15n$, the number $N$ is divisible by $5$.", color=self.COLOR_NOTE).scale(0.63)
        eq1 = MathTex(r"N \equiv 0 \pmod{5}").scale(1.04)
        eq1.set_color_by_tex("N", self.COLOR_MAIN)

        t2 = Tex(r"So the last digit of $N$ must be $0$ or $5$.", color=self.COLOR_NOTE).scale(0.63)
        eq2 = MathTex(r"\text{allowed digits are only } 8 \text{ and } 0").scale(0.92)
        eq2.set_color_by_tex("8", self.COLOR_EIGHT)
        eq2.set_color_by_tex("0", self.COLOR_ZERO)

        eq3 = MathTex(r"\therefore N \text{ ends with } 0").scale(1.10)
        eq3.set_color_by_tex("N", self.COLOR_MAIN)
        eq3.set_color_by_tex("0", self.COLOR_ZERO)

        group = VGroup(title, t1, eq1, t2, eq2, eq3).arrange(DOWN, buff=0.26).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.4)
        self.slow_write(group[2], run_time=1.5)
        self.slow_write(group[3], run_time=1.5)
        self.slow_write(group[4], run_time=1.8)
        self.pulse_tex(eq2, "8", self.COLOR_EIGHT, run_time=0.6)
        self.pulse_tex(eq2, "0", self.COLOR_ZERO, run_time=0.6)
        self.play(Write(eq3), Circumscribe(eq3, color=self.COLOR_ZERO, fade_out=True), run_time=1.8)
        self.wait(2.5)
        self.clear_board()

    def step_divisible_by_3(self):
        title = Tex("Divisibility by $3$", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Also, $N=15n$ is divisible by $3$.", color=self.COLOR_NOTE).scale(0.63)
        eq1 = MathTex(r"N \equiv 0 \pmod{3}").scale(1.04)
        eq1.set_color_by_tex("N", self.COLOR_MAIN)

        t2 = Tex(r"If $N$ contains $k$ digits equal to $8$, then", color=self.COLOR_NOTE).scale(0.63)
        eq2 = MathTex(r"\text{sum of digits of } N = 8k").scale(1.00)
        eq2.set_color_by_tex("N", self.COLOR_MAIN)
        eq2.set_color_by_tex("8", self.COLOR_EIGHT)

        eq3 = MathTex(r"8k \equiv 0 \pmod{3}").scale(1.08)
        eq3.set_color_by_tex("8", self.COLOR_EIGHT)

        group1 = VGroup(title, t1, eq1, t2, eq2, eq3).arrange(DOWN, buff=0.24).move_to(ORIGIN)
        group1.shift(0.15 * DOWN)

        self.slow_write(group1[0], run_time=1.2)
        self.slow_write(group1[1], run_time=1.4)
        self.slow_write(group1[2], run_time=1.5)
        self.slow_write(group1[3], run_time=1.5)
        self.slow_write(group1[4], run_time=1.8)
        self.pulse_tex(eq2, "8", self.COLOR_EIGHT, run_time=0.6)
        self.slow_write(group1[5], run_time=1.6)
        self.wait(2.3)
        self.clear_board()

        title2 = Tex("Divisibility by $3$", color=self.COLOR_NOTE).to_edge(UP)
        t3 = Tex(r"Now reduce modulo $3$.", color=self.COLOR_NOTE).scale(0.63)
        eq4 = MathTex(r"8 \equiv 2 \pmod{3} \quad \Longrightarrow \quad 2k \equiv 0 \pmod{3}").scale(0.96)
        eq4.set_color_by_tex("8", self.COLOR_EIGHT)
        eq5 = MathTex(r"\therefore k \text{ must be a multiple of } 3").scale(1.06)
        eq5.set_color(self.COLOR_ACCENT)

        group2 = VGroup(title2, t3, eq4, eq5).arrange(DOWN, buff=0.30).move_to(ORIGIN)

        self.slow_write(group2[0], run_time=1.0)
        self.slow_write(group2[1], run_time=1.2)
        self.slow_write(group2[2], run_time=1.9)
        self.play(Write(eq5), Circumscribe(eq5, color=self.COLOR_ACCENT, fade_out=True), run_time=1.9)
        self.wait(2.5)
        self.clear_board()

    def step_smallest_candidate(self):
        title = Tex("Smallest Candidate", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"For the smallest positive number, use the fewest possible $8$'s.", color=self.COLOR_NOTE).scale(0.62)
        eq1 = MathTex(r"k=3").scale(1.18)
        eq1.set_color(self.COLOR_ACCENT)

        t2 = Tex(r"And the last digit must be $0$.", color=self.COLOR_NOTE).scale(0.62)
        eq2 = MathTex(r"N=8880").scale(1.26)
        eq2.set_color_by_tex("888", self.COLOR_EIGHT)
        eq2.set_color_by_tex("0", self.COLOR_ZERO)

        t3 = Tex(r"This is the smallest number made of digits $8$ and $0$", color=self.COLOR_NOTE).scale(0.58)
        t4 = Tex(r"with three $8$'s and ending in $0$.", color=self.COLOR_NOTE).scale(0.58)

        group = VGroup(title, t1, eq1, t2, eq2, t3, t4).arrange(DOWN, buff=0.20).scale(0.96).move_to(ORIGIN)

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.5)
        self.play(Write(eq1), Circumscribe(eq1, color=self.COLOR_ACCENT, fade_out=True), run_time=1.6)
        self.slow_write(group[3], run_time=1.4)
        self.slow_write(group[4], run_time=1.8)
        self.pulse_tex(eq2, "888", self.COLOR_EIGHT, run_time=0.7)
        self.pulse_tex(eq2, "0", self.COLOR_ZERO, run_time=0.7)
        self.slow_write(group[5], run_time=1.5)
        self.slow_write(group[6], run_time=1.5)
        self.wait(2.5)
        self.clear_board()

    def final_answer(self):
        title = Tex("Conclusion", color=self.COLOR_NOTE).to_edge(UP)
        t1 = Tex(r"Now divide by $15$.", color=self.COLOR_NOTE).scale(0.66)
        eq1 = MathTex(r"n=\frac{N}{15}=\frac{8880}{15}").scale(1.12)
        eq1.set_color_by_tex("n", self.COLOR_MAIN)
        eq1.set_color_by_tex("8880", self.COLOR_EIGHT)

        eq2 = MathTex(r"n=592").scale(1.24)
        eq2.set_color_by_tex("n", self.COLOR_MAIN)
        eq2_box = MathTex(r"n=592").scale(1.32)
        eq2_box.set_color_by_tex("n", self.COLOR_MAIN)
        group = VGroup(title, t1, eq1, eq2, eq2_box).arrange(DOWN, buff=0.30).move_to(ORIGIN)

        final_frame = SurroundingRectangle(
            eq2_box,
            color=self.COLOR_ACCENT,
            buff=0.24,
            stroke_width=3.0,
            corner_radius=0.12,
        )
        glow_box = SurroundingRectangle(
            eq2_box,
            color=YELLOW,
            buff=0.34,
            stroke_width=8.0,
            stroke_opacity=0.18,
            corner_radius=0.18,
        )

        self.slow_write(group[0], run_time=1.2)
        self.slow_write(group[1], run_time=1.4)
        self.slow_write(group[2], run_time=1.8)
        self.slow_write(group[3], run_time=1.6)
        self.play(
            FadeIn(glow_box, scale=0.92),
            Write(eq2_box),
            Create(final_frame),
            run_time=2.0,
        )
        self.wait(3.3)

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
