"""Tests de math3.py : chaque valeur attendue est calculée à la main
dans le livre. À lancer depuis ce dossier : python test_math3.py"""
import numpy as np
from math3 import (candidats, farkas, mineurs, portes, programme,
                   projeter_budget, runge, sommets, tatonner)

n = 0


def verifie(nom, obtenu, attendu, tol=1e-6):
    global n
    obtenu = np.ravel(np.asarray(obtenu, dtype=float))
    assert np.allclose(obtenu, attendu, rtol=0, atol=tol), (nom, obtenu)
    n += 1


verifie("projection (ch. 1)", projeter_budget([20, 30], [30, 60], 1200), [12, 14])
verifie("trois biens (ch. 1)", projeter_budget([10, 2, 8], [2, 2, 1], 20), [6.8, 0, 6.4])
A = [[2, 1], [1, 3]]
verifie("Farkas, oui (ch. 2)", farkas(A, [4, 7])[1], [1, 2])
verifie("Farkas, non (ch. 2)", farkas(A, [1, 4])[1], [0.3, -0.1])
G, b = [[2, 1], [1, 2], [-1, 0], [0, -1]], [100, 110, 0, 0]
verifie("sommets (ch. 3)", sommets(G, b) @ np.array([5, 4]), [0, 220, 310, 250])
verifie("candidats (ch. 5)", len(candidats(2 * np.eye(2), [0, 0], G, b)), 6)
x, l = candidats(-0.1 * np.eye(2), [8, 8], G, b)[0]
verifie("marges (ch. 10)", [*x, *l], [30, 40, 2, 1, 0, 0])
verifie("mineurs (ch. 6)", mineurs([1, 1, 1], 1 - np.eye(3)), [2, -3])
z = lambda l: max(0, 60 - 1.5 * l) + max(0, 60 - 3 * l) - 60
verifie("tâtonnement (ch. 7)", tatonner(z, 0, 0.4, 100)[-1], 40 / 3)
x, y, v = programme(G[:2], b[:2], [5, 4])
verifie("programme (ch. 8)", [*x, *y, v], [30, 40, 2, 1, 310])
beale = [[1/4, -60, -1/25, 9], [1/2, -90, -1/50, 3], [0, 0, 1, 0]]
verifie("Beale (ch. 8)", programme(beale, [0, 0, 1], [3/4, -150, 1/50, -6])[2], 0.05)
M = np.array([[5, 4, 3, 2], [2, 3, 4, 5], [2] * 4, [1] * 4])


def part(k):
    d = np.flatnonzero(M @ k < 10 * np.array(k))
    return int(d[0]) if len(d) else int(np.flatnonzero(k)[0])


verifie("portes (ch. 9)", portes(part, 4, 1000)[1], 1515)


def scarf(p):
    r = p / (p + np.roll(p, -1))
    return r + np.roll(r, 1) - 1


p = runge(scarf, [1.2, 1.05, 0.75], 0.1, 600)
verifie("Scarf (ch. 10)", [p @ p, p.prod()], [3.105, 0.945], 1e-5)
print(n, "tests réussis")
