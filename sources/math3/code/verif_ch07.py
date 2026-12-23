"""Chapitre 7 : recalcule les nombres du livre à partir des énoncés."""
import itertools
import numpy as np
from scipy.optimize import linprog, minimize, minimize_scalar

ok = tot = 0


def v(nom, c, a, tol=6e-3):
    global ok, tot
    c, a = np.ravel(c).astype(float), np.ravel(a).astype(float)
    tot += a.size
    if c.size == a.size and (np.abs(c - a) <= tol).all():
        ok += a.size
    else:
        print("ÉCART", nom, c, a)


def mini(f, a, b):
    r = minimize_scalar(f, bounds=(a, b), method="bounded", options={"xatol": 1e-9}); return r.x, r.fun


def sup(f, a, b, n=200001):
    return f(np.linspace(a, b, n)).max()


# 7.1
th = lambda l: sup(lambda q: 60*q - q*q/2 + l*(30 - q), 0, 100)
v("amende", [th(30), th(45), th(10), *mini(th, 0, 60)], [1350, 1462.5, 1550, 30, 1350], 2e-2)
S = np.array([[0, 0], [110, 0], [0, 55]]); at = lambda l, h=100: h*l + (S @ [5 - 2*l, 4 - l]).max()
v("atelier", [at(l) for l in range(6)], [550, 430, 310, 355, 400, 500])
r = linprog([100, 110], A_ub=[[-2, -1], [-1, -2]], b_ub=[-5, -4]); v("deux prix", [*r.x, r.fun], [2, 1, 310])
co = lambda l: sup(lambda x: np.log(x) - 30*l*x, 1e-3, 400) + sup(lambda x: np.log(x) - 60*l*x, 1e-3, 400) + 1200*l
v("conso", [600*mini(co, 1e-4, .01)[0], mini(co, 1e-4, .01)[1]], [1, np.log(200)])
# 7.2
v("coin", [at(l, 55) for l in (0, 1, 2, 3, 4, 5)], [550, 385, 220, 220, 220, 275])
VA = lambda e: 1800 - (60 - e)**2/3
VB = lambda e: 1800 - (60 - e)**2/6
po = lambda l: 30*l + sup(lambda e: VA(e) - l*e, 0, 60); v("pollution", [*mini(po, 0, 40), VA(30), po(20) - 600], [20, 1500, 1500, 900], 2e-2)
# les profits V_A et V_B, à partir des énoncés du chapitre 5
for V, k in ((VA, 1), (VB, .25)):
    for E in (0, 15, 30, 45):
        q = np.linspace(E, 60, 60001); z = q - E; v("V", (60*q - q*q/2 - k*z*z).max(), V(E), 1e-2)
# 7.3
v("sqrt", [sup(lambda x: x - l*x*x, 0, 50) for l in (.5, 1, 2)], [.5, .25, .125])
v("bornes", [(1500 - VA(0))/30, VA(15), (1500 - VA(15))/15], [30, 1125, 25])
# 7.4
L = lambda q, l: 60*q - q*q/2 + l*(30 - q); v("selle", [L(35, 20) - 1350, *[L(30 + u, 30 + w) - 1350 + u*u/2 + u*w for u, w in ((3, 4), (-7, 2))]], [37.5, 0, 0])
r = minimize(lambda x: -np.log(x).sum(), [1, 1, 1], constraints={"type": "ineq", "fun": lambda x: 18 - x @ [1, 2, 3]}, bounds=[(.01, None)]*3, tol=1e-12)
v("logiciel", r.x, [6, 3, 2], 1e-2)
# 7.5
P = [(6, 11), (5, 7), (5, 7)]


def val(P, b):
    return max(sum(P[i][1] for i in I) for k in range(len(P) + 1) for I in itertools.combinations(range(len(P)), k) if sum(P[i][0] for i in I) <= b)


def dua(P, b):
    F = lambda l: l*b + sum(max(0, g - l*c) for c, g in P)
    l = min([0.] + [g/c for c, g in P], key=F); return l, F(l)


v("projets", [val(P, 10), *dua(P, 10)], [14, 1.4, 16.6]); v("escalier", [val(P, b) for b in (4, 5, 6, 9, 10, 11, 15, 16)], [0, 7, 11, 11, 14, 18, 18, 25])


def atteints(P):
    B = set()
    for l in {g/c for c, g in P}:
        sur = sum(c for c, g in P if g/c > l + 1e-9); hes = [c for c, g in P if abs(g/c - l) < 1e-9]
        B |= {sur + sum(I) for k in range(len(hes) + 1) for I in itertools.combinations(hes, k)}
    return sorted(B)


v("Everett", atteints(P), [0, 6, 11, 16])
cop = lambda N: max(11*a + 7*b for a in range(N + 1) for b in range(2*N + 1) if 6*a + 5*b <= 10*N)
v("copies", [cop(N) for N in (1, 2, 3, 4, 5, 6, 10, 20)], [14, 29, 47, 65, 83, 97, 166, 332])
v("sauts", [16.6*N - cop(N) for N in (1, 2, 3, 4, 5, 6, 10, 20)], [2.6, 4.2, 2.8, 1.4, 0, 2.6, 0, 0]); v("max saut", max(16.6*N - cop(N) for N in range(1, 41)), 4.2)
# 7.6
G = lambda l: max(0, 60 - 1.5*l) + max(0, 60 - 3*l)
en = lambda l: 60*l + sup(lambda e: VA(e) - l*e, 0, 60) + sup(lambda e: VB(e) - l*e, 0, 60)
v("entreprises", [*mini(en, 0, 20), VA(40) + VB(20), VA(30) + VB(30)], [40/3, 3200, 3200, 3150], 2e-2)


