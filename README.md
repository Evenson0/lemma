# Lemma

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
