"""Polynomial positivity: Rolle's theorem and a global minimum, after Workshop #5."""
import os,json
from pathlib import Path
from manim import *
from cinema import Cinema,FONT,INK,MUTED,MINT,GOLD,BLUE,PINK,GRID,BG

class PositivityFilm(Cinema):
    def construct(self):
        data=json.loads(Path(os.environ["LEMMA_PLAN"]).read_text())
        self.film(data,"",self.board)

    def axes(self,xr=(-2.5,2.5,1),yr=(-2,5,1)):
        a=Axes(x_range=xr,y_range=yr,x_length=5.4 if self.vertical else 7.8,y_length=3.8 if self.vertical else 3.0,tips=False,
               axis_config={"stroke_color":MUTED,"stroke_width":1.5,"include_ticks":False})
        zero=DashedLine(a.c2p(xr[0],0),a.c2p(xr[1],0),color=MUTED,stroke_width=1.2)
        z=self.eq("0",24,MUTED).next_to(a.c2p(0,0),DL,buff=.10)
        return a,VGroup(a,zero,z)
    def plot(self,a,fn,xr,col=BLUE):
        return a.plot(fn,x_range=xr,color=col,stroke_width=4,use_smoothing=True)
    def line(self,a,x1,y1,x2,y2,col=GOLD):
        return Line(a.c2p(x1,y1),a.c2p(x2,y2),color=col,stroke_width=3)
    def board(self,b):
        d=b["design"]
        if d=="statement":
            # Full original statement, not just an implication or an illustrative graph.
            # Show every hypothesis and both universal quantifiers before starting the proof.
            if self.lang=="fr":
                intro="Soit f(x) un polynôme à coefficients réels,\net supposons que"
                bridge="pour tout nombre réel x. Démontrer que"
                end="pour tout nombre réel x."
                if self.vertical:
                    intro="Soit f(x) un polynôme\nà coefficients réels,\net supposons que"
                    bridge="pour tout nombre réel x.\nDémontrer que"
            else:
                intro="Let f(x) be a polynomial with real coefficients,\nand suppose that"
                bridge="for all real numbers x. Prove that"
                end="for all real numbers x."
                if self.vertical:
                    intro="Let f(x) be a polynomial\nwith real coefficients,\nand suppose that"
                    bridge="for all real numbers x.\nProve that"
            size=37 if self.vertical else 38
            opening=Text(intro,font=FONT,font_size=size,color=INK,line_spacing=1.05)
            hyp=self.eq(r"f(x)+f'(x)>0",58,MINT)
            transition=Text(bridge,font=FONT,font_size=size,color=INK,line_spacing=1.05)
            goal=self.eq(r"f(x)>0",58,GOLD)
            closing=Text(end,font=FONT,font_size=size,color=INK)
            g=VGroup(opening,hyp,transition,goal,closing).arrange(DOWN,buff=.33 if self.vertical else .27)
            # Reveal the complete statement promptly and hold it for reading.
            return g,[(lambda:FadeIn(g),.12)]
        if d=="question":
            a,axes=self.axes();f=self.plot(a,lambda x:x*x-1,[-2.35,2.35],BLUE)
            valley=Polygon(*[a.c2p(x,x*x-1) for x in [i/40 for i in range(-40,41)]],a.c2p(1,0),a.c2p(-1,0),stroke_width=0,fill_color=PINK,fill_opacity=.25)
            q=VGroup(self.eq(r"f(x)+f'(x)>0",50,MINT),self.label("Peut-elle passer sous zéro ?","Can it dip below zero?",35,GOLD)).arrange(DOWN,buff=.30)
            g=VGroup(q,VGroup(axes,f,valley)).arrange(DOWN,buff=.4)
            return g,[(lambda:Write(q[0]),.18),(lambda:FadeIn(axes),.12),(lambda:Create(f),.25),(lambda:FadeIn(valley),.13),(lambda:FadeIn(q[1]),.13)]
        if d=="ends":
            const=self.eq(r"f=c\ \Rightarrow\ f'=0,\ c>0",35,MINT)
            eqs=VGroup(self.eq(r"f(x)=a_nx^n+\cdots",44,BLUE),self.eq(r"f'(x)=na_nx^{n-1}+\cdots",39,MUTED),self.eq(r"f+f'=a_nx^n+\cdots",42,GOLD)).arrange(DOWN,buff=.24)
            a,axes=self.axes((-2.3,2.3,1),(-1,5,1));f=self.plot(a,lambda x:.21*x**4+.1*x*x+.1,[-2.1,2.1],BLUE)
            arrows=VGroup(Arrow(a.c2p(-1.85,.21*1.85**4+.1*1.85**2+.1),a.c2p(-2.1,4.9),color=MINT,buff=0,max_tip_length_to_length_ratio=.24),Arrow(a.c2p(1.85,.21*1.85**4+.1*1.85**2+.1),a.c2p(2.1,4.9),color=MINT,buff=0,max_tip_length_to_length_ratio=.24))
            q=self.eq(r"n\text{ even},\ a_n>0\ \Rightarrow\ \lim_{x\to\pm\infty}f(x)=+\infty",31,MINT)
            if self.lang=="fr":q=self.eq(r"n\text{ pair},\ a_n>0\ \Rightarrow\ \lim_{x\to\pm\infty}f(x)=+\infty",31,MINT)
            g=VGroup(const,eqs,VGroup(axes,f,arrows),q).arrange(DOWN,buff=.22)
            return g,[(lambda:Write(const),.12),(lambda:LaggedStart(*[Write(e) for e in eqs],lag_ratio=.45),.27),(lambda:FadeIn(axes),.09),(lambda:Create(f),.15),(lambda:LaggedStart(*[Create(ar) for ar in arrows],lag_ratio=.15),.10),(lambda:Write(q),.15)]
        if d=="touch":
            a,axes=self.axes();f=self.plot(a,lambda x:x*x,[-2.1,2.1],BLUE);point=Dot(a.c2p(0,0),color=GOLD,radius=.10)
            tangent=self.line(a,-.8,0,.8,0);r=self.eq("r",30,GOLD).next_to(point,DOWN,buff=.16)
            q=VGroup(self.eq(r"f(r)=0,\quad f'(r)=0",45,INK),self.eq(r"f(r)+f'(r)=0",48,PINK),self.label("Impossible : la somme doit être > 0","Impossible: the sum must be > 0",30)).arrange(DOWN,buff=.26)
            g=VGroup(VGroup(axes,f,point,tangent,r),q).arrange(DOWN,buff=.34)
            return g,[(lambda:FadeIn(axes),.08),(lambda:Create(f),.22),(lambda:AnimationGroup(FadeIn(point),Create(tangent),Write(r)),.17),(lambda:Write(q[0]),.14),(lambda:Write(q[1]),.17),(lambda:FadeIn(q[2]),.12)]
        if d in ("valley","rolle","contradiction"):
            a,axes=self.axes();fn=lambda x:x*x-1
            f=self.plot(a,fn,[-2.35,2.35],BLUE)
            neg=Polygon(*[a.c2p(i/40,fn(i/40)) for i in range(-40,41)],a.c2p(1,0),a.c2p(-1,0),stroke_width=0,fill_color=PINK,fill_opacity=.23)
            roots=VGroup(Dot(a.c2p(-1,0),color=MINT,radius=.085),Dot(a.c2p(1,0),color=MINT,radius=.085))
            labs=VGroup(self.eq("x_1",30,MINT).next_to(roots[0],UP,buff=.15),self.eq("x_2",30,MINT).next_to(roots[1],UP,buff=.15))
            valley=VGroup(axes,neg,f,roots,labs)
            if d=="valley":
                q=VGroup(self.label("Racines simples : changement de signe","Simple roots: sign changes",30),self.eq(r"f(x)<0\quad (x_1<x<x_2)",41,PINK)).arrange(DOWN,buff=.24)
                g=VGroup(valley,q).arrange(DOWN,buff=.34)
                return g,[(lambda:FadeIn(axes),.08),(lambda:Create(f),.23),(lambda:AnimationGroup(FadeIn(roots),Write(labs)),.18),(lambda:FadeIn(neg),.16),(lambda:FadeIn(q[0]),.11),(lambda:Write(q[1]),.14)]
            point=Dot(a.c2p(0,-1),color=GOLD,radius=.105);tan=self.line(a,-.78,-1,.78,-1)
            lab=self.eq("a",30,GOLD).next_to(point,DOWN,buff=.16)
            if d=="rolle":
                q=VGroup(self.eq(r"f(x_1)=f(x_2)=0",44,INK),self.label("Théorème de Rolle","Rolle's theorem",32,MUTED),self.eq(r"\exists a\in(x_1,x_2): f'(a)=0",40,GOLD)).arrange(DOWN,buff=.22)
                g=VGroup(VGroup(valley,point,tan,lab),q).arrange(DOWN,buff=.32)
                return g,[(lambda:FadeIn(valley),.13),(lambda:Write(q[0]),.12),(lambda:FadeIn(q[1]),.10),(lambda:AnimationGroup(FadeIn(point),Create(tan),Write(lab)),.27),(lambda:Write(q[2]),.24)]
            height=DashedLine(a.c2p(0,0),a.c2p(0,-1),color=PINK,stroke_width=2.5)
            q=VGroup(self.eq(r"f(a)<0,\quad f'(a)=0",43,INK),self.eq(r"f(a)+f'(a)=f(a)<0",47,PINK),self.eq(r"\text{contradiction!}",37,GOLD)).arrange(DOWN,buff=.20)
            g=VGroup(VGroup(valley,point,tan,lab,height),q).arrange(DOWN,buff=.32)
            return g,[(lambda:FadeIn(valley),.12),(lambda:AnimationGroup(FadeIn(point),Create(tan),Write(lab),Create(height)),.20),(lambda:Write(q[0]),.15),(lambda:Write(q[1]),.23),(lambda:Indicate(q[1],color=GOLD),.11),(lambda:Write(q[2]),.10)]
        if d=="minimum":
            a,axes=self.axes();f=self.plot(a,lambda x:.55*x*x+1.15,[-2.5,2.5],MINT)
            point=Dot(a.c2p(0,1.15),color=GOLD,radius=.10);tan=self.line(a,-1.0,1.15,1.0,1.15)
            mark=self.eq("m",30,GOLD).next_to(point,DOWN,buff=.17)
            q=VGroup(self.label("Un minimum global existe","A global minimum exists",30),self.eq(r"f'(m)=0",43,GOLD),self.eq(r"f(x)\geq f(m)=f(m)+f'(m)>0",37,MINT)).arrange(DOWN,buff=.22)
            g=VGroup(VGroup(axes,f,point,tan,mark),q).arrange(DOWN,buff=.32)
            return g,[(lambda:FadeIn(axes),.10),(lambda:Create(f),.22),(lambda:FadeIn(q[0]),.11),(lambda:AnimationGroup(FadeIn(point),Create(tan),Write(mark)),.18),(lambda:Write(q[1]),.13),(lambda:Write(q[2]),.18)]
        if d=="example":
            a,axes=self.axes((-2.5,2,1),(-3,6,1))
            def pair(c):
                return VGroup(self.plot(a,lambda x:x*x+c,[-2,1.75],BLUE),self.plot(a,lambda x:(x+1)**2+c-1,[-2.5,1],GOLD))
            before,after=pair(-1),pair(2)
            tag1=self.eq("c=-1",33,PINK);tag2=self.eq("c=2",33,MINT);slot=VGroup(tag1,tag2)
            tag2.move_to(tag1)
            keys=VGroup(self.eq(r"f=x^2+c",38,BLUE),self.eq(r"f+f'=(x+1)^2+c-1",36,GOLD)).arrange(DOWN,buff=.12)
            q=self.eq(r"f+f'>0\ \Leftrightarrow\ c>1",39,MINT)
            g=VGroup(keys,slot,VGroup(axes,before,after),q).arrange(DOWN,buff=.26)
            return g,[(lambda:FadeIn(keys),.10),(lambda:FadeIn(axes),.08),(lambda:AnimationGroup(Create(before),Write(tag1)),.20),(lambda:AnimationGroup(Transform(before,after),TransformMatchingTex(tag1,tag2)),.31),(lambda:Write(q),.20)]
        a,axes=self.axes();f=self.plot(a,lambda x:.55*x*x+1.15,[-2.5,2.5],MINT)
        q=self.eq(r"\boxed{f(x)>0\quad \forall x\in\mathbb R}",45,GOLD)
        note=self.label("Hauteur + pente · une propriété globale","Height + slope · a global property",29)
        g=VGroup(VGroup(axes,f),q,note).arrange(DOWN,buff=.35)
        return g,[(lambda:FadeIn(axes),.10),(lambda:Create(f),.30),(lambda:Write(q),.25),(lambda:FadeIn(note),.15)]
