"""Fabrique annexes/d-chronologie.qmd à partir des repères des chapitres.

À relancer après la modification d'un repère : python code/chronologie.py"""
import re
from pathlib import Path

racine = Path(__file__).resolve().parent.parent
# Hors de leur chapitre, certains repères perdent leur sujet : on le rend.
RETOUCHES = {
    "Tous deux publient *Theory": "John von Neumann et Oskar Morgenstern publient *Theory",
    "connu de l'énigme": "connu de l'énigme des fronts sales",
    "appliquent cette valeur au": "appliquent la valeur de Shapley au",
    "quand de tels partages existent": "quand il existe des partages dont aucun groupe ne veut sortir",
    "où la même méthode tourne": "où la méthode de Brown tourne",
    "Morris Friedell étudie l'idée": "Morris Friedell étudie ce savoir commun",
    "mettent l'idée en mouvement": "mettent les choix stables en mouvement",
    "simplifient la preuve, et": "simplifient la preuve de Rubinstein, et",
    "critiquent ces définitions": "critiquent les définitions de l'équilibre séquentiel",
    "en prouvent l'existence sans": "prouvent l'existence des équilibres corrélés sans",
    "appliquent cette idée aux": "appliquent l'idée du petit doute aux",
    "Hart et Andreu Mas-Colell donnent": "Sergiu Hart et Andreu Mas-Colell donnent",
    "qui y conduit": "qui conduit aux équilibres corrélés",
    "la mettent à l'épreuve": "mettent l'idée du petit doute à l'épreuve",
    "Feltovich mettent l'idée à": "Feltovich mettent l'équilibre corrélé à"}
vues = set()
lignes = []
for f in sorted((racine / "chapitres").glob("ch*.qmd")):
    n = int(f.name[2:4])
    for an, texte in re.findall(r'\.jalon an="([^"]+)"[^}]*\}\n(.*?)\n:::',
                                f.read_text("utf-8"), re.S):
        texte = " ".join(texte.split())
        for avant, apres in RETOUCHES.items():
            if avant in texte:
                texte = texte.replace(avant, apres); vues.add(avant)
        lignes.append((int(an[:4]), an.replace(" – ", "–"), texte, n))
if vues != set(RETOUCHES):
    raise SystemExit(f"Retouches sans effet : {set(RETOUCHES) - vues}")
lignes.sort(key=lambda x: (x[0], x[3]))
apres = sum(x[0] >= 1900 for x in lignes)
milieu = sum(1950 <= x[0] <= 1989 for x in lignes)
debut = f"""# Chronologie {{#sec-ax-chrono}}

Ce tableau reprend dans l'ordre des dates les {len(lignes)} repères historiques des douze chapitres. Les encadrés des chapitres disent ce qui a été lu : le plus souvent, un résumé, une notice ou une étude historique, non le texte original. La @fig-ax-frise en donne une vue d'ensemble : {apres} repères sont postérieurs à 1900, et {milieu} vont de 1950 à 1989.
"""
frise = r"""
::: {#fig-ax-frise}

```{=latex}
\begin{tikzpicture}[x=0.118cm, y=1cm, font=\small]
  \draw[line width=1.6pt, orFilet] (-3,0) -- (113,0);
  \foreach \a/\h/\n in {1913/1.0/{Zermelo}, 1928/1.8/{von Neumann}, 1950/2.6/{Nash}, 1957/1.0/{Luce, Raiffa}, 1965/1.8/{Selten}, 1974/2.6/{Aumann}, 1982/1.0/{Rubinstein}, 1993/1.8/{Carlsson, van Damme}} {
    \draw[bleuA, line width=0.7pt] ({\a-1900},0) -- ({\a-1900},\h); \node[pt=bleuA] at ({\a-1900},0) {}; \node[above, fill=white, inner sep=1.5pt] at ({\a-1900},\h) {\n};}
  \foreach \a/\h/\n in {1901/1.0/{Bouton}, 1930/1.8/{Zeuthen}, 1953/1.0/{Shapley}, 1960/1.8/{Schelling}, 1967/2.6/{Harsanyi}, 1973/1.0/{Maynard Smith, Price}, 1987/1.8/{Cho, Kreps}, 2000/1.0/{Hart, Mas-Colell}} {
    \draw[rougeA, line width=0.7pt] ({\a-1900},0) -- ({\a-1900},-\h); \node[pt=rougeA] at ({\a-1900},0) {}; \node[below, fill=white, inner sep=1.5pt] at ({\a-1900},-\h) {\n};}
  \foreach \a in {1928,2008}{\node[etiq, fill=white, inner sep=1pt] at ({\a-1900},-0.27) {$\a$};}
\end{tikzpicture}
```

Quelques repères du vingtième siècle, de 1901 à 2000. En haut et en bas, les noms alternent seulement pour rester lisibles.

:::

::: {.critique titre="Un siècle, et surtout quarante ans"}
L'une des premières solutions au hasard est dans un livre de 1713. La théorie, elle, tient en un siècle, et près des trois quarts des repères de ce livre vont de 1950 à 1989 : l'équilibre, puis l'arbre, le temps, le secret, la foule. Après 2000, les repères parlent surtout d'expériences et de données. C'est en partie un effet de nos choix : un manuel retient ce qui a eu le temps de servir.
:::

```{=latex}
\clearpage
```

| Date | Repère | Chap. |
|:-------|:-------------------------------------------------------------------------|:---:|
"""
corps = "".join(f"| {an} | {t} | {n} |\n" for _, an, t, n in lignes)
fin = "\n: Les repères historiques du volume {#tbl-ax-chrono}\n"
(racine / "annexes" / "d-chronologie.qmd").write_text(debut + frise + corps + fin, "utf-8")
print(len(lignes), "repères")
