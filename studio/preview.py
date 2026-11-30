"""Lightweight animated preview renderer; no LaTeX or Manim needed."""
from pathlib import Path
import math, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont

def render(beats,lang,out,width,height,fps):
    ff=shutil.which("ffmpeg")
    result=out/"preview-visuals.mp4"
    cmd=[ff,"-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{width}x{height}","-r",str(fps),"-i","-","-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p",str(result)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        s=min(width,height)/540
        def font(size):
            for name in ("DejaVuSans.ttf","arial.ttf"):
                try:return ImageFont.truetype(name,max(12,round(size*s)))
                except OSError:pass
            raise RuntimeError("Install DejaVu Sans or Arial")
        def center(d,text,y,size,color):
            f=font(size)
            while d.multiline_textbbox((0,0),text,font=f,spacing=12)[2]>width*.86 and size>12:
                size-=2;f=font(size)
            d.multiline_text((width/2,y),text,font=f,fill=color,anchor="mm",align="center",spacing=12)
        for i,b in enumerate(beats):
            frames=round(b["seconds"]*fps)
            for k in range(frames):
                im=Image.new("RGB",(width,height),"#0B1020");d=ImageDraw.Draw(im)
                center(d,"L E M M A",height*.09,19,"#70DFC1")
                center(d,b["heading"][lang],height*.22,34,"#F1F5FA")
                f=min(1,(k+1)/(fps*.45));cy=height*.51+12*(1-f)
                if b["visual"]=="tournament":
                    points=[(width*.5,cy-height*.15),(width*.34,cy+height*.13),(width*.66,cy+height*.13)]
                    for x,y in [(0,1),(1,2),(2,0)]:
                        d.line([points[x],points[y]],fill="#4CC9F0",width=max(2,round(3*s)))
                    for x,y in points:
                        rad=round(17*s);d.ellipse((x-rad,y-rad,x+rad,y+rad),fill="#70DFC1")
                else:
                    center(d,b["formula"][lang],cy,37,"#F9C74F")
                d.rounded_rectangle((width*.1,height*.84,width*.9,height*.85),radius=3,fill="#314057")
                progress=(i+k/max(1,frames-1))/len(beats)
                d.rounded_rectangle((width*.1,height*.84,width*(.1+.8*progress),height*.85),radius=3,fill="#70DFC1")
                center(d,f"{i+1:02d} / {len(beats):02d}",height*.91,16,"#A8B8CC")
                proc.stdin.write(im.tobytes())
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError("FFmpeg render failed")
    except BaseException:
        proc.kill();proc.wait();raise
    return result
