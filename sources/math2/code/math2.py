# Boîte à outils de Mathématiques 2 (NumPy)
import numpy as np


def dichotomie(f, a, b, tol=1e-10):
    if f(a) * f(b) > 0:
        raise ValueError("f(a) et f(b) ont le même signe")
    n = 0
    while b - a > tol:
        c, n = (a + b) / 2, n + 1
        a, b = (a, c) if f(a) * f(c) <= 0 else (c, b)
    return (a + b) / 2, n


def newton(f, df, x, tol=1e-10, maxi=50):
    for n in range(1, maxi + 1):
        pas = f(x) / df(x)
        x = x - pas
        if abs(pas) < tol:
            return x, n
    raise RuntimeError("pas de convergence : changer de départ")


def gradient(f, a, h=1e-5):
    a = np.asarray(a, dtype=float)
    return np.array([(f(a + e) - f(a - e)) / (2 * h)
                     for e in h * np.eye(len(a))])


def hessienne(f, a, h=1e-3):
    a = np.asarray(a, dtype=float)
    return np.array([(gradient(f, a + e, h) - gradient(f, a - e, h))
                     / (2 * h) for e in h * np.eye(len(a))])


def trapezes(f, a, b, n):
    y = f(np.linspace(a, b, n + 1))
    return (b - a) / n * (y.sum() - (y[0] + y[-1]) / 2)


def newton_systeme(F, x, tol=1e-10, maxi=50):
    x = np.asarray(x, dtype=float)
    for _ in range(maxi):
        J = gradient(F, x).T             # ligne j : gradient de F_j
        pas = np.linalg.solve(J, F(x))
        x = x - pas
        if np.max(np.abs(pas)) < tol:
            return x
    raise RuntimeError("pas de convergence : changer de départ")


def point_fixe(regle, x, k, eps=1e-6):   # k : rapport, k < 1
    n = 0
    while True:
        y, n = regle(x), n + 1
        if np.max(np.abs(y - x)) <= eps * (1 - k) / k:
            return y, n
        x = y


def iterer_valeur(gain, suivant, beta, eps=1e-6):
    V = np.zeros(len(gain))              # une ligne par état,
    while True:                          # une colonne par action
        Q = gain + beta * V[suivant]
        W = Q.max(axis=1)
        if np.max(np.abs(W - V)) <= eps * (1 - beta) / beta:
            return W, Q.argmax(axis=1)
        V = W


def tous_max(f, grille, tol=1e-9):
    y = np.array([f(x) for x in grille])
    return np.asarray(grille)[y >= y.max() - tol]
