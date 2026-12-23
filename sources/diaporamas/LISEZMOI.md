# Diaporamas de la Bibliothèque de microéconomie

- `theme.tex` : couleurs, polices, couverture et cadres communs.
- `code.theme` : couleurs du code R et Python.
- `polices/` : Archivo et Spectral (licence OFL), lues directement dans ce dossier.
- `ch02/` : exposés du chapitre 2 de *Microéconomie 1*.

Compiler, depuis `ch02/` (Quarto et LuaLaTeX suffisent ; R et Python ne sont pas appelés) :

    quarto render A-trouver-equilibre.qmd
    quarto render A-trouver-equilibre.qmd -M handout:true -o A-imprimer.pdf

La première commande donne la version à projeter, par étapes. La seconde donne la version à imprimer, une page par diapositive.
