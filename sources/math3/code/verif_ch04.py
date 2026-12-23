"""Chapitre 4 : recalcule les nombres du livre à partir des énoncés."""
from itertools import permutations
import numpy as np
from scipy.optimize import linprog

ok = tot = 0


def v(nom, c, a, tol=6e-3):
    global ok, tot
    c, a = np.ravel(c).astype(float), np.ravel(a).astype(float)
    tot += a.size
    if c.size == a.size and (np.abs(c - a) <= tol).all():
        ok += a.size
    else:
        print("ÉCART", nom, c, a)


def pentes(f, x, t=1e-5):
    return [(f(x + t) - f(x)) / t, (f(x) - f(x - t)) / t]


def LP(h):
    r = linprog([-5, -4], A_ub=[[2, 1], [1, 2]], b_ub=[h, 110])
    return -r.fun


def V(h):
    return min(4*h, 110 + 2*h, 550)


# Atelier
H = [0, 20, 54, 55, 56, 100, 220, 250]
v("V", [LP(h) for h in H], [V(h) for h in H]); v("V(100)", LP(100), 310)
v("∂V", pentes(V, 55) + pentes(V, 220), [2, 4, 0, 2])
g = np.arange(0, 301, .5)
Vet = lambda p: max(V(h) - p*h for h in g)
v("V*", [Vet(p) for p in (1, 2, 3, 4, 5)], [330, 110, 55, 0, 0])
P = np.arange(0, 6.001, .01)
v("retour", min(Vet(p) + 100*p for p in P), 310)
v("retour, 3 coins", [Vet(p) + 100*p for p in (0, 2, 4)], [550, 310, 400])
arg = lambda p: g[np.argmax([V(h) - p*h for h in g])]
v("location", [arg(p) for p in (3, 2.1, 3.9, 1.9, 1)], [55, 55, 55, 220, 220])
# Proportions fixes
def panier(U, p, m):
    # max t, t <= u.x pour u dans U, p.x <= m
    A = [[1, *(-np.array(u))] for u in U] + [[0, *p]]
    r = linprog([-1, 0, 0], A_ub=A, b_ub=[0]*len(U) + [m], bounds=[(None, None), (0, None), (0, None)])
    return r.x[1:], -r.fun
x, u = panier([(1, 0), (0, 1)], (30, 60), 900); v("panier", [*x, u], [10, 10, 10])
v("dinar", panier([(1, 0), (0, 1)], (30, 60), 990)[1] - u, 1)
x, u = panier([(1, 0), (0, 2)], (30, 60), 1200); v("E16", [*x, u], [20, 10, 20])
v("E16 dinar", panier([(1, 0), (0, 2)], (30, 60), 1260)[1] - u, 1)
v("E7", [panier([(2, 1), (1, 2)], (r, 1), 10)[0] @ [1, -1] for r in (.6, 1.9)], [0, 0])
v("E7 hors", [abs(panier([(2, 1), (1, 2)], (r, 1), 10)[0] @ [1, -1]) > 1 for r in (.4, 2.1)], [1, 1])
u = lambda x: min(x, 2*x)
v("pertes", [(u(110) + u(-100))/2, (u(1.1) + u(-1))/2, (u(200) + u(-100))/2], [-45, -.45, 0])
# Commande
def G(q, D, pr, c, s=0):
    D = np.array(D); return np.mean(pr*np.minimum(q, D) + s*np.maximum(q - D, 0)) - c*q
D = [20, 30, 40, 50, 60]
v("G6", [G(q, D, 10, 6) for q in D], [80, 100, 100, 80, 40]); v("G5", [G(q, D, 10, 5) for q in D], [100, 130, 140, 130, 100])
v("G6 plateau", G(35, D, 10, 6), 100)
v("E13", [G(q, [10, 20, 30, 40], 12, 3) for q in (30, 35, 40, 29, 41)], [180, 180, 180, 180 - 3, 177])
v("E14", [G(40, D, 10, 6, 2), max(G(q, D, 10, 6, 2) for q in range(80))], [112, 112])
rho = lambda e, t: np.where(e >= 0, t*e, (t - 1)*e)
for q in (25, 40, 52):
    v("rho", G(q, D, 10, 6), 4*np.mean(D) - 10*np.mean(rho(np.array(D) - q, .4)))
# Conjuguées
xx = np.linspace(0, 400, 400001)
v("racine", [np.max(2*np.sqrt(xx) - p*xx) for p in (.5, 1, 2)], [2, 1, .5])
ff = lambda h: max(0, 4*h - 80); h40 = np.arange(0, 40.01, .5)
Fs = lambda p: max(ff(h) - p*h for h in h40)
v("fixe", [min(Fs(p) + p*h for p in np.arange(-5, 8, .01)) for h in (10, 20, 30)], [20, 40, 60], .02)
v("E17", [12*20 - 72, 72 + 96, max(20*x - x*x/2 - 8*x for x in xx[:40000])], [168, 168, 72])
f18 = lambda x: min(3*x, 12 + x)
v("E18", [max(f18(x) - p*x for x in np.arange(0, 100, .5)) for p in (1, 2, 3, 4)], [12, 6, 0, 0])
v("E19", [max(V(a) + V(200 - a) for a in np.arange(0, 200.5, .5)), 2*Vet(3)], [620, 110])
v("E20", [-linprog(-np.array([0, 5, 30, 33]), A_eq=[[0, 10, 20, 30], [1]*4], b_eq=[10, 1]).fun, max(0, -5, 10, 3)], [15, 10])
# Données
def cycles(X, P):
    X, P = np.array(X, float).reshape(len(X), -1), np.array(P, float).reshape(len(P), -1)
    return {c: sum(P[c[i]] @ (X[c[(i+1) % len(c)]] - X[c[i]]) for i in range(len(c)))
            for k in range(2, len(X)+1) for c in permutations(range(len(X)), k)}
