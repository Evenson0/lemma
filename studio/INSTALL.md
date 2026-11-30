# Cloud-first / Production sans installation

Use [GitHub Actions](CLOUD.md). Local installation is optional and not needed.

# Installation / Setup (Windows)

## 1. PowerShell
Install Git, Python 3.12 and FFmpeg (the modern studio is separate from the existing 0.18.1 scenes):
```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.12 -e
winget install --id Gyan.FFmpeg -e
winget install --id Microsoft.VisualStudioCode -e
```
Close and reopen PowerShell. Install MiKTeX from https://miktex.org/download; enable installation of missing packages, including dvisvgm. See https://docs.manim.community/en/stable/installation/windows.html.

```powershell
git clone https://github.com/Evenson0/lemma.git
cd lemma
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r studio/requirements.txt
.\.venv\Scripts\python.exe studio/pipeline.py check
```

## 2. Render
```powershell
.\.venv\Scripts\python.exe studio/pipeline.py render 001-round-robin --lang fr --voice sapi --renderer preview
.\.venv\Scripts\python.exe studio/pipeline.py render 001-round-robin --lang en --voice gtts --renderer manim --quality final
.\.venv\Scripts\python.exe studio/pipeline.py render 001-round-robin --lang fr --voice gtts --renderer manim --format vertical --quality final
```
SAPI uses a matching installed Windows desktop speech voice, not necessarily every Windows narrator voice. Add French/English speech in Windows settings if required. gTTS requires Internet and is a basic network-based voice; it is not a guaranteed production service. Linux can use eSpeak (install via your package manager). Professional voice or your own voice: save a WAV per beat in a directory (01.wav through 06.wav), then use `--voice recorded --recordings path/to/wavs`. HeyGen or another provider can generate the WAVs externally; no account or API key is required by the repository itself. Do not commit secrets or recordings you lack rights to.

Output: build/studio/001-round-robin/fr/horizontal/draft/episode.mp4, episode.srt, transcript.md. The preview renderer uses Pillow, the final renderer uses Manim and LaTeX. Use `--quality final` for 1080p landscape or 1080x1920 portrait. Test a draft before publication.

## Existing scenes
The original Manim 0.18.1 project and its rendered videos are unchanged. For these scenes, use a separate Python 3.10 environment as documented in manim/README.md. Do not overwrite their environment with the studio dependencies.
