"""Tests de math2.py : chaque valeur attendue est calculée à la main
dans le livre. À lancer depuis ce dossier : python test_math2.py"""
import numpy as np
from math2 import (dichotomie, gradient, hessienne, iterer_valeur, newton,
                   newton_systeme, point_fixe, tous_max, trapezes)

n = 0


def verifie(nom, obtenu, attendu, tol=1e-3):
    global n
    obtenu = np.ravel(np.asarray(obtenu, dtype=float))
    assert np.allclose(obtenu, attendu, rtol=0, atol=tol), (nom, obtenu)
    n += 1


F = lambda p: p**3 + 10 * p**2 - 1000
f = lambda x: np.sqrt(x[0] * x[1])
verifie("dichotomie (ch. 1)", dichotomie(F, 7, 8)[0], 7.548777, 1e-6)
verifie("Newton (ch. 2)", newton(F, lambda p: 3 * p**2 + 20 * p, 8)[0],
        7.548777, 1e-6)
verifie("gradient (ch. 6)", gradient(f, [100, 64]), [0.4, 0.625], 1e-6)
verifie("hessienne (ch. 6)", hessienne(f, [100, 64]),
        [-0.002, 0.003125, 0.003125, -0.004883], 1e-5)
verifie("trapèzes (ch. 3)", trapezes(lambda x: 1 / x, 1, 2, 10), 0.693771, 1e-6)
verifie("Lagrange (ch. 9)", newton_systeme(
    lambda v: np.array([4 - v[2] * v[1] / (2 * f(v)),
                        9 - v[2] * v[0] / (2 * f(v)), 6 - f(v)]),
    [8, 5, 10]), [9, 4, 12])
verifie("point fixe (ch. 10)",
        point_fixe(lambda p: np.sqrt(1000 / (p + 10)), 5, 0.2722),
        [7.548777, 11], 1e-5)
V, action = iterer_valeur(np.array([[100, 20], [70, 20], [30, 20]]),
                          np.array([[1, 1], [2, 1], [2, 1]]), 0.9)
verifie("machine (ch. 10)", V, [516.842, 463.158, 436.842])
verifie("plan (ch. 10)", action, [0, 0, 1])
x = tous_max(lambda x: 2 * x + (1200 - 30 * x) / 15, np.arange(0, 40.5, 0.5))
verifie("substituts (ch. 11)", [x.min(), x.max()], [0, 40])
print(n, "tests réussis")
