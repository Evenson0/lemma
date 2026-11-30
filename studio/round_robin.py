"""Original visual explanation of the 1965 Putnam tournament identity."""
import json, os
from pathlib import Path
import numpy as np
from manim import *

BG="#0B1020"; W="#4CC9F0"; L="#FF8291"; GOLD="#F9C74F"; MINT="#70DFC1"; MUTED="#A8B8CC"

class RoundRobinFilm(Scene):
    def construct(self):
        data=json.loads(Path(os.environ["LEMMA_PLAN"]).read_text(encoding="utf-8"))
        self.lang=data["lang"]
        self.camera.background_color=BG
        self.fw=config.frame_width; self.fh=config.frame_height
        for i,b in enumerate(data["beats"]):
            self.clear()
            self.frames=round(b["seconds"]*config.frame_rate); self.used=0
            brand=self.fit(Text("L E M M A  /  PUTNAM 1965 B2",font_size=22,color=MINT),self.fw*.9).to_edge(UP,buff=.25)
            title=self.fit(Text(b["heading"][self.lang],font_size=38),self.fw*.88).next_to(brand,DOWN,buff=.25)
            line=Line(LEFT*self.fw*.42,RIGHT*self.fw*.42,color="#304459",stroke_width=4).to_edge(DOWN,buff=.25)
            filled=Line(line.get_start(),line.get_start()+(line.get_end()-line.get_start())*(i+1)/len(data["beats"]),color=MINT,stroke_width=4)
            self.add(brand,title,line,filled)
            obj, animations=self.board(b)
            self.fit(obj,self.fw*.88,self.fh*(.53 if data["format"]=="vertical" else .65)).move_to(UP*.18 if data["format"]=="vertical" else DOWN*.25)
            for fn,weight in animations: self.animate_for(fn,weight)
            remaining=self.frames-self.used
            if remaining>0:self.wait(remaining/config.frame_rate)
    def fit(self,m,w,h=None):
        if m.width>w:m.scale_to_fit_width(w)
        if h and m.height>h:m.scale_to_fit_height(h)
        return m
    def animate_for(self,fn,portion):
        if self.used>=self.frames:return
        n=max(1,min(self.frames-self.used,round(self.frames*portion)))
        self.play(fn(),run_time=n/config.frame_rate);self.used+=n
    def label(self,fr,en,size=26,color=MUTED):
        return Text(fr if self.lang=="fr" else en,font_size=size,color=color)
    def eq(self,s,size=48):
        return MathTex(s,font_size=size)
    def graph(self,labels,edges):
        n=len(labels);pts=[np.array([1.55*np.cos(PI/2+TAU*i/n),1.55*np.sin(PI/2+TAU*i/n),0]) for i in range(n)]
        nodes=VGroup(*[VGroup(Circle(radius=.25,color=MINT,fill_color=BG,fill_opacity=1,stroke_width=2),Text(x,font_size=22)).move_to(p) for x,p in zip(labels,pts)])
        arrows=VGroup(*[Arrow(pts[a],pts[b],buff=.32,color=GOLD,stroke_width=3,max_tip_length_to_length_ratio=.12) for a,b in edges])
        return VGroup(arrows,nodes),arrows,nodes
    def tiles(self,n,color):
        if n==0:return VGroup(MathTex("0",font_size=28,color=color))
        return VGroup(*[Square(side_length=.34,stroke_width=1.2,stroke_color=BG,fill_color=color,fill_opacity=.9).move_to([.34*j,-.34*i,0]) for i in range(n) for j in range(n)])
    def board(self,b):
        d=b["design"];q=self.eq(b["latex"])
        edges=[(0,1),(0,2),(0,3),(1,2),(2,3),(3,1)]
        if d in ("graph","scores"):
            g,ar,nd=self.graph("ABCD",edges)
            if d=="graph":
                caption=self.label("gagnant → perdant","winner → loser",24)
                obj=VGroup(g,caption,q).arrange(DOWN,buff=.32)
                return obj,[(lambda:FadeIn(nd),.08),(lambda:LaggedStart(*[Create(x) for x in ar],lag_ratio=.55),.46),(lambda:FadeIn(caption),.08),(lambda:Write(q),.11)]
            table=VGroup(self.label("Joueur     V     D","Player     W     L",24),*[VGroup(MathTex(name,font_size=32),MathTex(str(w),color=W,font_size=32),MathTex(str(l),color=L,font_size=32)).arrange(RIGHT,buff=.48) for name,w,l in zip("ABCD",[3,1,1,1],[0,2,2,2])]).arrange(DOWN,buff=.17)
            body=VGroup(g,table).arrange(RIGHT,buff=.75)
            obj=VGroup(body,q).arrange(DOWN,buff=.38)
            return obj,[(lambda:FadeIn(g),.12),(lambda:LaggedStart(*[FadeIn(x) for x in table],lag_ratio=.45),.48),(lambda:Write(q),.16)]
        if d=="squares":
            wr=VGroup(*[self.tiles(n,W) for n in [3,1,1,1]]).arrange(RIGHT,buff=.22,aligned_edge=DOWN)
            lr=VGroup(*[self.tiles(n,L) for n in [0,2,2,2]]).arrange(RIGHT,buff=.22,aligned_edge=DOWN)
            a=VGroup(self.label("Victoires","Wins",25,W),wr,MathTex("12",color=W)).arrange(DOWN,buff=.2)
            c=VGroup(self.label("Défaites","Losses",25,L),lr,MathTex("12",color=L)).arrange(DOWN,buff=.2)
            obj=VGroup(VGroup(a,c).arrange(RIGHT,buff=.8),q).arrange(DOWN,buff=.4)
            return obj,[(lambda:FadeIn(a[0]),.06),(lambda:LaggedStart(*[FadeIn(x) for x in wr],lag_ratio=.4),.18),(lambda:FadeIn(c[0]),.06),(lambda:LaggedStart(*[FadeIn(x) for x in lr],lag_ratio=.4),.18),(lambda:AnimationGroup(Write(a[2]),Write(c[2])),.13),(lambda:Write(q),.18)]
        if d=="local":
            left=Rectangle(width=3,height=.48,fill_color=W,fill_opacity=.85,stroke_width=0)
            right=Rectangle(width=1.5,height=.48,fill_color=L,fill_opacity=.85,stroke_width=0).next_to(left,RIGHT,buff=0)
            bar=VGroup(left,right)
            labels=VGroup(MathTex("W_k",color=W).next_to(left,UP),MathTex("L_k",color=L).next_to(right,UP))
            brace=Brace(bar,DOWN);total=MathTex("n-1").next_to(brace,DOWN)
            obj=VGroup(VGroup(bar,labels,brace,total),q).arrange(DOWN,buff=.55)
            return obj,[(lambda:GrowFromCenter(bar),.18),(lambda:FadeIn(labels),.12),(lambda:AnimationGroup(GrowFromCenter(brace),Write(total)),.19),(lambda:Write(q),.19)]
        if d=="area":
            big=self.tiles(3,W);small=VGroup(*[big[j] for j in [0,1,3,4]])
            strips=VGroup(*[big[j] for j in [2,5,8,6,7]])
            target=self.tiles(1,W)
            target=VGroup(*[Square(side_length=.34,fill_color=W,fill_opacity=.9,stroke_color=BG,stroke_width=1.2) for _ in range(5)]).arrange(RIGHT,buff=0)
            marker=Arrow(LEFT*.35,RIGHT*.35,color=GOLD)
            body=VGroup(big,marker,target).arrange(RIGHT,buff=.65)
            caption=self.label("Exemple : 3² − 2² = 5 × 1","Example: 3² − 2² = 5 × 1",25)
            obj=VGroup(body,caption,q).arrange(DOWN,buff=.45)
            return obj,[(lambda:FadeIn(big),.10),(lambda:small.animate.set_fill(L,opacity=.9),.12),(lambda:FadeOut(small),.13),(lambda:AnimationGroup(Create(marker),TransformFromCopy(strips,target)),.23),(lambda:FadeIn(caption),.11),(lambda:Write(q),.16)]
        if d=="balance":
            ar=Arrow(LEFT*1.4,RIGHT*1.4,color=GOLD)
            x=MathTex("+1",color=W).next_to(ar,LEFT);y=MathTex("+1",color=L).next_to(ar,RIGHT)
            body=VGroup(x,ar,y);caption=self.label("Une victoire • Une défaite","One win • One loss",28)
            obj=VGroup(body,caption,q).arrange(DOWN,buff=.45)
            return obj,[(lambda:Create(ar),.14),(lambda:AnimationGroup(Write(x),Write(y)),.2),(lambda:FadeIn(caption),.14),(lambda:Write(q),.23)]
        if d=="triples":
            g1,a1,n1=self.graph("ABC",[(0,1),(1,2),(2,0)])
            g2,a2,n2=self.graph("ABC",[(0,1),(0,2),(1,2)])
            p1=VGroup(self.label("Cycle","Cycle",25),g1,MathTex("0\\quad|\\quad0",color=MUTED)).arrange(DOWN,buff=.15)
            p2=VGroup(self.label("Hiérarchie","Hierarchy",25),g2,MathTex("1\\quad|\\quad1",color=MINT)).arrange(DOWN,buff=.15)
            obj=VGroup(VGroup(p1,p2).arrange(RIGHT,buff=.8),q).arrange(DOWN,buff=.32)
            return obj,[(lambda:FadeIn(p1[0]),.06),(lambda:AnimationGroup(FadeIn(n1),LaggedStart(*[Create(x) for x in a1],lag_ratio=.3)),.18),(lambda:FadeIn(p2[0]),.06),(lambda:AnimationGroup(FadeIn(n2),LaggedStart(*[Create(x) for x in a2],lag_ratio=.3)),.23),(lambda:AnimationGroup(Write(p1[2]),Write(p2[2])),.14),(lambda:Write(q),.16)]
        if d=="pairs":
            grid=self.tiles(3,W);diag=VGroup(*[grid[k] for k in [0,4,8]]);off=VGroup(*[grid[k] for k in [1,2,3,5,6,7]])
            caption=self.label("Diagonale : même match • Hors diagonale : deux matchs","Diagonal: same game • Off diagonal: two games",24)
            obj=VGroup(grid,caption,q).arrange(DOWN,buff=.4)
            return obj,[(lambda:FadeIn(grid),.13),(lambda:diag.animate.set_fill(GOLD,opacity=.95),.18),(lambda:off.animate.set_fill(MINT,opacity=.95),.18),(lambda:FadeIn(caption),.14),(lambda:Write(q),.15)]
        if d=="factor":
            first=self.eq(r"\sum_{k=1}^n(W_k-L_k)(W_k+L_k)")
            second=self.eq(r"W_k+L_k=n-1",42)
            obj=VGroup(first,second,q).arrange(DOWN,buff=.48)
            return obj,[(lambda:Write(first),.2),(lambda:Write(second),.17),(lambda:TransformFromCopy(first,q),.23)]
        if d=="hook":
            x=self.label("Un joueur domine. Pourtant…","One player dominates. Yet…",28)
        elif d=="limit":
            x=self.label("Les cubes ne sont pas égaux","The cubes are not equal",28,L)
        else:
            x=self.label("Contrainte locale + conservation globale","Local constraint + global conservation",26,MINT)
        obj=VGroup(x,q).arrange(DOWN,buff=.55)
        return obj,[(lambda:FadeIn(x),.16),(lambda:Write(q),.29)]
