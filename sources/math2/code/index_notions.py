"""Fabrique annexes/g-index.qmd : l'index des notions définies.

À relancer après l'ajout d'une définition : python code/index_notions.py
Chaque définition du livre (#def-...) doit figurer dans NOTIONS ;
le script s'arrête s'il en manque une ou s'il y en a une de trop.
Format : étiquette | terme ; terme (précision) ; ..."""
import re
import unicodedata
from pathlib import Path

NOTIONS = """
rs-valabs | valeur absolue ; distance (entre deux nombres)
rs-majorant | majorant ; minorant ; bornée (partie de R) ; maximum, minimum (d'un ensemble)
rs-sup | borne supérieure ; borne inférieure
rs-denombrable | dénombrable (ensemble)
rs-suite | suite réelle
rs-limite | limite d'une suite ; convergence d'une suite
rs-infini | limite infinie
rs-monotone | suite monotone
rs-recurrente | suite récurrente ; point fixe
rs-soussuite | sous-suite ; valeur d'adhérence
rs-cauchy | Cauchy (suite de)
fv-continuite | continuité
fv-limite | limite d'une fonction
fv-reciproque | fonction réciproque
fv-maximum | maximum, minimum (d'une fonction) ; extremum
fv-derivee | dérivée
fv-elasticite | élasticité
fv-local | maximum local
fv-c1 | classe C1, C2, Cn (fonction de)
fv-newton | Newton (méthode de)
fv-convexe | convexe (fonction) ; concave (fonction)
in-sommes | subdivision ; somme inférieure, supérieure
in-integrale | intégrale ; intégrable (fonction)
in-primitive | primitive
in-ln | logarithme népérien
in-exp | exponentielle ; e (nombre)
in-puissance | puissance réelle
in-taux | taux de croissance instantané
in-generalisee | intégrale généralisée
tp-norme | norme ; distance (dans Rn)
tp-usuelles | norme euclidienne ; norme du maximum ; norme de la somme
tp-limite | convergence dans Rn
tp-boule | boule ouverte
tp-ouvert | ouvert ; fermé
tp-interieur | intérieur ; adhérence ; frontière
tp-dense | dense (partie)
tp-compact | compact ; bornée (partie de Rn)
tp-somme | somme de deux ensembles
tp-connexe | connexe
tp-recouvrement | recouvrement ouvert
cn-continuite | continuité (à plusieurs variables)
cn-limite | limite d'une fonction (à plusieurs variables)
cn-reciproque | image directe ; image réciproque
cn-valeur | utilité indirecte ; demande
cn-chemin | chemin ; connexe par arcs
cn-uniforme | continuité uniforme
cn-lipschitz | lipschitzienne (fonction)
cn-double | intégrale double
df-partielle | dérivée partielle
df-direction | dérivée dans une direction
df-differentiable | différentiable (fonction) ; gradient ; différentielle
df-c1 | classe C1 (à plusieurs variables)
df-jacobienne | jacobienne (matrice)
df-hessienne | hessienne (matrice)
df-critique | point critique ; col ; maximum local (à plusieurs variables)
df-descente | gradient (méthode du)
im-implicite | fonction implicite
im-statique | statique comparative
im-homogene | homogène (fonction) ; cône
im-homothetique | homothétique (fonction)
im-suivi | prévision et correction
cc-concave | concave (fonction, à plusieurs variables) ; convexe (fonction, à plusieurs variables)
cc-hypographe | hypographe
cc-quasi | quasi-concave (fonction) ; quasi-convexe (fonction)
cc-niveau | ensemble de niveau supérieur
cc-valeur | profit maximal ; dépense minimale
op-contrainte | maximum sous contrainte
op-lagrangien | lagrangien ; multiplicateur
op-saturee | contrainte saturée
op-kkt | KKT (conditions) ; écarts complémentaires
em-distance | espace métrique ; distance (dans un espace métrique) ; inégalité triangulaire
em-uniforme | norme uniforme ; convergence uniforme
em-vocabulaire | boule fermée ; ouvert, fermé (d'un espace métrique)
em-complet | complet (espace) ; Cauchy (suite de, dans un espace métrique)
em-contraction | contraction ; point fixe (dans un espace métrique)
em-bellman | Bellman (opérateur de) ; état ; facteur d'escompte
co-correspondance | correspondance ; graphe (d'une correspondance) ; image (par une correspondance)
co-hcs | hémicontinuité supérieure (hcs)
co-hci | hémicontinuité inférieure (hci) ; continuité (d'une correspondance)
co-semi | semi-continue (fonction)
pf-fixe | point fixe (d'une correspondance)
pf-simplexe | simplexe ; coordonnées barycentriques
pf-decoupage | découpage (d'un triangle)
pf-coloriage | coloriage admissible
pf-nash | équilibre entre deux joueurs
pf-excedent | demande excédentaire ; prix d'équilibre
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
