"""Tests de micro2.py : chaque valeur attendue est calculée à la main dans le livre.
À lancer depuis ce dossier : python test_micro2.py"""
import numpy as np
from micro2 import *

n = 0
def verifie(nom, obtenu, attendu, tol=1e-6):
    global n
    a = np.hstack([np.ravel(v) for v in obtenu]) if isinstance(obtenu, (tuple, list)) else np.ravel(obtenu)
    assert np.allclose(a, attendu, atol=tol, rtol=0), (nom, a)
    n += 1
p = np.array([30., 60, 100])
verifie("demande (ch. 2)", demande([1, 1, 1], [0, 0, 0], p, 1800), [20, 10, 6])
S = slutsky(lambda p, m: demande([1, 1, 1], [0, 0, 0], p, m), p, 1800)
verifie("Slutsky (ch. 4)", S, [-4/9, 1/9, 1/15, 1/9, -1/9, 1/30, 1/15, 1/30, -1/25], 1e-5)
verifie("trois tests (ch. 4)", juger(S, p), [0, 0, 0], 1e-5)
tourne = lambda p, m: m * p[[1, 2, 0]] / (p * p.sum())
verifie("asymétrie (ch. 4)", juger(slutsky(tourne, np.ones(3), 9), np.ones(3))[1], 3, 1e-5)
verifie("mesures (ch. 5)", mesures(lambda s, m: m / (2 * s), 30, 43.2, 1200), [200, 600 * np.log(1.44), 240], 1e-3)
p2, x2 = [[30, 60], [60, 30]], [[10, 15], [15, 10]]
p3, x3 = [[10, 20, 30], [30, 10, 20], [20, 30, 10]], [[2, 1, 2], [2, 2, 1], [1, 2, 2]]
verifie("efficacité (ch. 6)", (efficacite(p2, x2), efficacite(p3, x3)), [.875, .9])
verifie("profit (ch. 8)", test_profit([[8, 1, 1], [8, 4, 1]], [[32, -64, -64], [16, -8, -32]]), 1)
verifie("artisan (ch. 8)", test_profit([[10, 5], [10, 4]], [[20, -10], [22, -13]]), 0)
parts = [[.6, .2, .2], [.4, .4, .2], [.4, .2, .4]]
verifie("marchés (ch. 9)", marches(parts, [100, 50, 25]), [.5, .25, .25, 1, 1, 2])
verifie("Leontief (ch. 9)", leontief([[.2, .3], [.4, .1]], [1.2, .3], [10, 20]), [2, 1, 25, 100 / 3])
verifie("Atkinson (ch. 10)", (atkinson([10, 40], 1), atkinson([10, 40], 2)), [.2, .36])
verifie("menu (ch. 11)", menu(2, 1, 8, 12, 2), [4, 24, 10, 54, 66])
verifie("exclusion (ch. 11)", menu(2, 3, 8, 12, 2)[0], 0)
verifie("Cournot (ch. 12)", cournot([30, 45], 120), [65, 35, 20, 65 / 121])
verifie("vendeur absent (ch. 12)", cournot([10, 20, 60], 120)[1], [40, 30, 0])
print(n, "tests réussis")
