"""Recalcule les nombres des exemples et exercices à partir des énoncés."""
import numpy as np
from scipy.optimize import minimize

N = np.linalg.norm
ok = tot = 0


def v(nom, calcule, attendu, tol=6e-3):
    """Compare une valeur recalculée à celle du livre."""
    global ok, tot
    c, a = np.atleast_1d(calcule).astype(float), np.atleast_1d(attendu).astype(float)
    tot += a.size
    bon = np.abs(c - a) <= tol
    ok += bon.sum()
    if not bon.all():
        print("ÉCART", nom, c, a)


def proj(a, ineg=(), eg=(), x0=None):
    """Projection numérique, sans aucune formule du livre."""
    a = np.array(a, float)
    cons = [{"type": "ineq", "fun": f} for f in ineg] + [{"type": "eq", "fun": f} for f in eg]
    r = minimize(lambda x: ((x - a)**2).sum(), a * 0 + 0.1 if x0 is None else x0,
                 constraints=cons, method="SLSQP", options={"ftol": 1e-14, "maxiter": 500})
    return r.x


def valmax(p, pts):
    return (pts @ np.array(p, float)).max()


pos = lambda x: x
bud = lambda p, m: (lambda x: m - np.dot(p, x))
P, M = (30, 60), 1200
# Exemples
for a, b in {(20, 30): (12, 14), (0, 30): (0, 20), (40, 30): (28, 6), (50, 0): (40, 0)}.items():
    v(f"budget {a}", proj(a, [pos, bud(P, M)]), b)
v("ex 1.2", N(np.array([20, 30]) - [12, 14]), 17.89)
v("ex 1.3", proj((4, 3, 5), eg=[bud((2, 1, 2), 12)]), (2, 2, 3))
v("ex 1.8", proj((-3, 12, 5), [pos, lambda x: 10 - x]), (0, 10, 5)); v("ex 1.8 d", np.sqrt(13), 3.61)
v("ex 1.9", proj((6, 8), [lambda x: 25 - x @ x]), (3, 4))
for x, y, c in (([0, 1, 2], [2, 3, 7], (2.5, 1.5)), ([1, 2, 3], [2, 2, 5], (1.5, 0))):
    v("régression", np.polyfit(x, y, 1), c)
v("ex 1.26", proj((10, 2, 8), [pos, bud((2, 2, 1), 20)]), (6.8, 0, 6.4))
# Deux disques : minimiser la distance entre deux points
r = minimize(lambda z: ((z[:2] - z[2:])**2).sum(), [0, 0, 6, 8.], method="SLSQP", constraints=[
    {"type": "ineq", "fun": lambda z: 4 - z[:2] @ z[:2]},
    {"type": "ineq", "fun": lambda z: 9 - ((z[2:] - [6, 8])**2).sum()}], options={"ftol": 1e-14})
v("ex 1.18", r.x, (1.2, 1.6, 4.2, 5.6))
# Productions : maximum sur une grille fine de la frontière
t = np.linspace(0, np.pi / 2, 200001); c, s = np.cos(t), np.sin(t)
ell = lambda r2, k: np.c_[c * np.sqrt(r2), s * np.sqrt(r2 / k)]
atel = np.array([(0, 0), (50, 0), (30, 40), (0, 55)])
v("ex 1.21", valmax((3, 4), ell(2500, 1)), 250); v("ex 1.22", atel @ [5, 4], (0, 250, 310, 220))
g = np.linspace(0, 10, 100001); v("ex 1.24", valmax((.5, .5), np.c_[g**2, (10 - g)**2]), 50)
# Exercices
v("exo 1", 3 / np.sqrt(13), 0.83)
v("exo 2", proj((5, 5, 5), eg=[bud((1, 2, 2), 10)]), (10/3, 5/3, 5/3))
v("exo 6", proj((12, -2), [pos, lambda x: np.array([10, 5]) - x]), (10, 0)); v("exo 6 d", np.sqrt(8), 2.83)
v("exo 8", np.dot((10, 5), (3, 4)) / 25 * np.array([3, 4]), (6, 8))
un = lambda x: x.sum() - 1
v("exo 10a", proj((.6, .5, .1), [pos], [un]), (.533, .433, .033))
v("exo 10b", proj((.9, .6, -.2), [pos], [un]), (.65, .35, 0))
v("exo 10c", np.array([.6, .5, .1]) / 1.2, (.5, .417, .083))
v("exo 12", proj((3, 3), [pos, bud((1, 2), 4)]), (2, 1))
v("exo 13", valmax((3, 8), ell(100, 4)), 50); v("exo 19", valmax((3, 8), ell(400, 4)), 100)
for rap, som in ((.4, 3), (.6, 2), (1.9, 2), (2.1, 1)):
    v("exo 20", (atel @ [rap, 1]).argmax(), som)
v("exo 22", minimize(lambda x: -x * ((30 - x) / 2)**2, 5, bounds=[(1, 29)]).x, 10)
u2 = np.linspace(0, 4, 400001); v("exo 23", (16 - u2**2 + 6 * u2).max(), 25)
for p, b1, b2, val in (((3, 4), (30, 40), (30, 10), 380), ((4, 3), (40, 30), (33.76, 6.33), 404.03)):
    A, B = ell(2500, 1), ell(1300, 4); i, j = (A @ p).argmax(), (B @ p).argmax()
    v("exo 24", A[i], b1); v("exo 24", B[j], b2); v("exo 24", A[i] @ p + B[j] @ p, val)
v("c1", 4 / np.sqrt(21), .87); v("c2", proj((7, 1), [lambda x: 4 - ((x - 1)**2).sum()]), (3, 1))
seg = lambda a: np.clip(np.dot(a, (1, -1)) / 2, 0, 1) * np.array([1, -1])
v("c7", seg((1, 1)), (0, 0)); v("c7", seg((1, 0)), (.5, -.5))
v("c8", proj((2, 0, 0), [pos], [un]), (1, 0, 0))
print(f"{tot} nombres recalculés, {tot - ok} écart(s)")
