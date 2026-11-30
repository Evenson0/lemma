# LEMMA · Mathematical Video Studio

**FR / EN** · Studio indépendant de production mathématique, du problème à la vidéo narrée. An independent mathematical production studio, from problem to narrated video.

## Studio / Production

**[Launch cloud production / Lancer la production sur GitHub](https://github.com/Evenson0/lemma/actions/workflows/lemma-studio.yml)**. No local installation required. To queue a new render, update [studio/request.json](studio/request.json); both languages render automatically on main. See [cloud workflow guide](studio/CLOUD.md).

- [Installation Windows et premières vidéos](studio/INSTALL.md)
- [Catalogue des problèmes d'origine](CATALOGUE.md)
- [Premier épisode bilingue : tournoi toutes rondes](studio/episodes/001-round-robin.json)
- [Moteur de production](studio/pipeline.py) : narration par séquence, animation Manim ou aperçu Pillow, assemblage FFmpeg, MP4, SRT et transcription.
- [Scènes Manim originales](manim/README.md), [livre LaTeX](book/main.tex) et [exports historiques](videos/README.md) conservés.

## Workflow / Chaîne de production

1. Choisir un problème et vérifier sa solution.
2. Écrire les séquences FR/EN dans un manifeste JSON.
3. Générer les voix locales, en ligne ou importer des fichiers WAV.
4. Produire les animations, synchronisées sur la durée de chaque séquence.
5. Vérifier la vidéo et les sous-titres, exporter et publier manuellement.

Choose a problem; verify the proof; write bilingual beats; generate or import speech; render synchronized animation; review and publish manually. The cloud workflow produces narrated masters as downloadable artifacts; check run status before publication. No API key is stored.

## Original project / Projet original

Lemma rassemble les problèmes d’olympiade de l’atelier mathématique d’Evenson Auguste et les ressources utilisées pour les adapter en vidéos Lemmatica.

- [Livre LaTeX](book/main.tex) avec les énoncés en première partie et les solutions en seconde partie.
- [Catalogue des problèmes](CATALOGUE.md) avec les liens vers le livre, les scènes et les vidéos.
- [Production Manim](manim/README.md) avec les commandes de rendu.
- [Exports Lemmatica](videos/README.md) classés par semaine.

## Compiler le livre

Avec une distribution TeX comprenant XeLaTeX, depuis la racine du dépôt :

```sh
mkdir -p build/book
cd book
xelatex -halt-on-error -output-directory=../build/book main.tex
xelatex -halt-on-error -output-directory=../build/book main.tex
```

Le PDF est généré dans `build/book/main.pdf`.

## Ajouter un problème et sa vidéo

1. Créer un fichier dans `book/problems/` sur le modèle du [problème 4](book/problems/004-token_game_100_strategy.tex). Utiliser un numéro libre et un nom descriptif.
2. Ajouter le fichier à `book/problem-list.tex` et au [catalogue](CATALOGUE.md).
3. Créer la scène dans `manim/scenes/` et, au besoin, sa couverture dans `manim/covers/`, avec le même nom de base.
4. Vérifier le rendu en basse qualité avant de lancer l’export final. Déposer le MP4 dans le dossier de la semaine et ajouter le lien au catalogue.

Le texte initial provient de la [banque d’olympiade du blog](https://github.com/Evenson0/evenson0.github.io/blob/master/assets/data/olympiad-problems.json). Les énoncés et les solutions conservent l’anglais de cette source.
