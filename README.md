# LEMMA · Mathematical cinema / Cinéma mathématique

**[Visit Lemma / Visiter Lemma](https://evenson0.github.io/lemma/)** · FR / EN

An independent mathematical film studio and proof library. Each episode has an original bilingual script, a mathematical demonstration, and a downloadable narrated film once published.

Un studio indépendant de films et démonstrations mathématiques. Chaque épisode possède un scénario bilingue, une démonstration et, après publication, une vidéo narrée téléchargeable.

## Studio

- [Website catalogue](catalogue.json)
- [Episode manifests](studio/episodes/)
- [Cloud workflow](https://github.com/Evenson0/lemma/actions/workflows/lemma-studio.yml)
- [Production request](studio/request.json)
- [Cloud guide](studio/CLOUD.md)
- [Persistent videos / Films](https://github.com/Evenson0/lemma/releases)
- [Archived original work](archived/) — original LaTeX book, scenes, covers and MP4 files.

No installation. Add an episode manifest with a bilingual proof and register it in catalogue.json, then set studio/request.json to the episodes to render. On main, GitHub Actions generates FR/EN videos and automatically publishes successful final Manim/Piper renders to GitHub Releases. Drafts remain temporary artifacts. The website reads release assets dynamically. Publication to the public repository is intentional; no upload to YouTube is performed.

Aucune installation. Le site est statique et responsive; GitHub Pages sert le catalogue et les preuves. Les vidéos finales sont publiées automatiquement sur GitHub Releases, les brouillons restent dans les artefacts temporaires. La navigation est bilingue et indépendante des autres projets.

## Source tree

- index.html, site/: public interface
- catalogue.json: editorial index
- studio/: new production engine and original episodes
- archived/: previous works (not in the public library)
- .github/workflows/: cloud build and release

Voice credits: [studio/VOICE_CREDITS.md](studio/VOICE_CREDITS.md). Review math, audio and accessibility before sharing outside the site.

## Video storage / Vidéothèque

[Videos by month](videos/) · [Instagram vertical](Instagram/). Final MP4s and companion files are copied into month/episode/language/revision folders. Oversize assets remain on Releases with a link. English vertical reels are requested by default on horizontal productions. All films are produced in GitHub Actions; no local installation. Kokoro speech and an original classical-style background score are the preferred audio profile.
