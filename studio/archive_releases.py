"""Copy only current clean audio variants into stable monthly folders."""
import json, os, re, subprocess, tempfile, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def gh(*args):return subprocess.check_output(["gh",*args],text=True)
def main():
    cat=json.loads((ROOT/"catalogue.json").read_text())
    pages=json.loads(gh("api","--paginate","--slurp",f"repos/{os.environ['GH_REPO']}/releases?per_page=100"))
    releases={r["tag_name"]:r for page in pages for r in page if not r.get("draft")}
    for ep in cat["episodes"]:
        slug=ep["id"];month=ep["month"]
        if not re.fullmatch(r"[a-z0-9-]+",slug) or not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])",month):raise ValueError("Invalid catalogue")
        release=releases.get("episode-"+slug)
        if not release:continue
        assets={a["name"]:a for a in release["assets"]}
        for lang in ("fr","en"):
            for fmt in ("horizontal","vertical"):
                prefix=f"{slug}-{lang}-{fmt}"
                if prefix+"-metadata.json" not in assets:continue
                with tempfile.TemporaryDirectory() as td:
                    subprocess.run(["gh","release","download",release["tag_name"],"--pattern",prefix+"-metadata.json","--dir",td],check=True)
                    meta=json.loads((Path(td)/(prefix+"-metadata.json")).read_text())
                if meta.get("subtitles") is not False:continue
                if fmt=="horizontal" and meta.get("voice")!="kokoro":continue
                if fmt=="vertical":
                    manifest=json.loads((ROOT/"studio"/"episodes"/(slug+".json")).read_text())
                    mode=manifest.get("instagram_audio","silent")
                    expected={"silent":["silent"],"music":["music"],"voice_and_music":["music","voice_and_music"]}[mode]
                    # Wait for an actual successful render; never relabel a musical MP4 as silent.
                    if meta.get("audio_variants")!=expected:continue
                    if mode=="voice_and_music" and prefix+"-voice.mp4" not in assets:continue
                if prefix+".mp4" not in assets:continue
                dest=ROOT/"videos"/month
                if fmt=="vertical":dest=dest/"Instagram"
                dest=dest/slug/lang.upper()
                dest.mkdir(parents=True,exist_ok=True)
                base="silent.mp4" if meta.get("audio_variants")==["silent"] else "with_music.mp4"
                pairs=[(".mp4",base),("-metadata.json","metadata.json"),("-transcript.md","text.md"),("-credits.md","credits.md"),("-cover.png","cover.png")]
                if "voice_and_music" in meta.get("audio_variants",[]):pairs.append(("-voice.mp4","voice_and_music.mp4"))
                for suffix,local in pairs:
                    item=assets.get(prefix+suffix)
                    if not item:continue
                    path=dest/local
                    if fmt=="vertical" and local=="metadata.json":
                        path.write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
                        continue
                    if item["size"]>=95_000_000:
                        path.unlink(missing_ok=True)
                        (dest/(local+".link.md")).write_text(f"[Download]({item['browser_download_url']})\n")
                        continue
                    with tempfile.TemporaryDirectory() as td:
                        subprocess.run(["gh","release","download",release["tag_name"],"--pattern",item["name"],"--dir",td],check=True)
                        downloaded=Path(td)/item["name"]
                        if downloaded.stat().st_size!=item["size"]:raise RuntimeError("Asset size mismatch")
                        shutil.copyfile(downloaded,path)
                    (dest/(local+".link.md")).unlink(missing_ok=True)
                stale_names=["video.mp4","subtitles.srt","without_music.mp4"]
                if fmt=="vertical":
                    stale_names += [x for x in ("silent.mp4","with_music.mp4","voice_and_music.mp4") if x not in [local for _,local in pairs]]
                for stale in [n for x in stale_names for n in (x,x+".link.md")]:
                    (dest/stale).unlink(missing_ok=True)
                (dest/"README.md").write_text(f"# {slug} · {lang.upper()}\n\n[Current films]({release['html_url']})\n")
if __name__=="__main__":main()
