"""Chapitre 3 : recalcule les nombres du livre à partir des énoncés."""
from itertools import combinations
import numpy as np
from scipy.optimize import linprog, minimize_scalar

ok = tot = 0


def v(nom, c, a, tol=6e-3):
    global ok, tot
    c, a = np.ravel(c).astype(float), np.ravel(a).astype(float)
    tot += a.size
    if c.size == a.size and (np.abs(c - a) <= tol).all():
        ok += a.size
    else:
        print("ÉCART", nom, c, a)


def sommets(A, b):
    """Points extrêmes de {Ax <= b}, triés."""
    A, b = np.array(A, float), np.array(b, float); S = set()
    for I in combinations(range(len(A)), A.shape[1]):
        M = A[list(I)]
        if abs(np.linalg.det(M)) > 1e-9:
            x = np.linalg.solve(M, b[list(I)])
            if (A @ x <= b + 1e-9).all():
                S.add(tuple(float(t) for t in np.round(x, 6) + 0.0))
    return sorted(S)


def poids(P, x):
    """x est-il dans l'enveloppe convexe des points P ?"""
    P = np.array(P, float)
    return linprog([0] * len(P), A_eq=np.vstack([P.T, np.ones(len(P))]), b_eq=[*x, 1]).status == 0


def efficacite(X, x0):
    X = np.array(X, float); x0 = np.array(x0, float); J = len(X)
    return linprog([1] + [0] * J, A_ub=np.c_[-x0, X.T], b_ub=np.zeros(len(x0)),
                   A_eq=[[0] + [1] * J], b_eq=[1]).fun


AT = [[2, 1], [1, 2], [-1, 0], [0, -1]]; bT = [100, 110, 0, 0]
S = np.array(sommets(AT, bT))
v("atelier", S, [(0, 0), (0, 55), (30, 40), (50, 0)]); v("marges", S @ [5, 4], [0, 220, 310, 250]); v("coude", S @ [2, 1], [0, 55, 100, 100])
v("(20,25)", 8/55 * np.zeros(2) + 2/5 * np.array([50, 0]) + 5/11 * np.array([0, 55]), [20, 25]); v("somme", 8/55 + 2/5 + 5/11, 1)
t = np.linspace(0, 2 * np.pi, 100001)
ell = lambda r2, k: np.c_[np.sqrt(r2) * np.cos(t), np.sqrt(r2 / k) * np.sin(t)]
v("deux usines", [(ell(2500, 1) @ [3, 4]).max(), (ell(1300, 4) @ [3, 4]).max()], [250, 130])
cout = lambda w, r, K: minimize_scalar(lambda L: w * L + r * K(L), bounds=(1e-6, 1e3), method="bounded", options={"xatol": 1e-10})
for w, r in ((1, 1), (1, 4), (4, 1), (9, 1), (1, 2)):
    v("Cobb", cout(w, r, lambda L: 100 / L).fun, 20 * np.sqrt(w * r))
v("facteurs (1,4)", cout(1, 4, lambda L: 100 / L).x, 20); L = np.linspace(0, 100, 1000001)
v("profit", (12 * np.sqrt(L) - 2 * L).max(), 18); v("profit L", L[(12 * np.sqrt(L) - 2 * L).argmax()], 9)
ag = [(1, 4), (4, 1)]
v("eff", [efficacite(ag + [a], a) for a in ((3, 3), (2, 5), (5, 1))], [5/6, 5/7, 1])
# exercices
T = [(0, 0), (4, 0), (0, 4)]; v("exo 1", [poids(T, (1, 2)), poids(T, (3, 2))], [1, 0])
v("exo 2", .5 * np.array([2, 0]) + .25 * np.array([2, 2]), [1.5, .5])
v("exo 4", [400 - 40/3 * 10, 400 - 20 * 10, 300 - 10 * 10, 400 - 40/3 * 30], [266.67, 200, 200, 0])
S5 = np.array(sommets([[30, 60], [1, 0], [-1, 0], [0, -1]], [1200, 25, 0, 0])); v("exo 5", S5, [(0, 0), (0, 20), (25, 0), (25, 7.5)]); v("exo 5 max", S5 @ [1, 3], [0, 60, 25, 47.5])
S8 = np.array(sommets([[1, 1, 1], [1, 0, 0], [-1, 0, 0], [0, -1, 0], [0, 0, -1]], [10, 4, 0, 0, 0])); v("exo 8", [len(S8), (S8 @ [3, 2, 1]).max()], [6, 24])
v("exo 10", max(np.dot((2, -1), s) for s in ((0, 0), (4, 0), (0, 3), (4, 3))), 8); v("exo 11", (ell(100, 4) @ [3, 8]).max(), 50)
v("exo 14", [(S @ [6, 4]).max(), (S @ [9, 4]).max(), 310 + 4 * 30], [340, 450, 430])
v("exo 16", [min(10 * 1, 5 * 1), min(10 * 1, 5 * 3)], [5, 10])
v("exo 17", cout(1, 4, lambda L: 1 + 1 / (L - 1) if L > 1 else 1e9).fun, 1 + 4 + 2 * 2)
v("exo 18", cout(2, 3, lambda L: (1 - np.sqrt(L))**2 if L < 1 else 0).fun, 6/5)
# problème de synthèse
F = [[-1, -1], [-1, -4], [-4, -1], [-9, -1], [-1, 0], [0, -1]]; g = [-20, -40, -40, -60, 0, 0]
E = np.array(sommets(F, g)); v("synthèse ext", E, [(0, 60), (4, 24), (20/3, 40/3), (40/3, 20/3), (40, 0)], 1e-4)
O = np.array([(10, 10), (20, 5), (5, 20), (10/3, 30)]); W = np.array([(1, 1), (1, 4), (4, 1), (9, 1)])
v("coûts", [w @ x for w, x in zip(W, O)], [20, 40, 40, 60]); v("cohérence", [(O @ w).min() for w in W], [20, 40, 40, 60])
v("bornes", [(E @ [1, 2]).min(), (O @ [1, 2]).min(), 20 * np.sqrt(2)], [26.67, 30, 28.28])
v("facture fausse", [np.dot((4, 1), (8, 8)), np.dot((1, 1), (8, 8))], [40, 16])
print(f"{tot} nombres recalculés, {tot - ok} écart(s)")
