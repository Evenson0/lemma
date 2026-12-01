"""Lemma Studio: render one bilingual episode to clean MP4 audio variants + film text."""
from __future__ import annotations
import argparse, json, math, os, shutil, subprocess, sys, wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EPISODES = ROOT / "studio" / "episodes"

def run(*args, **kwargs):
    subprocess.run([str(x) for x in args], check=True, **kwargs)

def require(name):
    result = shutil.which(name)
    if not result:
        raise SystemExit(f"Missing executable: {name}. See studio/INSTALL.md")
    return result

def load_episode(slug):
    if not slug or any(c not in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in slug):
        raise ValueError("Invalid episode ID")
    ep = json.loads((EPISODES / f"{slug}.json").read_text(encoding="utf-8"))
    if ep["id"] != slug or not ep["beats"]:
        raise ValueError("Invalid episode")
    for sequence in ("beats", "instagram_beats"):
        beats = ep.get(sequence, ep["beats"])
        if not isinstance(beats, list) or not beats:
            raise ValueError(f"{slug}/{sequence}: expected a nonempty scene list")
        seen = set()
        for b in beats:
            ident = b.get("id")
            if not isinstance(ident, str) or not ident.isdigit() or ident in seen:
                raise ValueError(f"{slug}/{sequence}: duplicate or invalid beat ID {ident!r}")
            seen.add(ident)
            for k in ("heading", "formula", "narration"):
                for lang in ("fr", "en"):
                    if not isinstance(b[k][lang], str) or not b[k][lang].strip():
                        raise ValueError(f"{slug}/{sequence}/{ident}: missing {k} ({lang})")
    return ep

