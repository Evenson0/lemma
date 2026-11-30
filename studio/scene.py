"""Manim renderer driven by the narration timing plan."""
import json, os
from pathlib import Path
from manim import *

class LemmaEpisode(Scene):
    def construct(self):
        plan=json.loads(Path(os.environ["LEMMA_PLAN"]).read_text(encoding="utf-8"))
        lang=plan["lang"]
        self.camera.background_color="#0B1020"
        width=config.frame_width
        height=config.frame_height
        def fit(mob,limit):
            if mob.width>limit:mob.scale_to_fit_width(limit)
            return mob
        for i,b in enumerate(plan["beats"]):
            brand=Text("L E M M A",font_size=25,color="#70DFC1").to_edge(UP,buff=.35)
            heading=fit(Text(b["heading"][lang],font_size=43,color=WHITE),width*.87)
            heading.next_to(brand,DOWN,buff=.35)
            if b["visual"]=="tournament":
                points=[UP*1.2,LEFT*1.7+DOWN*.7,RIGHT*1.7+DOWN*.7]
                links=VGroup(*[Line(points[a],points[c],color="#4CC9F0",stroke_width=4) for a,c in [(0,1),(1,2),(0,2)]])
                dots=VGroup(*[Circle(radius=.24,fill_color="#70DFC1",fill_opacity=1,stroke_width=0).move_to(p) for p in points])
                visual=VGroup(links,dots)
            else:
                visual=MathTex(b["latex"],color="#F9C74F",font_size=54)
            fit(visual,width*.87)
            if visual.height>height*.40:visual.scale_to_fit_height(height*.32)
            visual.move_to(ORIGIN)
            footer=Text(f"{i+1:02d} / {len(plan['beats']):02d}",font_size=23,color="#A8B8CC").to_edge(DOWN,buff=.4)
            progress=Line(LEFT*width*.41,RIGHT*width*.41,color="#314057",stroke_width=5).next_to(footer,UP,buff=.2)
            filled=Line(progress.get_start(),progress.get_start()+(progress.get_end()-progress.get_start())*(i+1)/len(plan["beats"]),color="#70DFC1",stroke_width=5)
            self.add(brand,heading,footer,progress,filled)
            self.play(FadeIn(visual,shift=UP*.15),run_time=.45)
            self.wait(b["seconds"]-.45)
            self.clear()
