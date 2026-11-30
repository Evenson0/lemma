"""Mirror published release assets into chronological folders; preserve revisions."""
import json, os, re, subprocess, tempfile, shutil
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def gh(*args):
    return subprocess.check_output(["gh",*args],text=True)
def main():
    releases=json.loads(gh("api","--paginate","--slurp",f"repos/{os.environ['GH_REPO']}/releases?per_page=100"))
    for page in releases:
        for release in page:
            tag=release["tag_name"]
            if release.get("draft") or not re.fullmatch(r"episode-[a-z0-9-]+",tag):continue
            ts=release.get("published_at") or release["created_at"]
            month=datetime.fromisoformat(ts.replace("Z","+00:00")).astimezone(ZoneInfo("America/Toronto")).strftime("%Y-%m")
            assets={a["name"]:a for a in release["assets"]}
            for name,asset in assets.items():
                m=re.fullmatch(r"([a-z0-9-]+)-(fr|en)-(horizontal|vertical)\.mp4",name)
                if not m:continue
                ep,lang,fmt=m.groups()
                if tag==f"episode-{ep}":rev=1
                elif re.fullmatch(re.escape(f"episode-{ep}-v")+r"[1-9][0-9]*",tag):rev=int(tag.rsplit("-v",1)[1])
                else:continue
                dest=ROOT/("videos" if fmt=="horizontal" else "Instagram")/month/ep/lang.upper()/f"v{rev}"
                dest.mkdir(parents=True,exist_ok=True)
                prefix=name[:-4]
                for suffix,local in [(".mp4","video.mp4"),(".srt","subtitles.srt"),("-metadata.json","metadata.json"),("-transcript.md","transcript.md"),("-credits.md","credits.md")]:
                    item=assets.get(prefix+suffix)
                    if not item:continue
                    path=dest/local
                    if item["size"]>=95_000_000:
                        (dest/(local+".link.md")).write_text(f"[Download original]({item['browser_download_url']})\n",encoding="utf-8")
                        continue
                    if path.is_file() and path.stat().st_size==item["size"]:continue
                    with tempfile.TemporaryDirectory() as td:
                        subprocess.run(["gh","release","download",tag,"--pattern",item["name"],"--dir",td],check=True)
                        downloaded=Path(td)/item["name"]
                        if downloaded.stat().st_size!=item["size"]:raise RuntimeError("Asset size mismatch")
                        shutil.copyfile(downloaded,path)
                (dest/"README.md").write_text(f"# {ep} · {lang.upper()} · v{rev}\n\n[Watch/download on GitHub Releases](https://github.com/{os.environ['GH_REPO']}/releases/tag/{tag})\n",encoding="utf-8")
if __name__=="__main__":main()