def duration(path):
    result = subprocess.check_output([require("ffprobe"), "-v", "error", "-show_entries",
        "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)], text=True)
    seconds = float(result.strip())
    if not math.isfinite(seconds) or seconds <= 0:
        raise ValueError("Invalid audio duration")
    return seconds

def stamp(seconds):
    ms = round(seconds * 1000)
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def make_voice(text,lang,target,pipeline):
    import numpy as np
    import soundfile as sf
    model={"fr":"ff_siwis","en":"am_michael"}[lang]
    parts=[]
    for _,_,audio in pipeline(text,voice=model,speed=0.97,split_pattern=r"\n+"):
        if audio is not None:
            parts.append(np.asarray(audio,dtype=np.float32))
    if not parts:raise RuntimeError("Empty neural narration")
    raw=target.with_suffix(".raw.wav")
    sf.write(str(raw),np.concatenate(parts),24000)
    run(require("ffmpeg"),"-y","-v","error","-i",raw,"-ar","48000","-ac","1","-c:a","pcm_s16le",target)
    raw.unlink()
    return duration(target)

def build(args):
    ep = load_episode(args.episode)
    ff = require("ffmpeg")
    require("ffprobe")
    out = ROOT / "build" / "studio" / ep["id"] / args.lang / args.format / args.quality
    out.mkdir(parents=True, exist_ok=True)
    width, height = (1920,1080) if args.quality=="final" else (960,540)
    if args.format == "vertical":
        width, height = height, width
    fps=30
    frame_w,frame_h=(8.0,8.0*16/9) if args.format=="vertical" else (8.0*16/9,8.0)
    scene_file, scene_class = {"round_robin":("round_robin.py","RoundRobinFilm"),"randomness":("randomness.py","RandomnessFilm"),"primes":("visual_proofs.py","PrimeFilm"),"monty":("visual_proofs.py","MontyFilm"),"positivity":("positivity.py","PositivityFilm")}.get(ep.get("renderer"),("scene.py","LemmaEpisode"))
    plan=[]; offset=0.0
    horizontal=args.format=="horizontal"
    portrait_audio=ep.get("instagram_audio","silent")
    if portrait_audio not in {"silent","music","voice_and_music"}:raise ValueError("Invalid Instagram audio policy")
    narrated=horizontal or portrait_audio=="voice_and_music"
    has_music=horizontal or portrait_audio!="silent"
    if narrated:
        from kokoro import KPipeline
        pipeline=KPipeline(lang_code={"fr":"f","en":"a"}[args.lang],repo_id="hexgrad/Kokoro-82M",device="cpu")
    beats=ep.get("instagram_beats",ep["beats"]) if not horizontal else ep["beats"]
    wavs=[]
    for b in beats:
        if narrated:
            speech=out/(b["id"]+".wav")
            spoken=make_voice(b["narration"][args.lang],args.lang,speech,pipeline)
            seconds=math.ceil(max(4.5,spoken+0.9)*fps)/fps
            padded=out/(b["id"]+"-padded.wav")
            run(ff,"-y","-v","error","-i",speech,"-af","adelay=250:all=1,apad","-t",f"{seconds:.6f}","-ar","48000","-ac","1","-c:a","pcm_s16le",padded)
            wavs.append(padded)
        else:
            seconds=math.ceil(max(4.0,float(b.get("silent_seconds",min(9.0,len(b["narration"][args.lang].split())/3+0.5))))*fps)/fps
        plan.append(dict(b,seconds=seconds))
        offset+=seconds
    planpath=out/"render-plan.json"
    planpath.write_text(json.dumps({"beats":plan,"lang":args.lang,"title":ep["title"][args.lang],"format":args.format},ensure_ascii=False),encoding="utf-8")
    env=dict(os.environ,LEMMA_PLAN=str(planpath.resolve()),LEMMA_LAYOUT=str((out/"layout.json").resolve()),PYTHONPATH=str(ROOT/"studio")+os.pathsep+os.environ.get("PYTHONPATH",""))
    if args.renderer=="manim":
        config_path=out/"manim-render.cfg"
        config_path.write_text(f"[CLI]\npixel_width = {width}\npixel_height = {height}\nframe_width = {frame_w:.12f}\nframe_height = {frame_h:.12f}\nframe_rate = {fps}\n",encoding="utf-8")
        run(sys.executable,"-m","manim","--renderer","cairo","--format","mp4",
            "--config_file",str(config_path.resolve()),"-r",f"{width},{height}","--fps",str(fps),"--disable_caching",
            "--media_dir",str(out/"media"),"-o","lemma-visuals",str(ROOT/"studio"/scene_file),scene_class,env=env,cwd=ROOT)
        matches=list((out/"media").rglob("lemma-visuals.mp4"))
        if len(matches)!=1:
            raise SystemExit("Expected exactly one Manim video")
        visuals=matches[0]
        if ep.get("renderer") in {"round_robin","randomness","primes","monty","positivity"} and not (out/"layout.json").is_file():raise RuntimeError("Layout checks did not complete")
    else:
        from preview import render
        visuals=render(plan,args.lang,out,width,height,fps)
    final=out/"episode.mp4"
    if has_music:
        music=ROOT/"build"/"music"/"bach-bwv846.ogg"
        if not music.is_file():raise SystemExit("Missing classical recording; use GitHub Actions.")
        fade=max(0,offset-2)
        filters=f"loudnorm=I=-20:TP=-2:LRA=9,afade=t=in:st=0:d=1,afade=t=out:st={fade:.3f}:d=2"
        # Render the image stream once. No captions, subtitle filter or subtitle track.
        run(ff,"-y","-v","error","-i",visuals,"-stream_loop","-1","-i",music,"-map","0:v:0","-map","1:a:0","-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-af",filters,"-c:a","aac","-b:a","160k","-movflags","+faststart","-t",f"{offset:.6f}",final)
    else:
        # A genuinely silent upload: no audio stream, no silent AAC track.
        run(ff,"-y","-v","error","-i",visuals,"-map","0:v:0","-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-an","-movflags","+faststart","-t",f"{offset:.6f}",final)
    if narrated:
        narration=out/"narration.wav"
        with wave.open(str(narration),"wb") as dst:
            dst.setnchannels(1);dst.setsampwidth(2);dst.setframerate(48000)
            for path in wavs:
                with wave.open(str(path),"rb") as src:dst.writeframes(src.readframes(src.getnframes()))
        mixed=out/"voice_and_music.mp4"
        # A quiet classical bed under levelled speech; reuse the clean visuals.
        mix="[1:a]highpass=f=75,acompressor=threshold=0.125:ratio=2:attack=15:release=120,loudnorm=I=-16:TP=-2:LRA=7[voice];[0:a]volume=0.20[bed];[voice][bed]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]"
        run(ff,"-y","-v","error","-i",final,"-i",narration,"-filter_complex",mix,"-map","0:v:0","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart","-t",f"{offset:.6f}",mixed)
    def check(path, audio):
        probe=json.loads(subprocess.check_output([require("ffprobe"),"-v","error","-show_streams","-show_format","-of","json",str(path)],text=True))
        kinds={s["codec_type"] for s in probe["streams"]}
        expected={"video","audio"} if audio else {"video"}
        v=next((s for s in probe["streams"] if s["codec_type"]=="video"),{})
        if (v.get("width"),v.get("height"))!=(width,height):raise RuntimeError(f"Wrong pixel dimensions: {v.get('width')}x{v.get('height')}")
        if v.get("sample_aspect_ratio") not in (None,"1:1","N/A"):raise RuntimeError("Non-square video pixels")
        if kinds!=expected or abs(float(probe["format"]["duration"])-offset)>.5:
            raise RuntimeError(f"Unexpected streams or duration: {path} {kinds}")
        return probe
    check(final,has_music)
    if narrated:check(mixed,True)
    (out/"transcript.md").write_text("# "+ep["title"][args.lang]+"\n\n"+"\n\n".join(b["narration"][args.lang] for b in plan),encoding="utf-8")
    probe = json.loads(subprocess.check_output([require("ffprobe"), "-v", "error", "-show_streams", "-show_format", "-of", "json", str(final)], text=True))
    kinds = {s["codec_type"] for s in probe["streams"]}
    if kinds!=({"video","audio"} if has_music else {"video"}) or abs(float(probe["format"]["duration"]) - offset) > 0.5:
        raise RuntimeError("Output missing audio/video or duration out of tolerance")
    chapters=[];cursor=0.0
    for b in plan:
        chapters.append({"id":b["id"],"title":b["heading"][args.lang],"start":round(cursor,3)})
        cursor+=b["seconds"]
    (out/"metadata.json").write_text(json.dumps({"episode":ep["id"],"language":args.lang,"voice":"kokoro" if narrated else "none","subtitles":False,"audio_variants":(["music","voice_and_music"] if narrated else ["music"]) if has_music else ["silent"],"music":"J. S. Bach — Prelude BWV 846, Kimiko Ishizaka (CC0)" if has_music else None,"renderer":args.renderer,"format":args.format,"quality":args.quality,"duration_seconds":float(probe["format"]["duration"]),"width":width,"height":height,"logical_frame_width":frame_w,"logical_frame_height":frame_h,"layout_profile":"portrait-native" if not horizontal else "landscape","chapters":chapters,"typography":"CMU Serif","wordmark":"LEMMA","title":ep["title"],"source_commit":os.environ.get("GITHUB_SHA","local")},indent=2),encoding="utf-8")
    # Export one keyframe per beat for human review; not part of the public MP4 collection.
    review=out/"review";review.mkdir(exist_ok=True)
    pos=0.0
    for index,b in enumerate(plan,1):
        run(ff,"-y","-v","error","-ss",f'{pos+b["seconds"]*.82:.3f}',"-i",final,"-frames:v","1","-vf","scale=480:-2",review/f"{index:02}.jpg")
        pos+=b["seconds"]
    cover=ROOT/"studio"/"covers"/ep["id"]/(args.lang+"-"+args.format+".svg")
    if cover.is_file():
        run(require("rsvg-convert"),"-w",str(width),"-h",str(height),"-o",out/"cover.png",cover)
        from PIL import Image
        with Image.open(out/"cover.png") as img:
            if img.size!=(width,height):raise RuntimeError("Incorrect cover dimensions")
    print(final)

def main():
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("list")
    sub.add_parser("check")
    p=sub.add_parser("render")
    p.add_argument("episode")
    p.add_argument("--lang",choices=["fr","en"],default="fr")
    p.add_argument("--renderer",choices=["manim","preview"],default="manim")
    p.add_argument("--format",choices=["horizontal","vertical"],default="horizontal")
    p.add_argument("--quality",choices=["draft","final"],default="draft")
    args=parser.parse_args()
    if args.command=="list":
        for f in sorted(EPISODES.glob("*.json")):
            ep=load_episode(f.stem);print(ep["id"],"-",ep["title"]["fr"])
    elif args.command=="check":
        for f in sorted(EPISODES.glob("*.json")):load_episode(f.stem)
        print("Episode manifests OK")
        for name in ("ffmpeg","ffprobe","latex","dvisvgm"):
            print(name,shutil.which(name) or "not found (some are optional)")
    else:
        build(args)
if __name__=="__main__":main()
