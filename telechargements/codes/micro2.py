# Boîte à outils de Microéconomie 2 (NumPy et SciPy).
# Chaque fonction est justifiée par un énoncé du livre (annexe C).
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def demande(b, c0, p, m):
    """Demande pour u = somme b log(x - c0)."""
    b, c0, p = (np.asarray(v, float) for v in (b, c0, p))
    panier = lambda s: np.maximum(c0 + b * s / p, 0)
    haut = (m + (p * abs(c0)).sum()) / b.sum() + 1
    return panier(brentq(lambda s: p @ panier(s) - m, 0, haut, xtol=1e-12))


def slutsky(x, p, m, h=1e-4):
    """Matrice de Slutsky de la demande x(p, m)."""
    p = np.asarray(p, float)
    A = np.column_stack([(x(p + d, m) - x(p - d, m)) / (2 * h)
                         for d in h * np.eye(len(p))])
    revenu = (x(p, m + h) - x(p, m - h)) / (2 * h)
    return A + np.outer(revenu, x(p, m))


def juger(S, p):
    """Écart aux trois propriétés : poids, symétrie, signe."""
    return (abs(S @ p).max(), abs(S - S.T).max(),
            np.linalg.eigvalsh(S + S.T).max() / 2)


def mesures(x, a, b, m, n=5000):
    """Variation équivalente, aire ordinaire, variation compensatrice."""
    def compenser(a, b):
        d, r = (b - a) / n, m
        for k in range(n):
            s = a + k * d
            r += x(s + d / 2, r + x(s, r) * d / 2) * d
        return r
    aire = quad(x, a, b, args=(m,))[0]
    return m - compenser(b, a), aire, compenser(a, b) - m


def incoherent(p, x, e=1.0):
    """Y a-t-il un cycle d'achats ? Une ligne par achat."""
    p, x = np.asarray(p, float), np.asarray(x, float)
    cout = p @ x.T
    R = cout <= e * np.diag(cout)[:, None] + 1e-9
    R &= abs(x[:, None] - x[None]).sum(2) > 1e-9
    for k in range(len(p)):
        R |= np.outer(R[:, k], R[k])
    return bool(np.diag(R).any())


def efficacite(p, x):
    """Indice d'efficacité des achats."""
    if not incoherent(p, x):
        return 1.0
    bas, haut = 0.0, 1.0
    while haut - bas > 1e-9:
        e = (bas + haut) / 2
        bas, haut = (bas, e) if incoherent(p, x, e) else (e, haut)
    return haut


def test_profit(q, z):
    """q : prix ; z : plans (y, -x), une ligne par année."""
    M = np.asarray(q) @ np.asarray(z).T
    gain = np.diag(M)
    return bool((M <= gain[:, None] + 1e-9).all() and (gain >= -1e-9).all())


def marches(parts, totaux):
    """Équilibre Cobb-Douglas ; la personne h possède le bien h."""
    parts = np.asarray(parts, float)
    v = np.ones(len(parts)) / len(parts)
    for _ in range(2000):
        v = parts.T @ v
    prix = v / np.asarray(totaux)
    return v, prix / prix[0]


def leontief(A, travail, finale):
    """Prix et quantités d'une économie de Leontief."""
    B = np.linalg.inv(np.eye(len(A)) - np.asarray(A))
    return np.asarray(travail) @ B, B @ np.asarray(finale)


def atkinson(y, e):
    """Indice d'inégalité d'Atkinson."""
    y = np.asarray(y, float)
    ye = (np.exp(np.log(y).mean()) if e == 1
          else (y**(1 - e)).mean()**(1 / (1 - e)))
    return 1 - ye / y.mean()


def menu(ns, nb, ts, tb, c0):
    """Meilleur menu, demandes ts - p et tb - p : qs, Ts, qb, Tb, profit."""
    qs, qb = max(0, ts - c0 - nb / ns * (tb - ts)), tb - c0
    Ts = ts * qs - qs**2 / 2
    Tb = tb * qb - qb**2 / 2 - (tb - ts) * qs
    return qs, Ts, qb, Tb, ns * (Ts - c0 * qs) + nb * (Tb - c0 * qb)


def cournot(cout, a, b=1.0):
    """Équilibre de Cournot pour P = a - b Q : prix, quantités, indice H."""
    cout = np.asarray(cout, float)
    p = brentq(lambda p: np.maximum(p - cout, 0).sum() - (a - p),
               cout.min(), a, xtol=1e-12)
    q = np.maximum(p - cout, 0) / b
    return p, q, ((q / q.sum())**2).sum()
