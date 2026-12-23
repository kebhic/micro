"""Fabrique annexes/g-index.qmd : l'index des notions définies.

À relancer après l'ajout d'une définition : python code/index_notions.py
Chaque définition du livre (#def-...) doit figurer dans NOTIONS ;
le script s'arrête s'il en manque une ou s'il y en a une de trop.
Format : étiquette | terme ; terme (précision) ; ..."""
import re
import unicodedata
from pathlib import Path

NOTIONS = """
m-rarete | rareté
m-possibilites | ensemble des possibilités ; frontière des possibilités
m-cout | coût d'opportunité
m-bien | bien
m-echange | échange volontaire ; taux d'échange
m-reserve | taux de réserve
m-taux | système de taux d'échange
m-arbitrage | arbitrage ; cycle ; système cohérent
m-prixrel | prix relatif
m-numeraire | numéraire
m-marche | marché
od-demande | demande
od-inverse | demande inverse
od-agregee | demande agrégée
od-offre | offre ; offre inverse
od-equilibre | équilibre du marché ; prix d'équilibre ; quantité d'équilibre
od-exces | demande excédentaire ; pénurie ; excédent
od-court | règle du côté court
od-statique | statique comparative
od-plafond | prix plafond ; prix plancher
od-taxe | taxe unitaire ; subvention unitaire ; coin fiscal
el-relative | variation relative
el-arc | élasticité d'arc
el-point | élasticité-prix de la demande
el-vocab | demande élastique, inélastique
el-recette | recette ; dépense
el-marginale | recette marginale (par rapport au prix)
el-revenu | élasticité-revenu ; bien normal ; bien inférieur ; bien de nécessité ; bien de luxe
el-croisee | élasticité croisée ; biens substituables ; biens complémentaires
el-offre | élasticité de l'offre
el-incidence | incidence d'une taxe
co-panier | panier ; ensemble de consommation
co-ordre | comparaison terme à terme
co-budget | ensemble budgétaire ; droite de budget
co-preference | préférence ; préférence stricte ; indifférence ; préférence rationnelle
co-monotone | préférence monotone
co-convexe | préférence convexe
co-continue | préférence continue
co-utilite | utilité (fonction d')
co-ci | courbe d'indifférence
co-quasiconcave | quasi-concave (fonction)
co-substituts | substituts parfaits
co-complements | compléments parfaits
co-cd | Cobb–Douglas (utilité)
co-quasilineaire | quasi-linéaire (utilité)
ch-choix | meilleur choix
ch-interieur | choix intérieur ; choix en coin
ch-phi | utilité le long de la droite de budget
ch-tms | taux marginal de substitution (TMS)
ch-um | utilité marginale
ch-demande | demande individuelle
ch-indirecte | utilité indirecte
ef-expansion | chemin d'expansion du revenu
ef-engel | Engel (courbe d')
ef-prixconso | courbe prix-consommation ; courbe de demande
ef-giffen | bien ordinaire ; Giffen (bien de)
ef-compense | revenu compensé (Slutsky)
ef-slutsky | Slutsky (décomposition de) ; effet de substitution ; effet de revenu ; panier compensé
ef-hicks | revenu compensé (Hicks) ; Hicks (compensation de)
ef-travail | loisir
ef-laspeyres | indexation ; Laspeyres (indice de)
pr-production | fonction de production
pr-productivites | productivité moyenne ; productivité marginale
pr-decroissants | rendements factoriels décroissants
pr-isoquante | isoquante
pr-tmst | taux marginal de substitution technique (TMST)
pr-rendements | rendements d'échelle
pr-cout | fonction de coût ; besoin en travail
pr-cm | coût marginal
pr-opportunite | coût d'opportunité (d'une ressource) ; coût économique ; coût irrécupérable
pr-couts | coût fixe ; coût variable ; coût moyen
pr-echelle | échelle efficace
pr-clt | coût de long terme ; demandes de facteurs ; isocoût (droite d')
of-profit | profit ; recette (d'une entreprise)
of-preneur | preneur de prix
of-rm | recette moyenne ; recette marginale (d'un preneur de prix)
of-gain | gain à produire
of-seuils | seuil de fermeture ; seuil de rentabilité
of-offre | offre individuelle de court terme
of-vpm | valeur de la productivité marginale ; demande de travail
of-branche | branche ; offre de la branche ; équilibre de court terme
of-lt | libre entrée ; équilibre de long terme
of-offrelt | offre de long terme
of-croissants | branche à coûts croissants
of-rente | rente
su-dap | disposition à payer
su-individuel | surplus d'un acheteur
su-pd | prix de demande
su-sc | surplus du consommateur
su-ps | prix d'offre
su-sp | surplus du producteur
su-w | surplus total
su-perte | perte sèche
su-transfert | transfert
su-rationnement | rationnement
su-compensation | compensation potentielle
su-pondere | surplus pondéré
mo-monopole | monopole
mo-rm | recette marginale (d'un monopole)
mo-pouvoir | pouvoir de marché
mo-marge | taux de marge ; Lerner (indice de)
mo-discrimination | discrimination par les prix
mo-deuxparties | tarif en deux parties ; abonnement
mo-barriere | barrière à l'entrée
mo-naturel | monopole naturel
mo-monopsone | monopsone
mo-prixcm | prix au coût marginal
mo-prixmoyen | prix au coût moyen
ec-dotation | dotation
ec-allocation | allocation réalisable
ec-boite | Edgeworth (boîte d')
ec-lentille | allocation acceptable ; lentille
ec-domination | domination
ec-pareto | Pareto (optimum de)
ec-contrats | courbe des contrats
ec-equilibre | équilibre concurrentiel
ec-exces | demande excédentaire (d'un bien, à l'échange)
ec-coalition | coalition ; blocage
ec-coeur | cœur
df-ext | externalité
df-couts | coût privé ; dommage marginal ; coût social
df-ws | surplus social
df-taxe | taxe corrective
df-permis | norme ; permis échangeables
df-droit | droits (attribution des) ; coûts de transaction
df-rival | rivalité ; exclusion
df-public | bien public
df-contrib | contributions volontaires (équilibre des)
df-clandestin | passager clandestin
df-libre | accès libre
df-info | information asymétrique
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
