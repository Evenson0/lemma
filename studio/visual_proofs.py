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
            q=VGroup(self.eq(r"A\subsetneq A\cup\{q\}",38,INK),self.eq(r"\#\mathcal P=\infty",57,MINT)).arrange(DOWN,buff=.25) if d=="infinity" else self.label("Spirale d'Ulam · 961 entiers","Ulam spiral · 961 integers",25)
            g=VGroup(VGroup(outline,cloud),q).arrange(DOWN,buff=.35)
            return g,[(lambda:Create(outline),.09),(lambda:LaggedStart(*[FadeIn(v,scale=.95) for v in groups],lag_ratio=.35),.54),(lambda:FadeIn(q),.17)]
        if d=="challenge":
            tokens=VGroup(*[self.eq(s,48,BLUE) for s in ["2","3","5"]]).arrange(RIGHT,buff=.65)
            box=SurroundingRectangle(tokens,buff=.33,color=BLUE,corner_radius=.12)
            target=self.eq(r"A=\{p_1,\ldots,p_r\}",45,INK)
            q=self.label("Trouver un premier absent de A","Find a prime outside A",34,GOLD)
            g=VGroup(VGroup(box,tokens),target,q).arrange(DOWN,buff=.55)
            return g,[(lambda:LaggedStart(*[FadeIn(t) for t in tokens],lag_ratio=.3),.23),(lambda:Create(box),.12),(lambda:Write(target),.20),(lambda:FadeIn(q),.20)]
        if d=="regroup":
            # Same thirty tile identities move into successive groups. One gold tile stays fixed.
            def arrangement(k):
                count=30//k
                groups=VGroup(*[VGroup(*[Square(side_length=.25,stroke_width=1.2,stroke_color=BG,fill_color=BLUE,fill_opacity=.92) for j in range(k)]).arrange(RIGHT if k==5 else DOWN,buff=.025) for i in range(count)])
                cols=3 if k==5 else 5
                groups.arrange_in_grid(rows=math.ceil(count/cols),cols=cols,buff=.18)
                return VGroup(*[t for group in groups for t in group]).move_to(ORIGIN)
            shapes=[arrangement(k) for k in (2,3,5)]
            # Reserve union of all three layouts so the moving tiles stay within safe margins.
            envelope=VGroup(*shapes)
            extra=Square(side_length=.25,fill_color=GOLD,fill_opacity=1,stroke_color=GOLD,stroke_width=1.2).next_to(envelope,RIGHT,buff=.42)
            plus=self.eq("+1",32,GOLD).next_to(extra,DOWN,buff=.16)
            header=self.eq(r"30=2\cdot3\cdot5",46,INK)
            labels=[self.eq(x,43,BLUE if i==0 else INK) for i,x in enumerate([r"30=15\cdot2",r"30=10\cdot3",r"30=6\cdot5"])]
            labelzone=VGroup(*labels).move_to(DOWN*2.0)
            # Overlay alternative labels at same anchor, never display simultaneously.
            for v in labels:v.move_to(labelzone.get_center())
            body=VGroup(envelope,extra,plus)
            conclusion=self.eq(r"31=30+1",48,GOLD)
            g=VGroup(header,body,labelzone,conclusion).arrange(DOWN,buff=.28)
            live=shapes[0]
            return g,[(lambda:Write(header),.10),(lambda:FadeIn(live),.13),(lambda:AnimationGroup(FadeIn(extra),Write(plus),Write(labels[0])),.13),(lambda:AnimationGroup(Transform(live,shapes[1]),TransformMatchingTex(labels[0],labels[1])),.17),(lambda:AnimationGroup(Transform(live,shapes[2]),TransformMatchingTex(labels[1],labels[2])),.17),(lambda:Write(conclusion),.14)]
        if d=="rulers":
            # Three equal linear scales, multiples aligned at 30, gold at 31.
            rows=[]
            for k in (2,3,5):
                axis=Line(LEFT*2.5,RIGHT*2.5,color=MUTED,stroke_width=2)
                def point(n):return axis.get_start()+(axis.get_end()-axis.get_start())*((n-20)/15)
                dots=VGroup(*[Dot(point(n),radius=.07,color=BLUE) for n in range(20,36) if n%k==0])
                m=Dot(point(30),radius=.11,color=MINT);n=Dot(point(31),radius=.11,color=GOLD)
                vals=VGroup(self.eq("30",29,MINT).next_to(m,UP,buff=.10),self.eq("31",29,GOLD).next_to(n,DOWN,buff=.10))
                label=self.eq(str(k),38,BLUE).next_to(axis,LEFT,buff=.25)
                row=VGroup(axis,dots,m,n,vals,label)
                rows.append((row,axis,dots,m,n,vals,label))
            rulers=VGroup(*[z[0] for z in rows]).arrange(DOWN,buff=.42,aligned_edge=LEFT)
            q=self.eq(r"31=kp+1\ \ (p=2,3,5)",37,GOLD)
            note=self.label("Tous les restes valent 1","Every remainder equals 1",30)
            g=VGroup(rulers,q,note).arrange(DOWN,buff=.32)
            events=[]
            for _,axis,dots,m,n,vals,label in rows:
                events.extend([(lambda axis=axis,dots=dots,label=label:AnimationGroup(Create(axis),FadeIn(dots),Write(label)),.09),(lambda m=m,n=n,vals=vals:AnimationGroup(FadeIn(m),FadeIn(n),Write(vals)),.12)])
            events.extend([(lambda:Write(q),.13),(lambda:FadeIn(note),.12)])
            return g,events
        if d=="general":
            a=self.eq(r"M=\prod_{i=1}^r p_i",46,BLUE)
            c=MathTex("N","=","M","+","1",font_size=49,color=INK);c[-1].set_color(GOLD)
            # Euclid's original length argument: a shared segment and one extra unit.
            base=Rectangle(width=3.6,height=.42,stroke_width=0,fill_color=BLUE,fill_opacity=.85)
            unit=Rectangle(width=.35,height=.42,stroke_width=0,fill_color=GOLD,fill_opacity=1).next_to(base,RIGHT,buff=.035)
            mlabel=self.eq("M",30,BLUE).next_to(base,UP,buff=.12);ulabel=self.eq("1",30,GOLD).next_to(unit,UP,buff=.12)
            bar=VGroup(base,unit,mlabel,ulabel)
            implication=self.eq(r"p_i\mid M,\ p_i\mid N\ \Rightarrow\ p_i\mid 1",36,PINK)
            q=self.eq(r"p_i\nmid N\quad (1\leq i\leq r)",45,MINT)
            g=VGroup(a,c,bar,implication,q).arrange(DOWN,buff=.32)
            return g,[(lambda:Write(a),.13),(lambda:Write(c),.13),(lambda:AnimationGroup(GrowFromCenter(base),Write(mlabel)),.13),(lambda:AnimationGroup(FadeIn(unit,shift=RIGHT*.12),Write(ulabel)),.13),(lambda:Write(implication),.20),(lambda:Write(q),.16)]
        if d=="extend":
            reason=self.eq(r"N>1\ \Rightarrow\ \exists q\ \text{prime},\ q\mid N",34,INK)
            old=self.eq(r"A=\{p_1,\ldots,p_r\}",45,BLUE)
            new=MathTex(r"A\cup\{q\}",font_size=49,color=MINT)
            why=self.eq(r"q\notin A",46,GOLD)
            arrow=Arrow(UP*.32,DOWN*.32,color=GOLD)
            g=VGroup(reason,old,why,arrow,new).arrange(DOWN,buff=.35)
            return g,[(lambda:Write(reason),.18),(lambda:Write(old),.12),(lambda:Write(why),.19),(lambda:Create(arrow),.10),(lambda:TransformFromCopy(old,new),.20)]
        if d=="composite":
            a=self.eq(r"2\cdot3\cdot5\cdot7\cdot11\cdot13+1",40)
            b1=self.eq("30031",60,INK)
            factors=VGroup(self.eq("59",54,MINT),self.eq("509",54,MINT)).arrange(RIGHT,buff=1.5)
            arrows=VGroup(*[Arrow(b1.get_bottom(),x.get_top(),buff=.13,color=BLUE) for x in factors])
            factors.next_to(b1,DOWN,buff=.9);arrows=VGroup(*[Arrow(b1.get_bottom(),x.get_top(),buff=.13,color=BLUE) for x in factors])
            a.next_to(b1,UP,buff=.5)
            note=self.label("Deux nouveaux premiers","Two new primes",30,MINT).next_to(factors,DOWN,buff=.3)
            g=VGroup(a,b1,arrows,factors,note)
            return g,[(lambda:Write(a),.16),(lambda:Write(b1),.16),(lambda:LaggedStart(*[Create(x) for x in arrows],lag_ratio=.15),.13),(lambda:FadeIn(factors),.20),(lambda:FadeIn(note),.12)]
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
                rules=VGroup(self.label("Le présentateur connaît le prix","Host knows the prize location",29),self.label("Ouvre une autre porte perdante","Always opens another losing door",29),self.label("Propose toujours de changer","Always offers a switch",29)).arrange(DOWN,buff=.16)
                g=VGroup(doors,a,q,rules).arrange(DOWN,buff=.30)
                return g,[(lambda:LaggedStart(*[FadeIn(v,shift=UP*.12) for v in doors],lag_ratio=.25),.26),(lambda:FadeIn(a),.10),(lambda:FadeIn(q),.12),(lambda:LaggedStart(*[FadeIn(v) for v in rules],lag_ratio=.32),.35)]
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
        if d=="tree":
            # A probability tree with three equiprobable car locations and both outcomes.
            root=self.label("Premier choix : 1","First choice: 1",35,BLUE)
            nodes=[]
            for i in (1,2,3):
                number=self.eq(str(i),38,GOLD)
                ring=Circle(radius=.40,color=GOLD,stroke_width=1.8).move_to(number)
                nodes.append(VGroup(ring,number))
            branches=VGroup(*nodes).arrange(RIGHT,buff=.95).next_to(root,DOWN,buff=1.0)
            lines=VGroup(*[Line(root.get_bottom(),node.get_top(),color=MUTED,stroke_width=1.6) for node in nodes])
            probs=VGroup(*[self.eq(r"\frac13",25,MUTED).move_to(line.point_from_proportion(.56)+RIGHT*.18) for line in lines])
            labels=VGroup()
            for i,node in enumerate(nodes):
                label=self.label("Rester" if i==0 else "Changer","Stay" if i==0 else "Switch",31,MINT)
                label.next_to(node,DOWN,buff=.24)
                labels.add(label)
            key=self.label("Position du prix → stratégie gagnante","Prize location → winning strategy",28)
            total=self.eq(r"P(\mathrm{switch})=\frac13+\frac13=\frac23",43,MINT)
            chart=VGroup(root,branches,lines,probs,labels)
            g=VGroup(chart,key,total).arrange(DOWN,buff=.38)
            return g,[(lambda:FadeIn(root),.09),(lambda:LaggedStart(*[Create(l) for l in lines],lag_ratio=.25),.15),(lambda:FadeIn(VGroup(branches,probs)),.15),(lambda:LaggedStart(*[FadeIn(x) for x in labels],lag_ratio=.25),.20),(lambda:FadeIn(key),.09),(lambda:Write(total),.22)]
        if d=="hundred":
            tiles=VGroup(*[RoundedRectangle(width=.28,height=.36,corner_radius=.04,stroke_width=1.2,stroke_color=BLUE if i==0 else GRID,fill_color=BLUE if i==0 else GRID,fill_opacity=.30) for i in range(100)]).arrange_in_grid(rows=10,cols=10,buff=.065)
            q=self.eq(r"\frac1{100}\quad\text{vs}\quad\frac{99}{100}",42)
            lbl=VGroup(self.label("98 portes perdantes ouvertes","98 losing doors opened",28),self.label("Le prix est uniforme au départ","Prize location is initially uniform",26)).arrange(DOWN,buff=.13)
            g=VGroup(tiles,lbl,q).arrange(DOWN,buff=.35)
            return g,[(lambda:FadeIn(tiles),.15),(lambda:LaggedStart(*[tiles[i].animate.set_opacity(.10) for i in range(1,99)],lag_ratio=.015),.42),(lambda:tiles[99].animate.set_stroke(MINT).set_fill(MINT,opacity=.5),.12),(lambda:FadeIn(lbl),.08),(lambda:Write(q),.13)]
        stay=VGroup(self.label("Rester","Stay",29,BLUE),Rectangle(width=2,height=.5,fill_color=BLUE,fill_opacity=.85,stroke_width=0),self.eq(r"\frac13",50,BLUE)).arrange(DOWN,buff=.26)
        switch=VGroup(self.label("Changer","Switch",29,MINT),Rectangle(width=4,height=.5,fill_color=MINT,fill_opacity=.85,stroke_width=0),self.eq(r"\frac23",50,MINT)).arrange(DOWN,buff=.26)
        g=VGroup(stay,switch).arrange(DOWN if self.vertical else RIGHT,buff=.65)
        return g,[(lambda:FadeIn(stay[0]),.08),(lambda:AnimationGroup(GrowFromCenter(stay[1]),Write(stay[2])),.22),(lambda:FadeIn(switch[0]),.10),(lambda:AnimationGroup(GrowFromCenter(switch[1]),Write(switch[2])),.32)]
