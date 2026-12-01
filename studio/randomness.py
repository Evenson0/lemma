"""Original visual essay: same fair walks, different scales; no subtitles."""
import json, os, math
from pathlib import Path
import numpy as np
from manim import *

BG="#0B1020"; MINT="#70DFC1"; BLUE="#4CC9F0"; GOLD="#F9C74F"; PINK="#FF8291"; MUTED="#A8B8CC"; GRID="#25374A"
class RandomnessFilm(Scene):
    def construct(self):
        data=json.loads(Path(os.environ["LEMMA_PLAN"]).read_text(encoding="utf-8"))
        self.lang=data["lang"];self.vertical=data["format"]=="vertical"
        self.camera.background_color=BG
        self.fw=config.frame_width;self.fh=config.frame_height
        rng=np.random.default_rng(20261130)
        self.walks=np.column_stack([np.zeros(40,dtype=int),np.cumsum(rng.choice([-1,1],size=(40,400)),axis=1)])
        for i,b in enumerate(data["beats"]):
            self.clear();self.total=round(b["seconds"]*config.frame_rate);self.used=0
            brand=self.fit(Text("L E M M A   /   0 0 4",font_size=25,color=MINT),self.fw*.87).to_edge(UP,buff=.36)
            title=self.fit(Text(b["heading"][self.lang],font_size=42,color=WHITE),self.fw*.89).next_to(brand,DOWN,buff=.3)
            rail=Line(LEFT*self.fw*.42,RIGHT*self.fw*.42,stroke_width=3,color=GRID).to_edge(DOWN,buff=.4)
            progress=Line(rail.get_start(),rail.get_start()+(rail.get_end()-rail.get_start())*(i+1)/len(data["beats"]),stroke_width=3,color=MINT)
            self.add(brand,title,rail,progress)
            group,events=self.board(b["design"])
            self.fit(group,self.fw*.90,self.fh*(.66 if not self.vertical else .69)).move_to(DOWN*.15)
            for fn,weight in events:self.step(fn,weight)
            left=self.total-self.used
            if left>0:self.wait(left/config.frame_rate)
    def fit(self,m,w,h=None):
        if m.width>w:m.scale_to_fit_width(w)
        if h is not None and m.height>h:m.scale_to_fit_height(h)
        return m
    def step(self,fn,weight):
        if self.used>=self.total:return
        n=max(1,min(self.total-self.used,round(weight*self.total)))
        self.play(fn(),run_time=n/config.frame_rate);self.used+=n
    def label(self,fr,en,size=27,color=MUTED):
        return Text(fr if self.lang=="fr" else en,font_size=size,color=color)
    def eq(self,tex,size=46,color=GOLD):
        return MathTex(tex,font_size=size,color=color)
    def axes(self,xr,yr,xl,yl,wide=8,high=3.5):
        a=Axes(x_range=xr,y_range=yr,x_length=wide,y_length=high,tips=False,axis_config={"color":MUTED,"stroke_width":1.5,"include_numbers":True,"font_size":22})
        labels=VGroup(MathTex(xl,font_size=25,color=MUTED).next_to(a.x_axis,RIGHT,buff=.12),MathTex(yl,font_size=25,color=MUTED).next_to(a.y_axis,UP,buff=.12))
        return a,VGroup(a,labels)
    def path(self,a,x,y,color=BLUE,opacity=1,width=2):
        m=VMobject(stroke_color=color,stroke_opacity=opacity,stroke_width=width)
        m.set_points_as_corners([a.c2p(float(i),float(j)) for i,j in zip(x,y)])
        return m
    def paths(self,a,count=25,relative=False):
        n=np.arange(1,401)
        return VGroup(*[self.path(a,n,self.walks[k,1:]/n if relative else self.walks[k,1:],BLUE if k else GOLD,.22 if k else 1,1.3 if k else 3) for k in range(count)])
    def panel_walk(self,relative=False,wide=8,high=3.5):
        a,axes=self.axes([0,400,100],[-1,1,.5] if relative else [-80,80,40],"n",r"S_n/n" if relative else r"S_n",wide,high)
        traces=self.paths(a,relative=relative)
        return VGroup(axes,traces),axes,traces
    def hist(self,n,wide=7.8,high=3.3):
        a,axes=self.axes([-4,4,2],[0,.5,.25],"z",r"f",wide,high)
        bars=VGroup()
        delta=2/math.sqrt(n)
        for k in range(n+1):
            x=(2*k-n)/math.sqrt(n)
            if abs(x)>4:continue
            y=math.comb(n,k)*2.0**(-n)/delta
            lo=max(-4,x-delta/2);hi=min(4,x+delta/2)
            poly=Polygon(a.c2p(lo,0),a.c2p(hi,0),a.c2p(hi,y),a.c2p(lo,y),stroke_color=BG,stroke_width=.6,fill_color=BLUE,fill_opacity=.68)
            bars.add(poly)
        curve=self.path(a,np.linspace(-4,4,161),np.exp(-np.linspace(-4,4,161)**2/2)/math.sqrt(2*math.pi),GOLD,1,3)
        return VGroup(axes,bars,curve),axes,bars,curve
    def board(self,d):
        if d=="walk":
            a,axes=self.axes([0,60,20],[-20,20,10],"n","S_n")
            trace=self.path(a,np.arange(61),self.walks[0,:61],GOLD,1,3.5)
            coin=VGroup(*[VGroup(Circle(radius=.43,stroke_color=c,fill_color=c,fill_opacity=.15),MathTex(t,color=c,font_size=36)) for t,c in [("+1",MINT),("-1",PINK)]]).arrange(RIGHT,buff=.55)
            q=self.eq(r"\mathbb P(X_i=+1)=\mathbb P(X_i=-1)=1/2",36)
            g=VGroup(coin,VGroup(axes,trace),q).arrange(DOWN,buff=.35)
            return g,[(lambda:FadeIn(coin),.1),(lambda:FadeIn(axes),.1),(lambda:Create(trace),.55),(lambda:Write(q),.15)]
        if d in ("ensemble","diffusion"):
            panel,axes,traces=self.panel_walk()
            a=axes[0];n=np.arange(401)
            bands=VGroup(self.path(a,n,2*np.sqrt(n),MINT,.85,2),self.path(a,n,-2*np.sqrt(n),MINT,.85,2))
            q=self.eq(r"S_n=\sum_{i=1}^nX_i" if d=="ensemble" else r"\operatorname{Var}(S_n)=n,\quad \sigma(S_n)=\sqrt n",39)
            if d=="ensemble":
                g=VGroup(panel,q).arrange(DOWN,buff=.5)
                return g,[(lambda:FadeIn(axes),.1),(lambda:Create(traces[0]),.22),(lambda:LaggedStart(*[Create(t) for t in traces[1:]],lag_ratio=.06),.48),(lambda:Write(q),.12)]
            caption=self.label("Repères : ±2√n (pas des frontières)","Guides: ±2√n (not boundaries)",24)
            g=VGroup(VGroup(panel,bands),caption,q).arrange(DOWN,buff=.33)
            return g,[(lambda:FadeIn(panel),.12),(lambda:Create(bands),.28),(lambda:FadeIn(caption),.12),(lambda:Write(q),.30)]
        if d=="relative":
            p1,a1,t1=self.panel_walk(wide=6,high=3)
            p2,a2,t2=self.panel_walk(True,wide=6,high=3)
            x=VGroup(self.label("Écart absolu","Absolute difference",27),p1).arrange(DOWN,buff=.2)
            y=VGroup(self.label("Écart relatif","Relative difference",27),p2).arrange(DOWN,buff=.2)
            panels=VGroup(x,y).arrange(DOWN if self.vertical else RIGHT,buff=.6)
            q=self.eq(r"S_n\quad\longrightarrow\quad S_n/n",40)
            g=VGroup(panels,q).arrange(DOWN,buff=.4)
            return g,[(lambda:FadeIn(VGroup(x[0],a1)),.1),(lambda:LaggedStart(*[Create(t) for t in t1],lag_ratio=.04),.23),(lambda:FadeIn(VGroup(y[0],a2)),.1),(lambda:LaggedStart(*[Create(t) for t in t2],lag_ratio=.04),.30),(lambda:Write(q),.15)]
        if d=="lln":
            a,axes=self.axes([0,400,100],[-1,1,.5],"n",r"S_n/n")
            n=np.arange(1,401)
            traces=self.paths(a,relative=True)
            upper=self.path(a,n,np.minimum(1,2/np.sqrt(n)),MINT,1,2)
            lower=self.path(a,n,-np.minimum(1,2/np.sqrt(n)),MINT,1,2)
            eqs=VGroup(self.eq(r"\operatorname{Var}(S_n/n)=\frac{n}{n^2}=\frac1n",36),self.eq(r"\mathbb P(|S_n/n|\geq\varepsilon)\leq\frac{1}{n\varepsilon^2}\to0",35)).arrange(DOWN,buff=.3)
            g=VGroup(VGroup(axes,traces,upper,lower),eqs).arrange(DOWN,buff=.35)
            return g,[(lambda:FadeIn(VGroup(axes,traces)),.13),(lambda:Create(VGroup(upper,lower)),.16),(lambda:Write(eqs[0]),.25),(lambda:Write(eqs[1]),.30)]
        if d=="binomial":
            a,axes=self.axes([0,6,2],[-6,6,2],"n","S_n",7,3.8)
            paths=VGroup()
            import itertools
            for seq in itertools.product((-1,1),repeat=6):
                paths.add(self.path(a,np.arange(7),np.r_[0,np.cumsum(seq)],BLUE,.12,1.2))
            counts=VGroup(*[self.eq(str(math.comb(6,k)),28,MINT).next_to(a.c2p(6,2*k-6),RIGHT,buff=.18) for k in range(7)])
            q=self.eq(r"2^{-n}\binom nk",42)
            g=VGroup(VGroup(axes,paths,counts),q).arrange(DOWN,buff=.45)
            return g,[(lambda:FadeIn(axes),.08),(lambda:LaggedStart(*[Create(t) for t in paths],lag_ratio=.025),.48),(lambda:FadeIn(counts),.15),(lambda:Write(q),.13)]
        if d=="normal":
            panels=[];events=[]
            for n in (6,24,96):
                h,a,b,c=self.hist(n,wide=5.1,high=2.7)
                panel=VGroup(self.eq(f"n={n}",28,MINT),h).arrange(DOWN,buff=.14)
                panels.append((panel,a,b,c))
            body=VGroup(*[x[0] for x in panels]).arrange(DOWN if self.vertical else RIGHT,buff=.32)
            q=self.eq(r"S_n/\sqrt n\xrightarrow{\ d\ }\mathcal N(0,1)",39)
            g=VGroup(body,q).arrange(DOWN,buff=.4)
            for panel,a,b,c in panels:
                events.extend([(lambda panel=panel,a=a:FadeIn(VGroup(panel[0],a)),.06),(lambda b=b:LaggedStart(*[FadeIn(v) for v in b],lag_ratio=.025),.10),(lambda c=c:Create(c),.06)])
            events.append((lambda:Write(q),.22))
            return g,events
        if d=="dimension":
            rng=np.random.default_rng(427)
            def trace(d):
                steps=np.zeros((850,d));idx=rng.integers(0,d,850);steps[np.arange(850),idx]=rng.choice([-1,1],850)
                pos=np.vstack([np.zeros(d),steps.cumsum(axis=0)])
                if d==3:xy=pos[:,:2]+pos[:,2:3]*np.array([.42,.31])
                else:xy=pos
                scale=2.1/max(1,np.abs(xy).max())
                line=VMobject(stroke_color=BLUE if d==2 else GOLD,stroke_width=1.8)
                line.set_points_as_corners([np.array([x*scale,y*scale,0]) for x,y in xy])
                origin=Dot(ORIGIN,color=MINT,radius=.065)
                return VGroup(line,origin)
            a=trace(2);b=trace(3)
            p=VGroup(self.label("Grille 2D","2D lattice",27),a,self.label("Retour presque sûr","Almost-sure return",22,MINT)).arrange(DOWN,buff=.25)
            q=VGroup(self.label("Réseau 3D (projection)","3D lattice (projection)",27),b,self.label("Non-retour possible","Non-return possible",22,GOLD)).arrange(DOWN,buff=.25)
            body=VGroup(p,q).arrange(DOWN if self.vertical else RIGHT,buff=.7)
            note=self.label("Théorème de Pólya · traces finies","Pólya's theorem · finite traces",24)
            g=VGroup(body,note).arrange(DOWN,buff=.4)
            return g,[(lambda:FadeIn(VGroup(p[0],q[0],a[1],b[1])),.1),(lambda:AnimationGroup(Create(a[0]),Create(b[0])),.47),(lambda:FadeIn(VGroup(p[2],q[2],note)),.25)]
        # Closing contrast: one family of walks, two scaling laws.
        p,a,t=self.panel_walk(True,wide=7,high=3)
        q=self.eq(r"S_n/n\to0",46);r=self.eq(r"S_n/\sqrt n\Rightarrow\mathcal N(0,1)",42)
        text=self.label("Deux échelles, deux lois","Two scales, two laws",28,MINT)
        g=VGroup(p,q,r,text).arrange(DOWN,buff=.32)
        return g,[(lambda:FadeIn(a),.08),(lambda:LaggedStart(*[Create(v) for v in t],lag_ratio=.035),.33),(lambda:Write(q),.15),(lambda:Write(r),.17),(lambda:FadeIn(text),.15)]
