"""Tests de micro1.py : chaque valeur attendue est calculée à la main
dans le livre. À lancer depuis ce dossier : python test_micro1.py"""
from micro1 import (elasticite, equilibre, monopole, perte, surplus,
                    taxe)

n = 0


def verifie(nom, obtenu, attendu, tol=1e-3):
    global n
    ok = all(abs(o - a) < tol for o, a in zip(obtenu, attendu, strict=True))
    if not ok:
        raise SystemExit(f"{nom} : obtenu {list(obtenu)}")
    n += 1


def D(p): return 120 - 2 * p
def S(p): return -30 + 3 * p
def PD(q): return 60 - q / 2
def PS(q): return 10 + q / 3
def C(q): return 600 + 10 * q + q**2 / 6


verifie("équilibre (ch. 2)", equilibre(D, S, 10, 60).values(), (30, 60))
verifie("taxe (ch. 2, 3)", taxe(D, S, 10, 20, 60).values(),
        (36, 26, 48, 480))
verifie("élasticités (ch. 3)", (elasticite(D, 30), elasticite(S, 30)),
        (-1, 1.5))
verifie("surplus (ch. 9)", surplus(PD, PS, 60, 30).values(),
        (900, 600, 1500))
verifie("perte d'une taxe (ch. 9)", (perte(PD, PS, 48, 60),), (60,))
verifie("monopole (ch. 10)", monopole(PD, C, 119).values(),
        (37.5, 41.25, 337.5))
verifie("perte du monopole (ch. 10)", (perte(PD, PS, 37.5, 60),),
        (210.9375,))
print(n, "tests réussis")
