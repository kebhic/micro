"""Ordre des énoncés : quelle démonstration s'appuie sur quel énoncé ?
Signale les appels à un énoncé placé plus loin, et tout cercle.
À lancer depuis le dossier du livre : python code/graphe_enonces.py"""
import re
from pathlib import Path

racine = Path(__file__).resolve().parent.parent
fichiers = sorted((racine / "chapitres").glob("ch*.qmd")) + [racine / "annexes" / "a-admis.qmd"]
T = "\n".join(f.read_text("utf-8") for f in fichiers)
GENRE = "thm|prp|lem|cor"
enonces = [(m[1], m.start()) for m in re.finditer(r"\{#((?:%s)-[\w-]+)\}" % GENRE, T)]
place = dict(enonces)
arcs, sans = {}, []
for i, (e, p) in enumerate(enonces):
    fin = enonces[i + 1][1] if i + 1 < len(enonces) else len(T)
    d = T.find("{.proof}", p, fin)
    if d < 0:
        sans.append(e); arcs[e] = set(); continue
    preuve = T[d:T.find("\n:::", d)]
    arcs[e] = set(re.findall(r"@((?:%s)-[\w-]+)" % GENRE, preuve)) & set(place)
avant = [(e, f) for e in arcs for f in arcs[e] if place[f] > place[e]]
etat, cercles = {}, []


def visiter(e, chemin):
    if etat.get(e) == 1:
        cercles.append(chemin + [e]); return
    if etat.get(e) == 2:
        return
    etat[e] = 1
    for f in arcs[e]:
        visiter(f, chemin + [e])
    etat[e] = 2


for e in arcs:
    visiter(e, [])
print(len(enonces), "énoncés ;", sum(map(len, arcs.values())), "appels")
print("sans démonstration :", sans)
print("appels vers l'avant :", avant)
print("cercles :", cercles)
