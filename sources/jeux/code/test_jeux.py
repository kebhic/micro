"""Tests de jeux.py : chaque valeur attendue est calculée à la main dans le livre.
À lancer depuis ce dossier : python test_jeux.py"""
import numpy as np
from jeux import *

n = 0
def plat(o): return np.hstack([plat(v) for v in o]) if isinstance(o, (tuple, list)) and len(o) else np.ravel(np.asarray(o, float))
def verifie(nom, obtenu, attendu, tol=1e-6):
    global n
    a = plat(obtenu)
    assert a.shape == np.shape(attendu) or np.size(attendu) == a.size, (nom, a)
    assert np.allclose(a, attendu, atol=tol, rtol=0), (nom, a)
    n += 1
verifie("programme (Math. 3)", programme([2, 3], [[1, 1], [1, 3]], [4, 6]), [9, 3, 1, 1.5, .5])
verifie("quatre coups (ch. 1)", eliminer([[4, 6, 1], [1, 3, 3], [2, 2, 0]], [[4, 6, 1], [5, 1, 0], [5, 1, 6]]), [0, 1])
abc = [[4, 0], [0, 4], [1, 1]]
verifie("mélange (ch. 1)", eliminer(abc, [[3, 1], [1, 0], [0, 5]]), [0, 0])
verifie("domine (ch. 1)", [domine(abc, 2), domine(np.sqrt(abc), 2)], [1, 0])
verifie("neuf cases (ch. 2)", purs([[3, 1, 2], [1, 4, 0], [2, 3, 1]], [[2, 0, 3], [1, 2, 1], [4, 1, 0]]), [0, 2, 1, 1])
geste = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]]); verifie("gestes (ch. 2)", len(purs(geste, -geste)), 0)
but = np.array([[50, 90], [80, 60]])
verifie("pénalty (ch. 3)", valeur(but), [70, 1/3, 2/3, .5, .5], 1e-5)
P = np.array([[0, -1, 2], [1, 0, -1], [-2, 1, 0]]); verifie("pierre double (ch. 3)", valeur(P), [0, .25, .5, .25, .25, .5, .25], 1e-5)
verifie("pierre double, équilibres", equilibres(P, -P), [.25, .5, .25, .25, .5, .25], 1e-5)
verifie("soirée (ch. 3)", equilibres([[2, 0], [0, 1]], [[1, 0], [0, 2]]), [1, 0, 1, 0, 0, 1, 0, 1, 2/3, 1/3, 1/3, 2/3], 1e-5)
C = np.array([[6, 2], [7, 0]]); verifie("carrefour (ch. 4)", correle(C, C.T), [.5, .25, .25, 0, 5.25, 5.25])
bo = np.array([[3, 0], [5, 1]]); verifie("boulangers (ch. 4)", correle(bo, bo.T)[1], [1, 1])
def entree(cout, aide): return noeud(1, dehors=fin(0, 8 - cout), entrer=noeud(2, partager=fin(3, 3 - cout), casser=fin(-2, 1 - cout + aide)))
verifie("entrée (ch. 5)", remonter(entree(0, 0))[0], [3, 3])
verifie("machines (ch. 5)", remonter(noeud(2, rien=entree(0, 0), machines=entree(2, 3)))[0], [0, 6])
t = lambda j, f, D: [tient(j, f, d, bo, bo.T)[0] for d in D]
verifie("rancune (ch. 6)", t([(0, 0), (1, 1)], lambda e, x, y: int(e == 1 or x + y > 0), (.49, .5, .9)), [0, 1, 1])
verifie("deux jours (ch. 6)", t([(0, 0), (1, 1), (1, 1)], lambda e, x, y: int(x + y > 0) if e == 0 else (2, 0)[e - 1], (.6, .62)), [0, 1])
verifie("donnant-donnant (ch. 6)", t([(0, 0), (0, 1), (1, 0), (1, 1)], lambda e, x, y: 2*y + x, (.5, .7, .9)), [0, 0, 0])
ident = lambda x: x
verifie("Nash (ch. 7)", partage_nash(ident, np.sqrt), 200/3, 1e-3)
verifie("désaccord (ch. 7)", partage_nash(ident, ident, (20, 0)), 60, 1e-3)
verifie("offres (ch. 7)", [offres(.9, .9, k) for k in (1, 2, 3, 4)] + [offres(.95, .9), offres(.9, .9)], [100, 10, 91, 18.1, 10/.145, 100/1.9])
verifie("offres, patiences inégales", offres(.95, .9, 400), offres(.95, .9))
P1, P2 = [{1, 2, 3}, {4, 5, 6}, {7, 8, 9}], [{1, 2, 3, 4}, {5, 6, 7, 8}, {9}]
verifie("étages (ch. 8)", [len(etages(range(1, 9), [P1, P2], m)) for m in range(5)], [8, 6, 4, 3, 0])
verifie("atteint (ch. 8)", sorted(atteint(1, [P1, P2])), range(1, 10))
U = np.zeros((2, 1, 2, 3))
for k in range(2):
    for a in range(2):
        for b in range(3): U[k, 0, a, b] = float(a == k) if b in (2, a) else .5
A, B, X, Y = bayes(U, U, [[.5], [.5]]); verifie("vote (ch. 9)", [A[X.index((0, 1))], purs(A, B)], [.75, .75, 1, 1, 2])
u, w = np.zeros((2, 2, 2)), np.zeros((2, 2, 2))
for k, g, a in product(range(2), repeat=3): u[k, g, a] = (k == g) + 2*(a == 0); w[k, g, a] = k == a
verifie("petit déjeuner (ch. 10)", signal(u, w, [.9, .1]), [0, 0, 0, 1, 1, 1, 1, 0])
fc = [[-1, 4], [0, 2]]; verifie("faucons (ch. 11)", [repliquer(fc, [.1, .9], T)[0] for T in (1, 2, 5)], [.31, .49, .65], .005)
z = regrets(but, 10000); verifie("regrets (ch. 11)", [z[0][0], z[1][0], z[2]], [.33, .51, .11], .005)
def paires(a, b, c, t): return lambda S: t if len(S) == 3 else {(0, 1): a, (0, 2): b, (1, 2): c}.get(tuple(S), 0)
verifie("villages (ch. 12)", [coeur(3, paires(60, 40, 30, 90))[1], coeur(3, paires(60, 50, 40, 70))[1]], [90, 75])
verifie("subvention (ch. 12)", coeur(3, paires(60, 50, 40, 70))[2], [35, 25, 15])
taxi = lambda S: max([(6, 12, 42)[i] for i in S], default=0); gants = lambda S: 12 if 0 in S and len(S) > 1 else 0
verifie("Shapley (ch. 12)", [shapley(3, taxi), shapley(3, gants), shapley(3, paires(60, 40, 30, 90))], [2, 5, 35, 8, 2, 2, 110/3, 95/3, 65/3], 1e-5)
verifie("gants, cœur (ch. 12)", coeur(3, gants), [0, 12, 12, 0, 0])
def vote(v, q): return lambda S: int(sum(v[i] for i in S) >= q)
verifie("vote pondéré (ch. 12)", [shapley(3, vote((50, 49, 1), 51)), shapley(6, vote((4, 4, 4, 2, 2, 1), 12))], [2/3, 1/6, 1/6, 7/30, 7/30, 7/30, .15, .15, 0], 1e-5)
print(n, "tests réussis")
