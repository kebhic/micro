"""Fabrique annexes/g-index.qmd : l'index des notions définies.

À relancer après l'ajout d'une définition : python code/index_notions.py
Chaque définition du livre (#def-...) doit figurer dans NOTIONS ;
le script s'arrête s'il en manque une ou s'il y en a une de trop.
Format : étiquette | terme ; terme (précision) ; ..."""
import re
import unicodedata
from pathlib import Path

NOTIONS = """ex-jeu | jeu
ex-dominer | domination stricte ; dominant (choix)
ex-eliminer | élimination répétée
ex-faible | domination faible
ex-croyance | croyance ; justifiable (choix)
ex-melange | mélange (de choix)
ex-rationalisable | rationalisable (choix)
ex-etapes | étapes (réfléchir à $k$)
re-nash | équilibre de Nash
re-reponse | meilleure réponse
re-potentiel | potentiel
re-ameliorations | améliorations (suite d')
re-encombrement | encombrement (jeu d')
re-entrainer | choix qui s'entraînent
re-choisir | risqué (équilibre le moins) ; préféré par tous (équilibre)
re-repere | point de repère
ts-hasard | choix au hasard ; employé (choix)
ts-equilibre | équilibre avec hasard
ts-symetrique | symétrique (jeu, équilibre)
ts-nulle | somme nulle (jeu à)
ts-prudent | valeur (d'un jeu à somme nulle) ; prudent (choix)
ts-echange | échangeables (équilibres)
ts-prix | prix au hasard
ts-reste | reste (recette du)
sg-signal | signal
sg-equilibre-signal | équilibre avec signal
sg-tirage | conseils (tirage de)
sg-correle | équilibre corrélé
sg-contradicteur | contradicteur (jeu du)
sg-regret | regret
sg-presque | presque suivi (tirage)
pf-arbre | arbre ; information parfaite
pf-plan | plan complet
pf-chemin | chemin suivi
pf-sousjeu | sous-jeu
pf-parfait | équilibre parfait
pf-ecart | écart unique
pf-lointain | lointain (qui compte peu)
pf-engagement | engagement
pf-jeu-etapes | étapes (jeu à)
rc-repete | jeu répété ; histoire
rc-moyen | patience ; gain moyen
rc-etats | règle à états
rc-donnant | donnant-donnant
rc-plancher | plancher
rc-alerte | fausse alerte
rc-passage | joueur de passage
ng-probleme | problème de partage
ng-axiomes | axiomes de Nash ; règle de partage
ng-nash | partage de Nash
ng-ks | Kalai et Smorodinsky (partage de) ; espoir (meilleur)
ng-offres | offres alternées
ng-rythme | rythme des offres
ng-option | option extérieure
sa-etats | état ; partition ; savoir
sa-commun | savoir mutuel ; savoir commun
sa-atteindre | atteindre (des états)
sa-annonce | annonce publique
sa-avis | croyances de départ ; avis
sa-pari | pari
sa-messagerie | messagerie peu sûre
sa-modele | modèle d'un jeu ; rationalité
ic-types | type ; types (jeu à)
ic-croyance | croyance d'un type
ic-plan | plan par type
ic-equilibre | équilibre bayésien
ic-seuil | règle à seuil
ic-deuxprix | vente à deux prix
ic-humeur | humeur (jeu avec)
ic-doute | petit doute
qc-ensemble | ensemble d'information
qc-croyances | croyances (en un ensemble d'information)
qc-equilibre | équilibre avec croyances
qc-tremble | main qui tremble
qc-sequentiel | équilibre séquentiel
qc-signal | jeu de signal
qc-intuitif | critère intuitif
qc-villes | chaîne avec doute
ap-foule | foule
ap-stable | stable (choix)
ap-replication | réplication
ap-fictif | jeu fictif
ap-regret | regret global
ap-suivre | suivre ses regrets
ap-erreurs | groupe qui se trompe
ap-longue | équilibre de longue durée
as-jeu | jeu de partage
as-partage | partage
as-coeur | cœur
as-emploi | emploi du temps équilibré
as-convexe | convexe (jeu)
as-valeur | valeur de Shapley
as-exigences | exigences de Shapley
as-vote | jeu de vote ; pouvoir (indice de) ; décisif (votant)"""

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
