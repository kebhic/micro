"""Fabrique annexes/g-index.qmd : l'index des notions définies.

À relancer après l'ajout d'une définition : python code/index_notions.py
Chaque définition du livre (#def-...) doit figurer dans NOTIONS ;
le script s'arrête s'il en manque une ou s'il y en a une de trop.
Format : étiquette | terme ; terme (précision) ; ..."""
import re
import unicodedata
from pathlib import Path

NOTIONS = """
ps-hyperplan | hyperplan ; demi-espace
ps-projection | projection ; distance (à un convexe)
ps-separation | séparation ; séparation stricte
ps-appui | hyperplan d'appui
ps-efficace | efficace (production)
cf-cone | cône convexe
cf-engendre | cône engendré
cf-dual | cône dual
cf-certificat | certificat
cf-marche | état (d'un marché) ; portefeuille
cf-arbitrage | arbitrage
cf-etat | prix d'état
dc-enveloppe | enveloppe convexe
dc-extreme | point extrême
dc-polyedre | polyèdre ; sommet (d'un polyèdre) ; contrainte saturée
dc-support | fonction support
dc-cout | facteurs suffisants ; fonction de coût
dc-efficacite | score d'efficacité
cs-lipschitz | lipschitzienne (fonction)
cs-directionnelle | dérivée directionnelle
cs-surgradient | sur-gradient
cs-conjuguee | conjuguée
kk-kkt | KKT (conditions) ; multiplicateur
kk-directions | direction linéarisée ; direction tangente
kk-mf | Mangasarian-Fromovitz (condition de)
sd-restreinte | définie négative (sur un sous-espace)
sd-bordee | matrice bordée ; mineur bordé
sd-critiques | direction critique
dl-lagrangien | lagrangien
dl-duale | fonction duale ; problème dual
dl-valeur | fonction valeur
dl-selle | point selle
dl-saut | saut de dualité
dl-forte | fortement concave (fonction)
pl-formes | programme linéaire ; forme canonique ; forme standard
pl-dual | programme dual
pl-base | base (d'un programme) ; solution de base ; dégénérée (solution de base)
pl-mixte | stratégie mixte
pn-simplexe | simplexe ; support (d'un système de prix) ; face
pn-piece | découpage régulier ; pièce ; paroi
pn-coloriage | coloriage admissible ; pièce complète
pn-nash | Nash (équilibre de)
pn-economie | économie de propriété privée ; équilibre (d'une économie)
pn-substituts | substituts bruts
sy-systeme | système dynamique ; trajectoire ; équilibre (d'un système)
sy-lipschitz | lipschitzienne (fonction à valeurs vectorielles) ; localement lipschitzienne
sy-stable | stable (équilibre) ; asymptotiquement stable ; instable (équilibre)
sy-exponentielle | exponentielle d'une matrice
sy-lyapunov | Lyapunov (fonction de)
sy-euler | Euler (méthode d') ; Runge-Kutta (méthode de)
"""

racine = Path(__file__).resolve().parent.parent


def cle(t):
    """Ordre alphabétique sans accents ni majuscules."""
    t = t.replace("œ", "oe").replace("Œ", "Oe")
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9 ]", " ", t)


termes = {}
vues = set()
for ligne in NOTIONS.strip().split("\n"):
    etiquette, liste = ligne.split(" | ")
    vues.add("def-" + etiquette)
    for terme in liste.split(" ; "):
        termes.setdefault(terme, []).append("def-" + etiquette)

livre = set()
for f in (racine / "chapitres").glob("ch*.qmd"):
    livre |= set(re.findall(r"\{#(def-[\w-]+)", f.read_text("utf-8")))
if livre != vues:
    raise SystemExit(f"À ajouter : {sorted(livre - vues)}\n"
                     f"À retirer : {sorted(vues - livre)}")

lignes = ["""# Index des notions {#sec-ax-index}

Chaque notion **définie** dans le livre, avec la page de sa définition. Les noms de personnes ont leur propre index, à la fin du volume.

```{=latex}
\\begin{multicols}{2}\\raggedcolumns\\small\\raggedright
\\setlength{\\parindent}{0pt}"""]
lettre = ""
for t in sorted(termes, key=cle):
    c = cle(t)[0].upper()
    if c != lettre:
        lettre = c
        lignes.append("\\par\\needspace{3\\baselineskip}\\medskip"
                      f"{{\\titrefont\\bfseries\\color{{encre}}{c}}}\\par")
    pages = ", ".join(f"\\pageref{{{e}}}" for e in termes[t])
    lignes.append(f"\\hangindent=1em {t}, {pages}\\par")
lignes += ["\\end{multicols}", "```", ""]
(racine / "annexes" / "g-index.qmd").write_text("\n".join(lignes), "utf-8")
print(len(livre), "définitions,", len(termes), "entrées")
