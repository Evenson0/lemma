"""Original Lemma visual system. Explicit safe rectangles and frame-accurate transitions."""
from manim import *
import textwrap, json, os
from pathlib import Path

BG="#0B1120"; INK="#F2F5FA"; MUTED="#A9BCD0"; MINT="#72DEC4"; GOLD="#F4C76A"; BLUE="#58C7EC"; PINK="#F18B9D"; GRID="#2B4058"
FONT="CMU Serif"

class Cinema(Scene):
    def fit(self,m,w,h=None):
        if m.width>w:m.scale_to_fit_width(w)
        if h is not None and m.height>h:m.scale_to_fit_height(h)
        return m
    def label(self,fr,en,size=30,color=MUTED):
        return Text(fr if self.lang=="fr" else en,font=FONT,font_size=size,color=color)
    def eq(self,s,size=48,color=GOLD):
        return MathTex(s,font_size=size,color=color)
    def setup_film(self,data):
        self.lang=data["lang"];self.vertical=data["format"]=="vertical"
        self.fw=config.frame_width;self.fh=config.frame_height
        self.camera.background_color=BG
        expected=9/16 if self.vertical else 16/9
        if abs(self.fw/self.fh-expected)>1e-6 or abs(self.camera.frame_width/self.camera.frame_height-expected)>1e-6 or abs(config.pixel_width/config.pixel_height-expected)>1e-6:
            raise ValueError("Logical and pixel aspect ratios must match the requested orientation")
        self.layout=[]
    def begin_beat(self,b,i,tag):
        self.total=round(b["seconds"]*config.frame_rate);self.used=0
        self.frames=self.total
        self.brand=Text("LEMMA",font="CMU Sans Serif",font_size=26 if self.vertical else 20,color=MUTED).set_opacity(.82)
        title=b["heading"][self.lang]
        wrapped="\n".join(textwrap.wrap(title,width=21 if self.vertical else 52,break_long_words=False,break_on_hyphens=False))
        self.title=Text(wrapped,font=FONT,font_size=56 if self.vertical else 39,weight="NORMAL",line_spacing=.95,color=INK)
        if self.vertical:
            # Conservative social overlay margins; reserve space for app controls.
            x=-.035*self.fw
            self.fit(self.brand,self.fw*.76,self.fh*.032)
            self.brand.move_to([-.44*self.fw+self.brand.width/2,.365*self.fh,0])
            self.fit(self.title,self.fw*.79,self.fh*.115)
            self.title.move_to([x,.275*self.fh,0])
            self.audit_rect("header",VGroup(self.brand,self.title),-.46*self.fw,.39*self.fw,.21*self.fh,.39*self.fh)
        else:
            self.fit(self.brand,self.fw*.84,self.fh*.045)
            self.brand.move_to([-.46*self.fw+self.brand.width/2,.414*self.fh,0])
            self.fit(self.title,self.fw*.85,self.fh*.105)
            self.title.move_to(UP*self.fh*.312)
            self.audit_rect("header",VGroup(self.brand,self.title),-.48*self.fw,.48*self.fw,.24*self.fh,.47*self.fh)
        self.add(self.brand,self.title)
    def place_board(self,m):
        if self.vertical:
            # Upscale small boards to fill the usable portrait envelope.
            factor=min(.80*self.fw/max(m.width,1e-6),.48*self.fh/max(m.height,1e-6),2.7)
            m.scale(factor)
            m.move_to([-.035*self.fw,-.045*self.fh,0])
            self.audit_rect("board",m,-.445*self.fw,.375*self.fw,-.295*self.fh,.205*self.fh)
        else:
            self.fit(m,self.fw*.90,self.fh*.60)
            m.move_to(DOWN*self.fh*.095)
            self.audit_rect("board",m,-.46*self.fw,.46*self.fw,-.405*self.fh,.215*self.fh)
        return m
    def audit_rect(self,role,m,l,r,b,t):
        bounds=[float(m.get_left()[0]),float(m.get_right()[0]),float(m.get_bottom()[1]),float(m.get_top()[1])]
        if bounds[0]<l-1e-5 or bounds[1]>r+1e-5 or bounds[2]<b-1e-5 or bounds[3]>t+1e-5:
            raise ValueError(f"Unsafe {role}: {bounds}, allowed {(l,r,b,t)}")
        self.layout.append({"role":role,"bounds":bounds,"allowed":[l,r,b,t]})
    def step(self,fn,weight):
        # Leave a short fade at the end of every beat except the last.
        available=max(0,self.total-self.used-self.transition_frames)
        if available==0:return
        n=max(1,min(available,round(weight*self.total)))
        self.play(fn(),run_time=n/config.frame_rate);self.used+=n
    def animate_for(self,fn,portion):
        self.step(fn,portion)
    def finish_beat(self,last):
        remaining=self.total-self.used-self.transition_frames
        if remaining>0:self.wait(remaining/config.frame_rate)
        if self.transition_frames and self.mobjects:
            self.play(*[FadeOut(m) for m in list(self.mobjects)],run_time=self.transition_frames/config.frame_rate)
        elif self.transition_frames:self.wait(self.transition_frames/config.frame_rate)
        self.clear()
    def film(self,data,tag,make_board):
        self.setup_film(data)
        for i,b in enumerate(data["beats"]):
            self.begin_beat(b,i,tag)
            last=i==len(data["beats"])-1
            self.transition_frames=0 if last else min(round(.30*config.frame_rate),max(1,self.total//10))
            group,events=make_board(b)
            self.place_board(group)
            for fn,weight in events:self.step(fn,weight)
            self.finish_beat(last)
        Path(os.environ["LEMMA_LAYOUT"]).write_text(json.dumps({"frame":[self.fw,self.fh],"pixels":[config.pixel_width,config.pixel_height],"orientation":"vertical" if self.vertical else "horizontal","checks":self.layout},indent=2),encoding="utf-8")
