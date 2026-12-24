"""Fabrique annexes/g-index.qmd : l'index des notions définies.

À relancer après l'ajout d'une définition : python code/index_notions.py
Chaque définition du livre (#def-...) doit figurer dans NOTIONS ;
le script s'arrête s'il en manque une ou s'il y en a une de trop.
Format : étiquette | terme ; terme (précision) ; ..."""
import re
import unicodedata
from pathlib import Path

NOTIONS = """pu-rationnelle | préférence rationnelle ; indifférence
pu-utilite | utilité
pu-monotone | monotone (préférence) ; non-satiété locale
pu-convexe | convexe (préférence)
pu-denombrable | dénombrable (ensemble)
pu-dense | liste assez fine
pu-continue | continue (préférence)
pu-ordinal | ordinal (énoncé)
pu-homothetique | homothétique (préférence)
pu-quasilineaire | quasi-linéaire (préférence)
pu-ces | CES (utilité) ; élasticité de substitution (goûts)
de-demande | budget ; demande
de-reserve | prix de réserve
de-elasticites | part de budget ; élasticité-prix ; élasticité-revenu
de-lineaire | utilité à minima
de-indirecte | utilité indirecte
de-composite | bien composite
du-depense | dépense (fonction de) ; demande compensée
du-dinars | utilité en dinars
du-substituts | substituts nets ; compléments nets
du-indices | indice vrai du coût de la vie ; Laspeyres (indice de)
sl-effets | effet de substitution ; effet de revenu
sl-elasticite | élasticité compensée
sl-matrice | Slutsky (matrice de)
sl-bruts | substituts bruts ; compléments bruts
sl-giffen | Giffen (bien de)
gp-variations | variation équivalente ; variation compensatrice
gp-aire | aire ordinaire
gp-dinars | satisfaction en dinars
gp-charge | charge d'une taxe
gp-charge-compensee | charge compensée
pr-revele | révélé préféré
pr-faible | axiome faible
pr-chaine | chaîne (d'achats) ; cycle (d'achats)
pr-fort | axiome fort
pr-indices | Laspeyres (indice de) ; Paasche (indice de)
pr-efficacite | indice d'efficacité
te-dotation | dotation ; demande nette
te-actuelle | valeur actuelle ; richesse
te-substitution | élasticité de substitution dans le temps
te-van | valeur actuelle nette
te-actualisation | actualisation ; choix stables
te-travail | revenu complet
te-complet | prix complet
tc-ensemble | production (fonction de) ; production (ensemble de)
tc-rendements | rendements d'échelle
tc-cout | coût (fonction de)
tc-substitution | élasticité de substitution (facteurs)
tc-profit | profit (fonction de)
tc-coherence | comptes cohérents
tc-court | court terme (coût et profit de)
eq-long | long terme (équilibre de)
eq-economie | économie ; équilibre (d'une économie)
eq-excedent | demande excédentaire
eq-depenses | matrice des dépenses
eq-technique | coefficients techniques ; productive (technique)
eq-representant | demande indépendante de la répartition
op-optimum | allocation réalisable ; optimum de Pareto
op-transferts | équilibre avec transferts
op-compensation | compensation (critère de)
op-social | bien-être social (fonction de)
op-envie | sans envie (allocation)
op-juges | règle de la somme ; règle du plus mal loti ; partage égal
op-atkinson | revenu équivalent ; Atkinson (indice d') ; aversion à l'inégalité
mp-information | discrimination (degrés de)
mp-deuxparties | tarif en deux parties
mp-menu | menu ; participation (contrainte de) ; incitation (contrainte d')
mp-cmt | monopsone ; coût marginal du travail
ol-reponse | meilleure réponse ; équilibre (d'un jeu)
ol-cournot | Cournot (oligopole de)
ol-herfindahl | Herfindahl et Hirschman (indice de) ; nombre équivalent
ol-bertrand | Bertrand (oligopole de)
ol-meneur | meneur ; suiveur
ol-entente | entente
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
