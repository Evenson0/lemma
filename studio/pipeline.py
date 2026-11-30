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

_KOKORO = {}

def voice(text, lang, backend, target, external, cinematic=False):
    if backend == "recorded":
        if not external or not external.is_file():
            raise SystemExit(f"Missing voice recording: {external}")
        source = external
    elif backend == "kokoro":
        import numpy as np
        import soundfile as sf
        from kokoro import KPipeline
        source = target.with_name(target.stem + "-raw.wav")
        if lang not in _KOKORO:
            _KOKORO[lang] = KPipeline(lang_code={"fr":"f","en":"a"}[lang], repo_id="hexgrad/Kokoro-82M", device="cpu")
        segments = [audio for _, _, audio in _KOKORO[lang](text, voice={"fr":"ff_siwis","en":"am_michael"}[lang], speed=0.96, split_pattern=r"\n+") if audio is not None]
        if not segments: raise RuntimeError("Kokoro produced no speech")
        sf.write(str(source), np.concatenate([np.asarray(x) for x in segments]), 24000)
    elif backend == "piper":
        source = target.with_name(target.stem + "-raw.wav")
        model = ({"fr": "fr_FR-tom-medium", "en": "en_US-joe-medium"} if cinematic else {"fr": "fr_FR-siwis-medium", "en": "en_US-ljspeech-medium"})[lang]
        model_dir = ROOT / "build" / "voices"
        if not (model_dir / (model + ".onnx")).is_file():
            raise SystemExit("Piper voice model missing; use the GitHub Actions workflow.")
        opts = ["--length-scale", "1.10", "--sentence-silence", "0.35"] if cinematic else []
        run(sys.executable, "-m", "piper", "--data-dir", model_dir, "-m", model, *opts, "-f", source, "--", text)
    elif backend == "gtts":
        from gtts import gTTS
        source = target.with_suffix(".mp3")
        gTTS(text=text, lang=lang).save(str(source))
    elif backend == "espeak":
        source = target.with_name(target.stem + "-raw.wav")
        run(require("espeak"), "-v", lang, "-s", "145", "-w", source, text)
    elif backend == "sapi":
        source = target.with_name(target.stem + "-raw.wav")
        env = dict(os.environ, LEMMA_TEXT=text, LEMMA_LANG=lang, LEMMA_WAV=str(source.resolve()))
        run(require("powershell"), "-NoProfile", "-Command",
            "$ErrorActionPreference='Stop'; Add-Type -AssemblyName System.Speech; "
            "$s=New-Object System.Speech.Synthesis.SpeechSynthesizer; "
            "$v=$s.GetInstalledVoices() | Where-Object {$_.Enabled -and $_.VoiceInfo.Culture.Name.StartsWith($env:LEMMA_LANG)} | Select-Object -First 1; "
            "if (!$v) {throw 'Install a matching Windows speech voice'}; "
            "$s.SelectVoice($v.VoiceInfo.Name); $s.Rate=-1; "
            "$s.SetOutputToWaveFile($env:LEMMA_WAV); $s.Speak($env:LEMMA_TEXT); $s.Dispose()", env=env)
    else:
        raise ValueError(backend)
    run(require("ffmpeg"), "-y", "-v", "error", "-i", source,
        "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", target)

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
        audio=out/f'{b["id"]}.wav'
        external=Path(args.recordings)/f'{b["id"]}.wav' if args.recordings else None
        voice(b["narration"][args.lang],args.lang,args.voice,audio,external,cinematic)
        spoken=duration(audio)
        seconds=math.ceil((spoken+(1.0 if cinematic else 0.65))*fps)/fps
        plan.append(dict(b, audio=str(audio.resolve()), seconds=seconds))
        captions.append(f'{len(captions)+1}\n{stamp(offset)} --> {stamp(offset+spoken)}\n{b["narration"][args.lang]}\n')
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
    # Normalize each beat to its allotted duration, including a short tail.
    wavs=[]
    for b in plan:
        padded=out/f'{b["id"]}-padded.wav'
        run(ff,"-y","-v","error","-i",b["audio"],"-af","apad","-t",f'{b["seconds"]:.6f}',"-ar","48000","-ac","1",padded)
        wavs.append(padded)
    merged=out/"narration.wav"
    with wave.open(str(merged),"wb") as dest:
        dest.setnchannels(1);dest.setsampwidth(2);dest.setframerate(48000)
        for w in wavs:
            with wave.open(str(w),"rb") as src:
                dest.writeframes(src.readframes(src.getnframes()))
    final=out/"episode.mp4"
    (out/"episode.srt").write_text("\n".join(captions),encoding="utf-8")
    from soundtrack import compose
    music=out/"soundtrack.wav"
    compose(music, offset)
    # Keep the original instrumental bed well below the normalized voice.
    filters="[1:a]highpass=f=75,acompressor=threshold=0.125:ratio=2:attack=15:release=120,loudnorm=I=-17:TP=-2:LRA=7[voice];[2:a]volume=0.13[bed];[voice][bed]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]"
    opts=[]
    if args.format=="vertical":
        opts=["-vf","subtitles=episode.srt:force_style='FontName=DejaVu Sans,FontSize=14,PrimaryColour=&H00FFFFFF,OutlineColour=&H00101B28,Outline=2,Shadow=0,MarginV=50,MarginL=18,MarginR=18'"]
    run(ff,"-y","-v","error","-i",visuals,"-i",merged,"-i",music,"-filter_complex",filters,"-map","0:v:0","-map","[a]",*opts,"-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",final,cwd=out)
    (out/"transcript.md").write_text("# "+ep["title"][args.lang]+"\n\n"+"\n\n".join(b["narration"][args.lang] for b in plan),encoding="utf-8")
    probe = json.loads(subprocess.check_output([require("ffprobe"), "-v", "error", "-show_streams", "-show_format", "-of", "json", str(final)], text=True))
    kinds = {s["codec_type"] for s in probe["streams"]}
    if not {"video", "audio"} <= kinds or abs(float(probe["format"]["duration"]) - offset) > 0.5:
        raise RuntimeError("Output missing audio/video or duration out of tolerance")
    (out/"metadata.json").write_text(json.dumps({"episode":ep["id"],"revision":ep.get("revision",1),"language":args.lang,"voice":args.voice,"music":"Lemma — Nocturne for an Idea (original synthetic instrumental)","renderer":args.renderer,"format":args.format,"quality":args.quality,"duration_seconds":float(probe["format"]["duration"]),"width":width,"height":height},indent=2),encoding="utf-8")
    print(final)

def main():
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("list")
    sub.add_parser("check")
    p=sub.add_parser("render")
    p.add_argument("episode")
    p.add_argument("--lang",choices=["fr","en"],default="fr")
    p.add_argument("--voice",choices=["kokoro","piper","gtts","sapi","espeak","recorded"],default="sapi" if os.name=="nt" else "espeak")
    p.add_argument("--recordings",help="Directory with 01.wav, 02.wav, etc.")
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
        for name in ("ffmpeg","ffprobe","latex","dvisvgm","espeak","powershell"):
            print(name,shutil.which(name) or "not found (some are optional)")
    else:
        build(args)
if __name__=="__main__":main()
