"""Original visual proofs for Euclid and Monty Hall, using shared cinema layout."""
import os,json,math
from pathlib import Path
from manim import *
from cinema import Cinema,FONT,INK,MUTED,MINT,GOLD,BLUE,PINK,GRID,BG

class PrimeFilm(Cinema):
    def construct(self):
        data=json.loads(Path(os.environ["LEMMA_PLAN"]).read_text())
        self.film(data,"002",self.board)
    def board(self,b):
        d=b["design"]
        if d in ("spiral","infinity"):
            side=31;limit=side*side
            prime=[True]*(limit+1);prime[0]=prime[1]=False
            for k in range(2,math.isqrt(limit)+1):
                if prime[k]:
                    for j in range(k*k,limit+1,k):prime[j]=False
            coords=[(0,0)];x=y=0;length=1;direction=0
            dirs=[(1,0),(0,1),(-1,0),(0,-1)]
            while len(coords)<limit:
                for _ in range(2):
                    dx,dy=dirs[direction%4];direction+=1
                    for _ in range(length):
                        if len(coords)>=limit:break
                        x+=dx;y+=dy;coords.append((x,y))
                length+=1
            groups=[]
            for lo,hi in ((-1,3),(3,7),(7,11),(11,15)):
                groups.append(VGroup(*[Dot([xx*.13,yy*.13,0],radius=.036,color=GOLD) for n,(xx,yy) in enumerate(coords,1) if prime[n] and lo<max(abs(xx),abs(yy))<=hi]))
            cloud=VGroup(*groups)
            outline=Square(side_length=side*.13,stroke_color=GRID,stroke_width=1.3)
            q=self.eq(r"\#\mathcal P=\infty",57,MINT) if d=="infinity" else self.label("Spirale d'Ulam · 961 entiers","Ulam spiral · 961 integers",25)
            g=VGroup(VGroup(outline,cloud),q).arrange(DOWN,buff=.35)
            return g,[(lambda:Create(outline),.09),(lambda:LaggedStart(*[FadeIn(v,scale=.95) for v in groups],lag_ratio=.35),.54),(lambda:FadeIn(q),.17)]
        if d=="sieve":
            cells=VGroup(*[VGroup(RoundedRectangle(width=.78,height=.60,corner_radius=.08,stroke_color=GRID,fill_color=GRID,fill_opacity=.28),Text(str(n),font=FONT,font_size=27,color=INK)) for n in range(1,31)]).arrange_in_grid(rows=6 if self.vertical else 5,cols=5 if self.vertical else 6,buff=.12)
            primes=[2,3,5,7,11,13,17,19,23,29]
            q=self.label("Ératosthène · crible jusqu'à 30","Eratosthenes · sieve to 30",26)
            g=VGroup(cells,q).arrange(DOWN,buff=.35)
            remove=[1]+[n for n in range(2,31) if n not in primes]
            return g,[(lambda:FadeIn(cells),.15),(lambda:LaggedStart(*[cells[n-1].animate.set_opacity(.13) for n in remove],lag_ratio=.08),.38),(lambda:AnimationGroup(*[cells[n-1][0].animate.set_stroke(MINT).set_fill(MINT,opacity=.16) for n in primes]),.18),(lambda:FadeIn(q),.12)]
        if d=="list":
            tokens=VGroup(*[self.eq(s,42) for s in ["p_1","p_2",r"\cdots","p_r"]]).arrange(RIGHT,buff=.42)
            box=SurroundingRectangle(tokens,buff=.3,color=BLUE,corner_radius=.12)
            q=self.label("Supposons la liste complète","Assume the list is complete",30)
            g=VGroup(VGroup(box,tokens),q).arrange(DOWN,buff=.5)
            return g,[(lambda:LaggedStart(*[FadeIn(t,shift=UP*.1) for t in tokens],lag_ratio=.25),.3),(lambda:Create(box),.17),(lambda:FadeIn(q),.18)]
        if d=="blocks":
            panels=[];events=[]
            for cols in (2,3,5):
                if self.vertical:
                    group_count=30//cols
                    tiles=VGroup(*[VGroup(*[Square(side_length=.20,stroke_width=.8,stroke_color=BG,fill_color=BLUE,fill_opacity=.85) for _ in range(cols)]).arrange(DOWN,buff=0) for _ in range(group_count)])
                    tiles.arrange_in_grid(rows=math.ceil(group_count/5),cols=min(5,group_count),buff=.10)
                else:
                    tiles=VGroup(*[Square(side_length=.20,stroke_width=.8,stroke_color=BG,fill_color=BLUE,fill_opacity=.82) for _ in range(30)]).arrange_in_grid(rows=30//cols,cols=cols,buff=0)
                extra=Square(side_length=.20,stroke_width=1,stroke_color=GOLD,fill_color=GOLD,fill_opacity=1).next_to(tiles,RIGHT,buff=.18)
                head=self.eq(str(cols),32,MINT); rem=self.eq("+1",28,GOLD)
                panel=VGroup(head,VGroup(tiles,extra),rem).arrange(RIGHT if self.vertical else DOWN,buff=.27)
                panels.append((panel,head,tiles,extra,rem))
            body=VGroup(*[x[0] for x in panels]).arrange(DOWN if self.vertical else RIGHT,buff=.35 if self.vertical else .55)
            q=self.eq(r"2\cdot3\cdot5+1=31",42)
            g=VGroup(body,q).arrange(DOWN,buff=.4)
            for panel,h,t,e,r in panels:
                events.extend([(lambda h=h,t=t:FadeIn(VGroup(h,t)),.12),(lambda e=e,r=r:AnimationGroup(FadeIn(e,shift=RIGHT*.12),Write(r)),.10)])
            events.insert(0,(lambda:Write(q),.12))
            return g,events
        if d=="general":
            a=MathTex("M","=",r"p_1p_2\cdots p_r",font_size=44,color=BLUE)
            c=MathTex("N","=","M","+","1",font_size=46,color=INK);c[-1].set_color(GOLD)
            relation=self.eq(r"p_i\mid M",40,BLUE)
            diff=MathTex("N","-","M","=","1",font_size=45,color=INK);diff[-1].set_color(GOLD)
            q=self.eq(r"p_i\nmid N\quad(1\le i\le r)",41,MINT)
            g=VGroup(a,c,relation,diff,q).arrange(DOWN,buff=.31)
            return g,[(lambda:Write(a),.15),(lambda:Write(c),.14),(lambda:Write(relation),.14),(lambda:TransformMatchingTex(c.copy(),diff),.22),(lambda:Write(q),.18)]
        if d=="composite":
            a=self.eq(r"2\cdot3\cdot5\cdot7\cdot11\cdot13+1",40)
            b1=self.eq("30031",60,INK)
            factors=VGroup(self.eq("59",54,MINT),self.eq("509",54,MINT)).arrange(RIGHT,buff=1.5)
            arrows=VGroup(*[Arrow(b1.get_bottom(),x.get_top(),buff=.13,color=BLUE) for x in factors])
            factors.next_to(b1,DOWN,buff=.9);arrows=VGroup(*[Arrow(b1.get_bottom(),x.get_top(),buff=.13,color=BLUE) for x in factors])
            a.next_to(b1,UP,buff=.5)
            g=VGroup(a,b1,arrows,factors)
            return g,[(lambda:Write(a),.18),(lambda:Write(b1),.17),(lambda:LaggedStart(*[Create(x) for x in arrows],lag_ratio=.15),.15),(lambda:FadeIn(factors),.23)]
        a=self.eq(r"N>1\ \Longrightarrow\ \exists q\ \text{prime}:q\mid N",35,INK)
        b1=self.eq(r"q\notin\{p_1,\ldots,p_r\}",43,MINT)
        q=self.label("Une infinité de\nnombres premiers","Infinitely many\nprimes",42,GOLD) if self.vertical else self.label("Une infinité de nombres premiers","Infinitely many primes",35,GOLD)
        g=VGroup(a,b1,q).arrange(DOWN,buff=.6)
        return g,[(lambda:Write(a),.22),(lambda:Write(b1),.22),(lambda:FadeIn(q,shift=UP*.1),.23)]

class MontyFilm(Cinema):
    def construct(self):
        data=json.loads(Path(os.environ["LEMMA_PLAN"]).read_text())
        self.film(data,"003",self.board)
    def door(self,n,state="closed",chosen=False,small=False):
        col=MINT if state=="prize" else MUTED if state=="loss" else BLUE if chosen else GRID
        shell=RoundedRectangle(width=1.20,height=1.85,corner_radius=.10,stroke_width=3 if chosen else 1.8,stroke_color=col,fill_color=col,fill_opacity=.13)
        number=Text(str(n),font=FONT,font_size=31,color=INK).move_to(shell.get_top()+DOWN*.32)
        if state=="closed":
            symbol=Dot(shell.get_right()+LEFT*.23,radius=.065,color=GOLD)
        elif state=="prize":
            symbol=VGroup(RoundedRectangle(width=.66,height=.25,corner_radius=.05,fill_color=MINT,fill_opacity=1,stroke_width=0),Polygon([-.21,.13,0],[-.10,.33,0],[.15,.33,0],[.28,.13,0],fill_color=MINT,fill_opacity=1,stroke_width=0),Dot(LEFT*.19+DOWN*.14,radius=.075,color=BG),Dot(RIGHT*.19+DOWN*.14,radius=.075,color=BG)).move_to(shell.get_center()+DOWN*.18)
        else:
            symbol=VGroup(Line(UL*.18,DR*.18,stroke_width=4,color=PINK),Line(UR*.18,DL*.18,stroke_width=4,color=PINK)).move_to(shell.get_center()+DOWN*.18)
        return VGroup(shell,number,symbol)
    def board(self,b):
        d=b["design"]
        if d in ("doors","mass"):
            doors=VGroup(*[self.door(i,chosen=i==1) for i in (1,2,3)]).arrange(RIGHT,buff=.40)
            if d=="doors":
                a=self.label("Une voiture · deux chèvres","One car · two goats",30)
                q=self.label("Choix initial : porte 1","Initial choice: door 1",28,BLUE)
                g=VGroup(doors,a,q).arrange(DOWN,buff=.45)
                return g,[(lambda:LaggedStart(*[FadeIn(v,shift=UP*.12) for v in doors],lag_ratio=.25),.35),(lambda:FadeIn(a),.15),(lambda:FadeIn(q),.18)]
            l=Brace(doors[0],DOWN);r=Brace(VGroup(doors[1],doors[2]),DOWN)
            probs=VGroup(self.eq(r"\frac13",44,BLUE).next_to(l,DOWN,buff=.14),self.eq(r"\frac23",44,GOLD).next_to(r,DOWN,buff=.14))
            g=VGroup(doors,l,r,probs)
            return g,[(lambda:FadeIn(doors),.14),(lambda:AnimationGroup(GrowFromCenter(l),GrowFromCenter(r)),.20),(lambda:Write(probs),.25)]
        if d=="cases":
            rows=[]
            for car in (1,2,3):
                opened=3 if car==2 else 2
                ds=VGroup(*[self.door(j,"prize" if j==car else "loss" if j==opened else "closed",chosen=j==1) for j in (1,2,3)]).arrange(RIGHT,buff=.16).scale(.52)
                weight=self.eq(r"\frac13",28,MUTED)
                result=self.label("Perd" if car==1 else "Gagne","Loses" if car==1 else "Wins",26,PINK if car==1 else MINT)
                rows.append(VGroup(weight,ds,result).arrange(RIGHT,buff=.32))
            stack=VGroup(*rows).arrange(DOWN,buff=.30,aligned_edge=LEFT)
            title=self.label("Si on change de porte","If we switch doors",27)
            g=VGroup(title,stack).arrange(DOWN,buff=.32)
            return g,[(lambda:FadeIn(title),.08),(lambda:LaggedStart(*[FadeIn(x,shift=RIGHT*.1) for x in rows],lag_ratio=.45),.65)]
        if d=="hundred":
            tiles=VGroup(*[RoundedRectangle(width=.28,height=.36,corner_radius=.04,stroke_width=1.2,stroke_color=BLUE if i==0 else GRID,fill_color=BLUE if i==0 else GRID,fill_opacity=.30) for i in range(100)]).arrange_in_grid(rows=10,cols=10,buff=.065)
            q=self.eq(r"\frac1{100}\quad\text{vs}\quad\frac{99}{100}",42)
            lbl=self.label("98 portes ouvertes","98 doors revealed",27)
            g=VGroup(tiles,lbl,q).arrange(DOWN,buff=.35)
            return g,[(lambda:FadeIn(tiles),.15),(lambda:LaggedStart(*[tiles[i].animate.set_opacity(.10) for i in range(1,99)],lag_ratio=.015),.42),(lambda:tiles[99].animate.set_stroke(MINT).set_fill(MINT,opacity=.5),.12),(lambda:FadeIn(lbl),.08),(lambda:Write(q),.13)]
        stay=VGroup(self.label("Rester","Stay",29,BLUE),Rectangle(width=2,height=.5,fill_color=BLUE,fill_opacity=.85,stroke_width=0),self.eq(r"\frac13",50,BLUE)).arrange(DOWN,buff=.26)
        switch=VGroup(self.label("Changer","Switch",29,MINT),Rectangle(width=4,height=.5,fill_color=MINT,fill_opacity=.85,stroke_width=0),self.eq(r"\frac23",50,MINT)).arrange(DOWN,buff=.26)
        g=VGroup(stay,switch).arrange(DOWN if self.vertical else RIGHT,buff=.65)
        return g,[(lambda:FadeIn(stay[0]),.08),(lambda:AnimationGroup(GrowFromCenter(stay[1]),Write(stay[2])),.22),(lambda:FadeIn(switch[0]),.10),(lambda:AnimationGroup(GrowFromCenter(switch[1]),Write(switch[2])),.32)]
