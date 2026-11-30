"""Original classical-style instrumental score. No third-party recording or melody."""
import math
from pathlib import Path
import numpy as np
import soundfile as sf

def compose(path, seconds):
    sr=48000
    beat=60/84
    total=round(sr*seconds)
    audio=np.zeros(total,dtype=np.float32)
    # Original progression and voicing: A minor, F major, C major, G major,
    # D minor, A minor/E, E major, A minor; sparse chamber-piano arpeggios.
    chords=[(45,52,57,60,64),(41,48,53,57,60),(48,55,60,64,67),(43,50,55,59,62),
            (50,57,62,65,69),(40,52,57,60,64),(40,47,52,56,59),(45,52,57,60,64)]
    def tone(note,start,length,gain,kind):
        a=round(start*sr);n=min(round(length*sr),total-a)
        if n<=0:return
        t=np.arange(n,dtype=np.float64)/sr;f=440*2**((note-69)/12)
        if kind=="piano":
            env=np.minimum(t/.012,1)*np.exp(-t*2.5)*np.minimum((length-t)/.14,1).clip(0,1)
            s=sum(v*np.sin(2*np.pi*f*h*t) for h,v in [(1,.70),(2,.18),(3,.08),(4,.025)])
        else:
            env=np.minimum(t/.40,1)*np.minimum((length-t)/.55,1).clip(0,1)
            s=.8*np.sin(2*np.pi*f*t+.12*np.sin(2*np.pi*4.5*t))+.12*np.sin(4*np.pi*f*t)
        audio[a:a+n]+=np.asarray(gain*env*s,dtype=np.float32)
    bars=math.ceil(seconds/(4*beat))
    pattern=[0,2,3,4,1,3,4,2]
    for b in range(bars):
        c=chords[b%len(chords)];start=b*4*beat
        tone(c[0],start,4*beat,.12,"strings")
        tone(c[2]-12,start,4*beat,.065,"strings")
        for i,k in enumerate(pattern):
            tone(c[k],start+i*beat/2,beat*1.65,.15 if i%4==0 else .095,"piano")
    peak=max(float(np.max(np.abs(audio))),1e-7)
    audio*=.28/peak
    # gentle fade in/out; keep track independent of video narration
    n=min(round(sr*1.2),total//2)
    if n:
        audio[:n]*=np.linspace(0,1,n);audio[-n:]*=np.linspace(1,0,n)
    sf.write(str(path),audio,sr,subtype="PCM_16")
