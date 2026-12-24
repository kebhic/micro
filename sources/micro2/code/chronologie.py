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
milieu = sum(1928 <= x[0] <= 1974 for x in lignes)
debut = f"""# Chronologie {{#sec-ax-chrono}}

Ce tableau reprend dans l'ordre des dates les {len(lignes)} repères historiques des douze chapitres. Les encadrés des chapitres disent ce qui a été lu : le plus souvent, un résumé, une notice ou une étude historique, non le texte original. La @fig-ax-frise en donne une vue d'ensemble : {apres} repères sont postérieurs à 1900, et {milieu} vont de 1928 à 1974.
"""
frise = r"""
::: {#fig-ax-frise}

```{=latex}
\begin{tikzpicture}[x=0.083cm, y=1cm, font=\small]
  \draw[line width=1.6pt, orFilet] (-4,0) -- (164,0);
  \foreach \a/\h/\n in {1838/1.0/{Cournot}, 1874/1.0/{Walras}, 1906/1.0/{Pareto}, 1927/1.8/{Ramsey}, 1938/2.6/{Samuelson}, 1954/1.0/{Debreu}, 1967/1.8/{Afriat}, 1982/1.0/{Varian}} {
    \draw[bleuA, line width=0.7pt] ({\a-1830},0) -- ({\a-1830},\h); \node[pt=bleuA] at ({\a-1830},0) {}; \node[above, fill=white, inner sep=1.5pt] at ({\a-1830},\h) {\n};}
  \foreach \a/\h/\n in {1844/1.0/{Dupuit}, 1883/1.0/{Bertrand}, 1915/1.0/{Slutsky}, 1934/1.8/{Hicks, Allen}, 1950/2.6/{Nash}, 1970/1.0/{Atkinson}, 1983/1.8/{Kreps, Scheinkman}} {
    \draw[rougeA, line width=0.7pt] ({\a-1830},0) -- ({\a-1830},-\h); \node[pt=rougeA] at ({\a-1830},0) {}; \node[below, fill=white, inner sep=1.5pt] at ({\a-1830},-\h) {\n};}
  \foreach \a in {1860,1895}{\node[etiq, fill=white, inner sep=1pt] at ({\a-1830},-0.27) {$\a$};}
\end{tikzpicture}
```

Quelques repères, de 1838 à 1983. En haut et en bas, les noms alternent seulement pour rester lisibles.

:::

::: {.critique titre="Une théorie écrite dans le désordre"}
L'ordre du @tbl-ax-chrono n'est pas celui du livre. Le duopole (1838) précède la demande compensée de près d'un siècle ; la loi de Slutsky (1915) attend vingt ans ses premiers lecteurs ; l'utilité, dont le chapitre 1 fait son point de départ, ne reçoit une preuve générale qu'en 1954, quand presque tout le reste est écrit. Un cours reconstruit une logique. L'histoire, elle, a commencé par les questions.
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
