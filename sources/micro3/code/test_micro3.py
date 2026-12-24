"""Tests de micro3.py : chaque valeur attendue est calculée à la main dans le livre.
À lancer depuis ce dossier : python test_micro3.py"""
import numpy as np
from micro3 import *

n = 0
def verifie(nom, obtenu, attendu, tol=1e-6):
    global n
    a = np.hstack([np.ravel(v) for v in obtenu]) if isinstance(obtenu, (tuple, list)) else np.ravel(obtenu)
    assert np.allclose(a, attendu, atol=tol, rtol=0), (nom, a)
    n += 1
p, x = [[30, 60], [60, 30], [40, 40]], [[20, 10], [10, 20], [18, 18]]
verifie("Afriat (ch. 2)", afriat(p, x), [-240, -240, 0, 1, 1, 1])
verifie("cycle (ch. 2)", generalise([[10, 20, 30], [30, 10, 20], [20, 30, 10]], [[2, 1, 2], [2, 2, 1], [1, 2, 2]]), 0)
verifie("équivalents certains (ch. 5)", [certain([100, 900], [.5, .5], r) for r in (.5, 1, 2)], [400, 300, 180])
verifie("couverture (ch. 5)", couvrir(900, 800, .25, .3, 1), 642.857, .01)
A, B, C = ([300, 700], [.5, .5]), ([100, 500, 900], [.25, .5, .25]), ([100, 900], [.5, .5])
verifie("dominance (ch. 6)", [comparer(*A, *B), comparer(*B, *C), comparer(*C, *A), comparer([200, 900], [.5, .5], *C)], [2, 2, 0, 1])
verifie("pire cas (ch. 7)", pire([400, 400], [[.8, .2], [.4, .6]]), 400)
verifie("couvrir (ch. 7)", pire([900, 50], [[.8, .2], [.4, .6]]), 390)
verifie("partage (ch. 8)", partage([[900, 300], [300, 500]], [[.6, .4], [.6, .4]]), [.5, .5, 720, 480, 480, 320])
verifie("croyances (ch. 8)", partage([[100, 100]] * 2, [[.7, .3], [.4, .6]]), [.55, .45, 127.273, 66.667, 72.727, 133.333], .001)
appel = lambda s: np.maximum(s - 105, 0)
verifie("option (ch. 9)", [arbre(100, 1.2, .9, .05, k, appel) for k in (1, 2, 3)], [7.143, 10.204, 15.290], .001)
verifie("dons (ch. 10)", dons([120, 80]), [200 / 3, 160 / 3, 40 / 3])
verifie("impôt (ch. 10)", dons([150, 30], public=20)[0], 85)
verifie("Clarke (ch. 10)", clarke([40, -10, -20]), [1, 30, 0, 0])
verifie("projet refusé (ch. 10)", clarke([25, -10, -20]), [0, 0, 5, 15])
verifie("menu (ch. 11)", menu([8, 10, 12], [3, 2, 1], 2), [4, 7, 10, 24, 37.5, 48, 123])
verifie("regroupement (ch. 11)", menu([8, 10, 12], [3, 1, 4], 2), [2, 2, 10, 14, 14, 62, 208])
verifie("exclusion (ch. 11)", menu([8, 10, 12], [1, 2, 3], 2), [0, 5, 10, 0, 37.5, 60, 175])
verifie("réserve (ch. 11)", [recette(2), recette(2, 50), recette(3, 50)], [100 / 3, 125 / 3, 53.125])
verifie("contrat (ch. 12)", contrat([.8, .2], [.4, .6], 2, 10), [169, 64, 4])
verifie("trois résultats (ch. 12)", contrat([.2, .3, .5], [.4, .1, .5], 2, 10), [36, 256, 144, 12])
verifie("part (ch. 12)", part(20, 1, .01, 100), [.8, 16, 160])
print(n, "tests réussis")
