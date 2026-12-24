"""Fabrique annexes/g-index.qmd : l'index des notions définies.

À relancer après l'ajout d'une définition : python code/index_notions.py
Chaque définition du livre (#def-...) doit figurer dans NOTIONS ;
le script s'arrête s'il en manque une ou s'il y en a une de trop.
Format : étiquette | terme ; terme (précision) ; ..."""
import re
import unicodedata
from pathlib import Path

NOTIONS = """rc-regle | menu (d'options) ; règle de choix
rc-meilleurs | classement (règle issue d'un)
rc-faible | axiome faible (choix)
rc-alphabeta | contraction ; expansion
rc-maximal | option maximale ; cycle (de préférences)
rc-seuil | seuil (préférence à)
rc-chemin | indépendance du chemin
rc-proba | règle probabiliste ; régularité
rc-luce | Luce (axiome de)
rc-population | population de classements
af-expliquer | ticket ; expliquer (des achats)
af-revele | révélé au moins aussi bon ; révélé meilleur
af-garp | axiome généralisé
af-ecarts | écart (entre tickets)
af-inegalites | Afriat (inégalités d')
af-compatible | panier compatible
ig-reguliere | demande régulière
ig-depense | dépense (passant par une situation)
ig-tour | tour complet
ig-expliquer | expliquer (une demande)
ig-etalon | revenu étalon
ig-aids | système presque idéal
ue-loterie | loterie
ue-melange | mélange (de loteries)
ue-petersbourg | Saint-Pétersbourg (jeu de)
ue-axiomes | continuité (axiome) ; indépendance (axiome)
ue-chance | chance équivalente
ue-esperee | utilité espérée
ue-ecart | écart (entre loteries)
ar-equivalent | équivalent certain ; prime de risque
ar-aversion | aversion au risque
ar-mesures | aversion absolue ; aversion relative
ar-prudente | prudente (personne plus)
ar-assurance | contrat d'assurance
ar-placement | placement risqué
ar-independants | risques indépendants
cr-repartition | fonction de répartition
cr-ordre1 | dominance d'ordre 1
cr-eclatement | éclatement
cr-ordre2 | aire cumulée ; dominance d'ordre 2
cr-forme | forme (lois de même)
cr-epargne | précaution (épargne de)
cr-kimball | mesure de précaution ; prime de précaution
sp-acte | état ; événement ; acte
sp-prix | prix de pari ; cohérence (de prix)
sp-aa | acte à loteries
sp-axiomes | monotonie (axiome)
sp-sure | chose sûre (principe de la)
sp-faibles | indépendance faible ; goût du mélange
sp-pire | pire cas (utilité du)
sp-inaction | prix d'achat ; prix de vente
mc-partage | ressources ; partage
mc-efficace | partage efficace
mc-tolerance | tolérance au risque
mc-contingent | marché contingent ; prix d'état
mc-equilibre | équilibre (de marchés contingents)
mc-densite | rareté
mc-tenable | entente tenable
ti-complet | marché complet
ti-equilibre | équilibre de titres
ti-ajustee | probabilité ajustée
ti-strategie | arbre ; stratégie autofinancée
ti-options | option d'achat ; option de vente
ti-beta | rendement ; bêta
ti-financement | dette ; action
ti-contraint | efficacité avec les titres présents
bc-bien | bien collectif
bc-tms | taux marginal de substitution
bc-dons | équilibre de dons
bc-accord | consommation qui va avec
bc-lindahl | Lindahl (équilibre de)
bc-instruments | règle de prix ; règle de quantité
bc-mecanisme | mécanisme ; stratégie dominante
bc-clarke | Clarke (mécanisme de) ; pivot
in-nette | valeur nette de rente ; régulière (loi)
in-menu | menu (de formules) ; participation (menu) ; rente
in-nettetype | valeur nette de rente (d'un type)
in-cadre | valeurs privées
in-quatre | enchère montante ; enchère descendante ; premier prix (enchère au) ; second prix (enchère au)
in-equilibre | équilibre d'offres
in-vente | paiement moyen
in-reserve | prix de réserve
ff-contrat | contrat ; participation (contrat)
ff-incitation | incitation
ff-secret | coût du secret
ff-indice | indice d'effort ; rapport de vraisemblance
ff-information | information sur l'effort
ff-lineaire | contrat linéaire ; part
ff-limitee | responsabilité limitée
ff-franchise | franchise"""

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
