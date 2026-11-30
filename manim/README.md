# Production Manim

Les scènes d’olympiade sont dans `scenes/`, les couvertures dans `covers/`, les promotions dans `promos/` et les animations historiques hors série dans `experiments/`.

Installer Python 3.10, les dépendances système de Manim (dont Cairo, Pango et FFmpeg) et une distribution LaTeX avec `dvisvgm`. Depuis la racine du dépôt :

```sh
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r manim/requirements.txt
```

## Exemple de rendu

```sh
python -m manim -ql manim/scenes/round_robin_identity.py RoundRobinIdentity
python -m manim -qk manim/scenes/round_robin_identity.py RoundRobinIdentity
python -m manim -qk -s manim/covers/round_robin_identity_cover.py RoundRobinIdentityCover
```

Les fichiers générés sont dans `media/`. Les promotions verticales définissent leur résolution dans leurs scripts.

Les scènes qui utilisent une bande-son acceptent un fichier local facultatif à `manim/assets/music/bg_music.mp3`. Sans ce fichier, elles produisent un rendu silencieux.