X = [(4, 1), (1, 4), (2, 2)]
c = cycles(X, [(1, 4), (4, 1), (2, 2)]); v("cycles", [min(c.values()), c[0, 1], c[0, 1, 2]], [4, 18, 13])
v("échangés", cycles(X, [(4, 1), (1, 4), (2, 2)])[0, 1], -18)
f = lambda x: min(x[0] + 4*x[1] - 8, 4*x[0] + x[1] - 4, 2*x[0] + 2*x[1] - 6); v("f", [f(x) for x in X], [0, 4, 2])
v("E21", cycles([10, 8], [5, 3])[0, 1], -4)
f = lambda x: min(6*(x-2), 18 + 4*(x-5), 38 + x - 10); v("E22", [f(x) for x in (2, 5, 10, 4, 7)], [0, 18, 38, 12, 26])
# Exercices 1 à 12
f = lambda x: min(3*x, 12 + x, 20); v("E1", pentes(f, 6) + pentes(f, 8), [1, 3, 0, 1])
imp = lambda y: .2*max(min(y, 300) - 100, 0) + .4*max(y - 300, 0)
R = lambda y: y - imp(y); v("E2", [R(300), R(310) - R(300), R(300) - R(290)], [260, 6, 8])
v("E2 min", [R(y) for y in (50, 200, 400)], [min(y, 20 + .8*y, 80 + .6*y) for y in (50, 200, 400)])
f = lambda x: -abs(x-3) - 2*abs(x-5); v("E3", pentes(f, 3) + pentes(f, 5) + [f(5)], [1, 3, -3, 1, -2])
f = lambda x: min(x[0], 2*x[1]); v("E5", [f((10+a, 5+b)) - 10 for a, b in ((1, 0), (-1, 0), (0, 1), (2, 1))], [0, -1, 0, 2])
f = lambda h: V(h) - h*h/50; v("E10", [g[np.argmax([f(h) for h in g])], f(55)], [55, 159.5]); v("E10 p", pentes(f, 55), [-.2, 1.8])
v("E12", [1.99*220, 2*55, V(55) - 110, V(220) - 440], [437.8, 110, 110, 110])
a = np.array([0, 2, 3, 10, 25]); v("E15", [np.abs(a - 3).sum(), np.abs(a - 8).sum(), a.mean(), np.median(a)], [33, 38, 8, 3])
# Synthèse
q = np.arange(0, 300.01, .5)
def ch(a, p1, p2):
    T = p1*np.minimum(q, 100) + p2*np.maximum(q - 100, 0); W = a*q - q*q/40; i = np.argmax(W - T); return q[i], T[i], W[i], W[i] - T[i]
v("S3", [ch(a, 2, 5) for a in (6, 8, 12)], [80, 160, 320, 160, 100, 200, 550, 350, 140, 400, 1190, 790])
v("S4", [ch(8, 2, 6)[0], ch(10.5, 2, 5)[0], ch(10.5, 2, 6)[0], *ch(12, 2, 6)[:2]], [100, 110, 100, 120, 320])
v("S5", [ch(a, 2, 5)[0] for a in (7, 10)], [100, 100])
v("S6", [10*3.5**2, 10*6.5**2 - 300, 20*3.5, 20*6.5], [122.5, 122.5, 70, 130])
# Exemples ajoutés
F = [lambda q: 20*q, lambda q: 100 + 10*q, lambda q: 250 + 5*q]; C = lambda q: min(f(q) for f in F)
v("forfaits", pentes(C, 10)[::-1] + pentes(C, 30)[::-1] + [C(10), C(30), F[2](10), F[0](30)], [20, 10, 10, 5, 200, 400, 300, 600])
v("racine L", [.1/.01, .01/.0001, 1/(1 + 1)], [10, 100, .5])
f = lambda x: min(2*x[0], 2*x[1], 10 + (x[0] + x[1])/2)
def soutient(g): return linprog([0]*3, A_eq=[[2, 0, .5], [0, 2, .5], [1]*3], b_eq=[*g, 1]).status == 0
v("triangle", [f((10, 10)), soutient((1, 1)), soutient((.8, .7)), soutient((.4, .4))], [20, 1, 1, 0])
xx = np.arange(0, 40, .5); v("trop bas", max(f((a, a)) - .8*a for a in xx) > 20 - 8 + 1e-9, 1)
ss = np.arange(-60, 60, .01); U = lambda y: ss[np.argmax(np.log(100 - ss) + np.log(np.maximum(y + np.minimum(ss, 1.2*ss), 1e-9)))]
v("épargne", [U(y) for y in (90, 100, 110, 120, 150)], [5, 0, 0, 0, -12.5], .02)
f = lambda x: 20*x - x*x/2; v("écart", [f(10), f(10) - 80, f(12) - 96, 72 + 80 - 150], [150, 70, 72, 2])
print(f"{tot} nombres recalculés, {tot - ok} écart(s)")
