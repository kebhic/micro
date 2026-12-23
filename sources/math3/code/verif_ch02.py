"""Chapitre 2 : recalcule les nombres du livre en fractions exactes."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

ok = tot = 0


def v(nom, calcule, attendu, tol=0):
    global ok, tot
    c, a = np.ravel(calcule), np.ravel(attendu)
    assert c.size == a.size, nom
    for x, y in zip(c, a):
        tot += 1
        if abs(x - y) <= tol:
            ok += 1
        else:
            print("ÉCART", nom, x, y)


def resoudre(A, b):
    """Élimination de Gauss exacte, matrice carrée inversible."""
    M = [[F(x) for x in l] + [F(y)] for l, y in zip(A, b)]; n = len(M)
    for i in range(n):
        k = next(k for k in range(i, n) if M[k][i] != 0); M[i], M[k] = M[k], M[i]
        M[i] = [x / M[i][i] for x in M[i]]
        for k in range(n):
            if k != i:
                M[k] = [x - M[k][i] * y for x, y in zip(M[k], M[i])]
    return [l[-1] for l in M]


def certificat(nom, A, b, y, signe):
    """signe : 'x>=0,=' ; 'x>=0,<=' ; 'libre,<='"""
    global ok, tot
    s = [sum(F(A[i][j]) * y[i] for i in range(len(A))) for j in range(len(A[0]))]
    bon = sum(F(u) * w for u, w in zip(b, y)) < 0
    bon &= all(t == 0 for t in s) if signe.startswith("libre") else all(t >= 0 for t in s)
    if signe.endswith("<="):
        bon &= all(t >= 0 for t in y)
    r = linprog([0] * len(A[0]), bounds=(None, None) if signe.startswith("libre") else (0, None),
                **({"A_ub": A, "b_ub": b} if signe.endswith("<=") else {"A_eq": A, "b_eq": b}))
    tot += 1
    if bon and r.status == 2:
        ok += 1
    else:
        print("CERTIFICAT FAUX", nom, r.status)


al = [[2, 1], [1, 3]]
v("ex mélange", resoudre(al, [4, 7]), [1, 2]); v("ex impossible", resoudre(al, [1, 4]), [F(-1, 5), F(7, 5)])
certificat("(1,4)", al, [1, 4], [3, -1], "x>=0,=")
v("réduction", resoudre(al, [4, 5]), [F(7, 5), F(6, 5)]); v("relation", resoudre(al, [1, 1]), [F(2, 5), F(1, 5)])
mom = [[1, 1, 1], [0, 1, 2], [0, 1, 4]]
v("moments", resoudre(mom, [1, F(3, 2), F(12, 5)]), [F(-1, 20), F(3, 5), F(9, 20)])
certificat("moments", mom, [1, F(3, 2), F(12, 5)], [2, -3, 1], "x>=0,=")
certificat("atelier 320", [[2, 1], [1, 2], [-5, -4]], [100, 110, -320], [2, 1, 1], "x>=0,<=")
certificat("cycle", [[1, -1, 0], [0, 1, -1], [-1, 0, 1]], [-1, -1, 1], [1, 1, 1], "libre,<=")
# finance
fin = [[120, 90], [105, 105]]
v("prix d'état", resoudre(fin, [100, 100]), [F(10, 21)] * 2); v("option", 15 * F(10, 21), F(50, 7))
v("réplique", resoudre([[120, 105], [90, 105]], [15, 0]), [F(1, 2), F(-3, 7)]); v("coût", 50 - F(300, 7), F(50, 7))
v("dominée", resoudre([[120, 105], [105, 105]], [100, 100]), [0, F(20, 21)])
v("bornes action", [90 / F(105, 100), 120 / F(105, 100)], [F(600, 7), F(800, 7)])
# exercices
v("exo 1", resoudre(al, [5, 5]), [2, 1])
v("exo 3", resoudre(al, [6, 7]), [F(11, 5), F(8, 5)]); v("exo 3b", resoudre([[1, 1], [3, 1]], [6, 7]), [F(1, 2), F(11, 2)])
B = [[1, 3], [2, 1]]
v("exo 6", resoudre(B, [5, 5]), [2, 1]); certificat("exo 6", B, [1, 3], [2, -1], "x>=0,=")
certificat("exo 7", [[1] * 4, [0, 1, 2, 3], [0, 1, 4, 9]], [1, F(5, 2), F(32, 5)], [6, -5, 1], "x>=0,=")
certificat("exo 8", [[1, 1], [-2, -1]], [4, -9], [2, 1], "x>=0,<=")
certificat("exo 9", [[1, -1, 0], [0, 1, -1], [-1, 0, 1]], [-3, -2, 4], [1, 1, 1], "libre,<=")
certificat("exo 10", [[1, 1, 0, 0], [0, 0, 1, 1], [-1, 0, -1, 0], [0, -1, 0, -1]], [30, 20, -25, -30], [1] * 4, "x>=0,<=")
certificat("exo 11", [[1, 1], [-1, 1], [0, -1]], [4, 0, -3], [1, 1, 2], "libre,<=")
AT = [[2, 1], [1, 2]]
for nom, c, d in (("310", (5, 4), 310), ("exo 12", (3, 3), 210), ("exo 13", (1, 0), 50), ("exo 13b", (0, 1), 55), ("exo 14", (1, 1), 70), ("exo 15", (1, 3), 165)):
    v(nom, -linprog([-x for x in c], A_ub=AT, b_ub=[100, 110]).fun, d, 1e-8)
v("exo 18", [4 * 2 - 5 - 3, 4 + 5 - 9], [0, 0])
v("exo 19", resoudre([[60, 45], [52, 52]], [50, 50]), [F(35, 78), F(20, 39)]); v("exo 19 vente", 7 * F(20, 39), F(140, 39))
v("exo 20", 9 - F(50, 7), F(13, 7)); v("exo 22", [F(154, 150)], [F(77, 75)])
R3 = [[1, 1, 1], [130, 100, 80], [30, 0, 0]]
v("exo 24 faux", resoudre(R3, [1, 100, 13]), [F(13, 30), F(-1, 12), F(13, 20)])
v("exo 24 juste", resoudre(R3, [1, 100, 9]), [F(3, 10), F(1, 4), F(9, 20)])
v("exo 24 réplique", resoudre([[1, 130, 30], [1, 100, 0], [1, 80, 0]], [10, 0, 10]), [50, F(-1, 2), F(5, 6)])
v("exo 24 coût", 50 - F(100, 2) + 9 * F(5, 6), F(15, 2))
for s, a in ((1, 0), (-1, 12)):
    r = linprog([30 * s, 0, 0], A_eq=R3[:2], b_eq=[1, 100]); v("exo 23", s * r.fun, a, 1e-8)
certificat("c2", al, [3, 1], [-1, 2], "x>=0,=")
print(f"{tot} contrôles, {tot - ok} écart(s)")
