"""Lemma Studio: render one bilingual episode to MP4 + SRT + transcript."""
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
    seen = set()
    for b in ep["beats"]:
        if not b["id"].isdigit() or b["id"] in seen:
            raise ValueError("Duplicate or invalid beat ID")
        seen.add(b["id"])
        for k in ("heading", "formula", "narration"):
            for lang in ("fr", "en"):
                if not isinstance(b[k][lang], str) or not b[k][lang].strip():
                    raise ValueError(f"Missing {k} ({lang})")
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
    cinematic = ep.get("renderer") == "round_robin"
    plan=[]; captions=[]; offset=0.0
    beats = ep.get("instagram_beats", ep["beats"]) if args.format=="vertical" else ep["beats"]
    for b in beats:
        import textwrap
        text=b["narration"][args.lang]
        lines=textwrap.wrap(text,width=37 if args.format=="vertical" else 65,break_long_words=False,break_on_hyphens=False)
        chunks=["\n".join(lines[i:i+2]) for i in range(0,len(lines),2)]
        lengths=[max(3.0,len(c.split())/2.5+0.6) for c in chunks]
        seconds=math.ceil((sum(lengths)+0.8)*fps)/fps
        plan.append(dict(b,seconds=seconds))
        pos=offset+0.4
        for chunk,span in zip(chunks,lengths):
            captions.append(f'{len(captions)+1}\n{stamp(pos)} --> {stamp(pos+span)}\n{chunk}\n')
            pos+=span
        offset+=seconds
    planpath=out/"render-plan.json"
    planpath.write_text(json.dumps({"beats":plan,"lang":args.lang,"title":ep["title"][args.lang],"format":args.format},ensure_ascii=False),encoding="utf-8")
    env=dict(os.environ,LEMMA_PLAN=str(planpath.resolve()))
    if args.renderer=="manim":
        run(sys.executable,"-m","manim","--renderer","cairo","--format","mp4",
            "-r",f"{width},{height}","--fps",str(fps),"--disable_caching",
            "--media_dir",str(out/"media"),"-o","lemma-visuals",str(ROOT/"studio"/("round_robin.py" if cinematic else "scene.py")),"RoundRobinFilm" if cinematic else "LemmaEpisode",env=env,cwd=ROOT)
        matches=list((out/"media").rglob("lemma-visuals.mp4"))
        if len(matches)!=1:
            raise SystemExit("Expected exactly one Manim video")
        visuals=matches[0]
    else:
        from preview import render
        visuals=render(plan,args.lang,out,width,height,fps)
    final=out/"episode.mp4"
    (out/"episode.srt").write_text("\n".join(captions),encoding="utf-8")
    music=ROOT/"build"/"music"/"bach-bwv846.ogg"
    if not music.is_file():raise SystemExit("Missing classical recording; use GitHub Actions.")
    fade=max(0,offset-2)
    filters=f"loudnorm=I=-20:TP=-2:LRA=9,afade=t=in:st=0:d=1,afade=t=out:st={fade:.3f}:d=2"
    style="FontName=DejaVu Sans,FontSize="+("13" if args.format=="vertical" else "19")+",PrimaryColour=&H00FFFFFF,BackColour=&H800B1020,BorderStyle=3,Outline=2,Shadow=0,MarginV="+("55" if args.format=="vertical" else "27")+",MarginL=18,MarginR=18"
    run(ff,"-y","-v","error","-i",visuals,"-stream_loop","-1","-i",music,"-map","0:v:0","-map","1:a:0","-vf",f"subtitles=episode.srt:force_style='{style}'","-af",filters,"-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-c:a","aac","-b:a","160k","-movflags","+faststart","-t",f"{offset:.6f}",final,cwd=out)
    if args.format=="vertical":
        silent=out/"silent.mp4"
        run(ff,"-y","-v","error","-i",final,"-map","0:v:0","-c:v","copy","-an","-movflags","+faststart",silent)
        silent_probe=json.loads(subprocess.check_output([require("ffprobe"),"-v","error","-show_streams","-of","json",str(silent)],text=True))
        if any(s["codec_type"]=="audio" for s in silent_probe["streams"]):raise RuntimeError("Silent reel contains audio")
    (out/"transcript.md").write_text("# "+ep["title"][args.lang]+"\n\n"+"\n\n".join(b["narration"][args.lang] for b in plan),encoding="utf-8")
    probe = json.loads(subprocess.check_output([require("ffprobe"), "-v", "error", "-show_streams", "-show_format", "-of", "json", str(final)], text=True))
    kinds = {s["codec_type"] for s in probe["streams"]}
    if not {"video", "audio"} <= kinds or abs(float(probe["format"]["duration"]) - offset) > 0.5:
        raise RuntimeError("Output missing audio/video or duration out of tolerance")
    (out/"metadata.json").write_text(json.dumps({"episode":ep["id"],"language":args.lang,"voice":"none","music":"J. S. Bach — Prelude BWV 846, Kimiko Ishizaka (CC0)","renderer":args.renderer,"format":args.format,"quality":args.quality,"duration_seconds":float(probe["format"]["duration"]),"width":width,"height":height},indent=2),encoding="utf-8")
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
