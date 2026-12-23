# Bibliothèque de microéconomie

Site : <https://kebhic.github.io/micro/>

Hicham Kebieche, Université Abderrahmane Mira de Béjaïa.

La collection « Reconstruire la théorie microéconomique » compte 42 volumes au programme, en sept séries (A à G). Le site réunit ce qui est écrit : manuels à lire en ligne, PDF, sources Quarto, codes R et Python, laboratoire de modèles, recherche d'énoncés, histoire et bibliographie.

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `*.html`, `volumes/`, `laboratoire/` | portail, **généré** par `outils/site.py` : ne pas le modifier à la main |
| `livres/` | manuels en version web, **générés** par `outils/livre_web.py` |
| `sources/` | sources Quarto des manuels |
| `pdf/`, `telechargements/` | PDF, archives des sources, codes R et Python, fichier BibTeX |
| `donnees/` | ce qui décrit la collection : volumes, état d'avancement, nouveautés, chronologie, références |
| `assets/` | style, scripts, polices et MathJax, tous hébergés ici |
| `outils/` | les deux programmes de construction et leurs modèles |

## Mettre le site à jour

1. Remplacer les fichiers du manuel dans `sources/<code>/` (`micro1`, `math2`, `math3`).
2. Refaire la version web : `python3 outils/livre_web.py math3`. Il faut Quarto, LuaLaTeX et `pdftocairo`.
3. Déposer le PDF dans `pdf/` et l'archive dans `telechargements/`.
4. Mettre à jour `donnees/disponibles.yml` (état, nombre de pages) et ajouter une ligne en tête de `donnees/journal.yml`.
5. Refaire le portail : `python3 outils/site.py`. Il faut les modules Python `pyyaml` et `beautifulsoup4`.
6. Envoyer sur la branche `main` : GitHub Pages publie la racine du dépôt.

### Ajouter un diaporama

1. Déposer la source dans `sources/diaporamas/` (la compilation est décrite dans son `LISEZMOI.md`).
2. Déposer `<nom>.pdf` et `<nom>-imprimer.pdf` dans `pdf/diaporamas/`, et l'image de la première page dans `assets/vignettes/<nom>.png`.
3. Le déclarer dans `donnees/diaporamas.yml`, puis refaire le portail.

## Règles

- Une référence n'entre dans la bibliographie du site qu'une fois sa notice confirmée.
- Les nombres des exemples et des exercices sont fictifs, sauf mention d'une source.
- Un calcul se fait d'abord à la main ; le code en R et en Python vient ensuite.
