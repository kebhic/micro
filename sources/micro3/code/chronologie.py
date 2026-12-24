"""Fabrique annexes/d-chronologie.qmd à partir des repères des chapitres.

À relancer après la modification d'un repère : python code/chronologie.py"""
import re
from pathlib import Path

racine = Path(__file__).resolve().parent.parent
lignes = []
for f in sorted((racine / "chapitres").glob("ch*.qmd")):
    n = int(f.name[2:4])
    for an, texte in re.findall(r'\.jalon an="([^"]+)"[^}]*\}\n(.*?)\n:::',
                                f.read_text("utf-8"), re.S):
        lignes.append((int(an[:4]), an.replace(" – ", "–"), " ".join(texte.split()), n))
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
  \foreach \a/\h/\n in {1915/1.0/{Slutsky}, 1937/1.8/{de Finetti}, 1947/2.6/{von Neumann, Morgenstern}, 1954/1.0/{Savage}, 1964/1.8/{Pratt}, 1974/2.6/{Weitzman}, 1981/1.0/{Myerson}, 1996/1.8/{Bulow, Klemperer}} {
    \draw[bleuA, line width=0.7pt] ({\a-1900},0) -- ({\a-1900},\h); \node[pt=bleuA] at ({\a-1900},0) {}; \node[above, fill=white, inner sep=1.5pt] at ({\a-1900},\h) {\n};}
  \foreach \a/\h/\n in {1906/1.0/{Volterra}, 1919/1.8/{Lindahl}, 1938/1.0/{Samuelson}, 1952/1.8/{Allais}, 1961/2.6/{Ellsberg, Vickrey}, 1967/1.0/{Afriat}, 1979/1.8/{Holmström}, 1989/1.0/{Gilboa, Schmeidler}} {
    \draw[rougeA, line width=0.7pt] ({\a-1900},0) -- ({\a-1900},-\h); \node[pt=rougeA] at ({\a-1900},0) {}; \node[below, fill=white, inner sep=1.5pt] at ({\a-1900},-\h) {\n};}
  \foreach \a in {1928,2008}{\node[etiq, fill=white, inner sep=1pt] at ({\a-1900},-0.27) {$\a$};}
\end{tikzpicture}
```

Quelques repères du vingtième siècle, de 1906 à 1996. En haut et en bas, les noms alternent seulement pour rester lisibles.

:::

::: {.critique titre="Deux siècles d'attente, puis trente ans"}
Bernoulli écrit l'utilité espérée en 1738. Il faut attendre 1947 pour qu'elle reçoive des axiomes, et 1964 pour que l'on mesure ce qu'elle dit du risque. Puis tout se presse : les marchés contingents, les titres, les enchères et les contrats tiennent en une trentaine d'années. Le doute, lui, n'a pas attendu : Allais présente ses contre-exemples dès 1952, et Ellsberg publie les siens sept ans après le livre de Savage. Dans ce domaine, la théorie et sa critique ont grandi ensemble.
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
