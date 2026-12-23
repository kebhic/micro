"""Boîte à outils de Mathématiques 3 (NumPy et SciPy)."""
from itertools import combinations

import numpy as np
from scipy.optimize import brentq, linprog, nnls


def projeter_budget(a, p, m):
    """Projection de a sur {x >= 0, p.x <= m}."""
    a, p = np.array(a, float), np.array(p, float)
    cout = lambda l: p @ np.maximum(a - l * p, 0) - m
    if cout(0) <= 0:
        return np.maximum(a, 0)
    l = brentq(cout, 0, (a / p).max(), xtol=1e-14)
    return np.maximum(a - l * p, 0)


def farkas(A, b):
    """A x = b avec x >= 0 : une solution, ou un certificat."""
    A, b = np.array(A, float), np.array(b, float)
    x, d = nnls(A, b)
    return ("solution", x) if d < 1e-9 else ("certificat", A @ x - b)


def sommets(A, b):
    """Sommets de {A x <= b}."""
    A, b = np.array(A, float), np.array(b, float)
    S = set()
    for I in map(list, combinations(range(len(A)), A.shape[1])):
        if abs(np.linalg.det(A[I])) > 1e-9:
            x = np.linalg.solve(A[I], b[I])
            if (A @ x <= b + 1e-9).all():
                S.add(tuple(float(v) for v in np.round(x, 6) + 0.0))
    return sorted(S)


def candidats(H, c, G, b):
    """max c.x + x'Hx/2 sous G x <= b : les couples (x, prix)."""
    H, c, G, b = (np.array(v, float) for v in (H, c, G, b))
    m, n = G.shape
    R = []
    for k in range(n + 1):
        for I in map(list, combinations(range(m), k)):
            M = np.block([[-H, G[I].T], [G[I], np.zeros((k, k))]])
            if abs(np.linalg.det(M)) < 1e-9:
                continue
            z = np.linalg.solve(M, np.r_[c, b[I]])
            if (G @ z[:n] <= b + 1e-9).all() and (z[n:] >= -1e-9).all():
                l = np.zeros(m)
                l[I] = z[n:]
                v = (np.round(z[:n], 6) + 0.0, np.round(l, 6) + 0.0)
                if not any(np.array_equal(np.r_[v], np.r_[w]) for w in R):
                    R.append(v)
    return R


def mineurs(A, H):
    """Mineurs bordés D_{m+1}, ..., D_n."""
    A, H = np.atleast_2d(np.array(A, float)), np.array(H, float)
    m, n = A.shape
    B = np.block([[np.zeros((m, m)), A], [A.T, H]])
    return [float(np.linalg.det(B[:m + r, :m + r]))
            for r in range(m + 1, n + 1)]


def tatonner(exces, l, pas, etapes):
    L = [l]
    for _ in range(etapes):
        L.append(max(0, L[-1] + pas * exces(L[-1])))
    return L


def programme(A, b, c):
    """max c.x sous A x <= b, x >= 0 : choix, prix, valeur."""
    r = linprog(-np.array(c, float), A_ub=A, b_ub=b)
    if r.status:
        raise ValueError(r.message)
    return r.x, -r.ineqlin.marginals, -r.fun


def portes(couleur, n, N):
    """Une pièce complète du découpage d'ordre N, et le nombre d'étapes."""
    def pousse(v, j):
        w = list(v)
        w[j] -= 1
        w[j + 1] += 1
        return tuple(w)
    V, neuf, etapes = [(N,) + (0,) * (n - 1)], 0, 1
    while True:
        m, C = len(V) - 1, [couleur(v) for v in V]
        if neuf is not None and sorted(C) == list(range(m + 1)):
            if m == n - 1:
                return V, etapes
            V, neuf, etapes = V + [pousse(V[-1], m)], m + 1, etapes + 1
            continue
        r = C.index(m) if neuf is None else next(
            i for i in range(m + 1) if C[i] == C[neuf] and i != neuf)
        u, v = (1, m) if r == 0 else (0, m - 1) if r == m else (r - 1, r + 1)
        w = tuple(x + y - z for x, y, z in zip(V[u], V[v], V[r]))
        etapes += 1
        if min(w) < 0:
            V, neuf = V[:-1], None
        elif r == 0:
            V, neuf = V[1:] + [w], m
        elif r == m:
            V, neuf = [w] + V[:-1], 0
        else:
            V, neuf = V[:r] + [w] + V[r + 1:], r


def runge(f, x, h, n):
    """x' = f(x) : n pas de durée h."""
    x = np.array(x, float)
    for _ in range(n):
        a = f(x)
        b = f(x + h / 2 * a)
        c = f(x + h / 2 * b)
        d = f(x + h * c)
        x = x + h / 6 * (a + 2 * b + 2 * c + d)
    return x