def tat(s, n):
    l = [0.]
    for _ in range(n): l.append(max(0, l[-1] + s*(G(l[-1]) - 60)))
    return l


v("tât.", tat(.1, 5), [0, 6, 9.3, 11.12, 12.11, 12.66]); v("tât. .4", tat(.4, 200)[-1], 40/3); v("tât. .5", sorted(tat(.5, 200)[-2:]), [5.71, 22.86]); v("tât. .5 fig", tat(.5, 10), [0, 30, 7.5, 20.62, 5.16, 23.55, 5.89, 22.64, 5.66, 22.93, 5.73])
v("marches", 220*3/11 + 55*8/11, 100)
# exercices
e1 = lambda c: (lambda l: l*c + sup(lambda q: 10*q - q*q + l*(-q), -20, 20)); v("1", mini(e1(3), 0, 10), [4, 21]); v("2", e1(7)(0), 25); v("2'", mini(e1(7), 0, 10), [0, 25], 1e-2)
v("4", [np.linalg.norm([1, 2])], [5**.5]); v("5", [-np.log(.5) - np.log(1/8) - 2 + 10/8 + 6/8], [np.log(16)])
r = minimize(lambda m: -np.log(m[0] + m[1]) - np.log(m[0]) - 2 + 10*m[0] + 2*m[1], [.3, .3], bounds=[(1e-3, None)]*2, tol=1e-12); v("5'", r.x, [1/8, 3/8])
v("6", [at(l, 40) for l in (2, 3, 4, 5)], [190, 175, 160, 200]); v("7", [at(l, 220) for l in (0, 1, 2, 3)], [550, 550, 550, 715])
v("11", [2*np.log(3), 2*np.log(3)/4], [2.197, .55]); T = np.array([[4, 2, 3], [1, 0, 5], [3, 1, 6]]); v("12", [T.min(1).max(), T.max(0).min()], [2, 2])
v("13", mini(lambda l: l/2 + sup(lambda x: x*x - l*x, 0, 1), 0, 3), [1, .5])
Q = [(3, 9), (4, 10), (5, 11)]; v("14", [val(Q, 8), *dua(Q, 8)], [20, 2.2, 21.2]); v("15", atteints(Q), [0, 3, 7, 12])
for N, d, V in ((4, 11.67, 10), (100, 291.67, 290)): v("16", [5/3*1.75*N, 5*int(1.75*N//3)], [d, V])
v("17", minimize(lambda x: -(np.log(x) @ [1, 2, 3]), [3, 3, 3], constraints={"type": "ineq", "fun": lambda x: 12 - x.sum()}, bounds=[(.01, None)]*3, tol=1e-12).x, [2, 4, 6], 1e-2)
l = 0; W = []
for _ in range(4): l += .2*(24 - 3*l - 12); W.append(l)
v("18", W, [2.4, 3.36, 3.744, 3.898])
v("19", minimize(lambda x: -np.log(x).sum(), [1, 1, 1], constraints=[{"type": "ineq", "fun": lambda x: 4 - x[0] - x[1]}, {"type": "ineq", "fun": lambda x: 4 - x[1] - x[2]}], bounds=[(.01, None)]*3, tol=1e-12).x, [8/3, 4/3, 8/3], 1e-2)
v("20", [G(15), VA(37.5) + VB(15), G(12)], [52.5, 3093.75, 66])
B = np.linspace(-1, 1, 200001); v("21", [B[((B - 3)**2).argmin()], 3/(1 + 2*1)], [1, 1])
R = np.linspace(-1, 4, 500001); v("22", [R[((R - 3)**2/2 + l*abs(R)).argmin()] for l in (0, 2, 3, 4)], [3, 1, 0, 0])
K = [(30, 45), (20, 24), (40, 60), (10, 8)]; v("23", [val(K, 70), val(K, 90), val(K, 80), dua(K, 80)[1], dua(K, 70)[1], dua(K, 90)[1]], [105, 129, 113, 117, 105, 129])
# synthèse
a = np.array([12, 9, 6]); f = lambda x: a*x - x*x/20
v("24.1", [*f(np.full(3, 40.)), *(a - 4)], [400, 280, 160, 8, 5, 2]); x = np.array([70., 40, 10])
v("24.2", [*f(x), f(x).sum(), *mini(lambda l: 120*l + sum(sup(lambda z: b*z - z*z/20 - l*z, 0, 120) for b in a), 0, 12)], [595, 280, 55, 930, 5, 930], 2e-2)
v("24.3", [*(f(x) - 5*x), *(f(x) - 5*(x - 40))], [245, 80, 5, 445, 280, 205])
g = np.arange(0, 120.01, .25); h = lambda W, plus: max((12*z - z*z/20 + 9*(W - z) - (W - z)**2/20 + plus, z) for z in g if z <= W)
v("24.5", [*h(70, 260), *h(120, 0)], [895, 50, 922.5, 75])
te = lambda l: 120*l + 5*max(0, 12 - l)**2 + 5*max(0, 9 - l)**2 + max(0, 260 - 50*l); v("24.5'", [*mini(te, 0, 12), te(5.2) - 922.5, 68 + 38], [5.2, 927.4, 4.9, 106])
v("c1", mini(lambda l: l*l/4 - l, 0, 9), [2, -1]); v("c3", [val(P, 11), *dua(P, 11)], [18, 1.4, 18]); v("c5", np.log(1200**2/7200), np.log(200))
l = 0
for t in range(1, 20001): l = max(0, l + .05/t*((220 if l < 2 else 55) - 100))
v("c8", l, 2)
print(f"{ok} nombres vérifiés sur {tot}")
