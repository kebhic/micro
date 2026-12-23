"""Vérifie les nombres du chapitre 6 de Microéconomie 2 (exemples et exercices)."""
import numpy as np
from math import sqrt
n = 0
def ok(a, b, tol=6e-3):
    global n; n += 1
    assert np.allclose(a, b, atol=tol, rtol=0), (n, a, b)
A = lambda *l: np.array(l, float)
def couts(p, x): return p @ x.T
def fl(p, x, e=1.):
    c = couts(p, x); R = c <= e*np.diag(c)[:, None]+1e-9; return R & (np.abs(x[:, None]-x[None]).sum(2) > 1e-9)
def ch(R):
    R = R.copy()
    for k in range(len(R)): R |= np.outer(R[:, k], R[k])
    return R
def verdict(p, x): R = fl(p, x); return not (R & R.T).any(), not np.diag(ch(R)).any()
def eff(p, x):
    a, b = 0., 1.
    if verdict(p, x)[1]: return 1.
    for _ in range(50):
        c = (a+b)/2
        if np.diag(ch(fl(p, x, c))).any(): b = c
        else: a = c
    return b
def F(p, x): return sorted((int(i)+1, int(j)+1) for i, j in zip(*np.where(fl(p, x))))
def V(p, x, w): global n; n += 1; assert verdict(p, x) == w, (n, verdict(p, x))
def G(p, x, w): global n; n += 1; assert F(p, x) == w, (n, F(p, x))
p2 = A((30, 60), (60, 30)); xd = A((10, 15), (15, 10)); ok(couts(p2, xd), [[1200, 1050], [1050, 1200]]); V(p2, xd, (False, False)); ok(eff(p2, xd), .875, 1e-6)
xf = A((20, 10), (10, 20)); ok(couts(p2, xf), [[1200, 1500], [1500, 1200]]); G(p2, xf, [])
x = A((20, 10), (10, 20)); G(A((30, 60), (30, 60)), x, [(2, 1)])
y = A(1464/86.4, 1464/120); ok(y, (16.94, 12.2)); ok(13.2*(y[0]-20), -40.3, .06); ok(30*y[0]+60*y[1], 1240.3, .06)
g = A((15, 15), (16, 12.5)); pg = A((30, 60), (37.5, 60)); ok(couts(pg, g), [[1350, 1230], [1462.5, 1350]]); G(pg, g, [(1, 2)])
p3 = A((10, 20, 30), (30, 10, 20), (20, 30, 10)); x3 = A((2, 1, 2), (2, 2, 1), (1, 2, 2)); ok(couts(p3, x3), [[100, 90, 110], [110, 100, 90], [90, 110, 100]]); V(p3, x3, (True, False)); ok(eff(p3, x3), .9, 1e-6)
pc = A((30, 60), (60, 30), (80, 10)); xc = A((10, 15), (14, 4), (1, 20)); ok(couts(pc, xc), [[1200, 660, 1230], [1050, 960, 660], [950, 1160, 280]]); G(pc, xc, [(1, 2), (2, 3)]); V(pc, xc, (True, True))
pr = A((30, 60), (60, 30), (40, 40)); xr = A((20, 10), (10, 20), (15, 15)); G(pr, xr, [(3, 1), (3, 2)]); ok(couts(pr, xr)[:2, 2], 1350)
def u(p, x, rang, y):
    m = np.diag(couts(p, x)); acc = [r for r, a, b in zip(rang, p @ A(*y), m) if a <= b+1e-9]; return min(acc)-.5 if acc else max(rang)+1
ok([u(pr, xr, (1, 2, 3), y) for y in ((12, 8), (5, 22), (30, 30), (14.5, 15))], (.5, 1.5, 4, 2.5)); ok(pr @ A(5, 22), (1470, 960, 1080))
ok((30*12+60*12, 30*22+60*7), (1080, 1080))
L = lambda p, x: (p[1]@x[0]/(p[0]@x[0]), p[1]@x[1]/(p[0]@x[0]), p[1]@x[1]/(p[0]@x[1]))
pf = A((30, 60), (43.2, 60)); xF = A((20, 10), (1440/86.4, 12)); ok(L(pf, xF), (1.22, 1.2, 1.180), 6e-4); ok(xF[1].prod(), 200); ok(L(p2, xd), (.875, 1, 1.143), 6e-4); ok(sqrt(1.22*1440/1220), 1.2, 1e-9)
ok(40/3, 13.333); rng = np.random.default_rng(3)
def puiss(p, m, N=20000):
    k = 0; t = rng.random((N, len(p), 1))
    for s in np.concatenate([t, 1-t], 2): k += not verdict(p, m*s/p)[1]
    return k/N
ok(puiss(p2, 1200), 1/9, .01); ok(puiss(A((30, 60), (60, 30), (40, 40), (24, 80), (80, 24)), 1200), .69, .012)
# Rose : à deux biens, faible implique fort
for _ in range(4000):
    p = np.exp(rng.normal(0, .7, (5, 2))); t = rng.random((5, 1)); x = np.hstack([t, 1-t])/p*np.exp(rng.normal(0, .15, (5, 1))); a, b = verdict(p, x); assert b or not a
n += 1
q = A((10, 20, 30), (20, 10, 30)); z = A((2, 4, 1), (4, 2, 1)); ok(couts(q, z), [[130, 110], [110, 130]]); V(q, z, (False, False))
q = A((30, 60), (60, 40), (10, 20)); z = A((20, 10), (10, 14), (4, 19)); ok(couts(q, z), [[1200, 1140, 1260], [1600, 1160, 1000], [400, 380, 420]]); G(q, z, [(1, 2), (2, 3), (3, 1), (3, 2)])
q = A((30, 60), (40, 60)); z = A((20, 10), (20.6, 9.6)); ok(couts(q, z), [[1200, 1194], [1400, 1400]]); V(q, z, (False, False)); ok(eff(q, z), 1, 1e-6)
# exercices
ok(couts(p2, A((24, 8), (8, 24))), [[1200, 1680], [1680, 1200]]); ok(couts(A((20, 50), (40, 30)), A((15, 8), (10, 12))), [[700, 800], [840, 760]])
ok(1200/90, 40/3); ok((24*30+8*60, 60*24+120*8, 60*20+120*10), (1200, 2400, 2400)); ok(couts(A((10, 20, 30), (20, 10, 30)), A((4, 3, 2), (3, 5, 1))), [[160, 160], [170, 140]])
ok(4*30+23*60, 1500); ok(40/3*103.2, 1376); ok(couts(A((30, 60), (40, 60)), A((12, 14), (15, 12))), [[1200, 1170], [1320, 1320]])
V(p2, A((0, 20), (20, 0)), (False, False)); ok(eff(p2, A((0, 20), (20, 0))), .5, 1e-6)
ok(couts(A((50, 60), (75, 60)), A((17, 25/3), (18, 0))), [[1350, 900], [1775, 1350]])
q = A((1, 3, 2), (2, 1, 3), (3, 2, 1)); z = A((1, 1, 2), (2, 1, 1), (1, 2, 1)); ok(couts(q, z), [[8, 7, 9], [9, 8, 7], [7, 9, 8]]); V(q, z, (True, False)); ok(eff(q, z), .875, 1e-6)
q = A((30, 60), (40, 60), (40, 100)); z = A((10, 15), (20, 4), (24, 1)); ok(couts(q, z), [[1200, 840, 780], [1300, 1040, 1020], [1900, 1200, 1060]]); G(q, z, [(1, 2), (1, 3), (2, 3)])
ok([u(pc, xc, (3, 2, 1), y) for y in ((5, 5), (20, 20))], (1.5, 4)); ok(pc @ A(5, 5), 450); ok((40*28, 30*12+60*21), (1120, 1620))
q = A((30, 60), (60, 30), (60, 50)); z = A((40, 0), (0, 40), (0, 24)); ok(couts(q, z), [[1200, 2400, 1440], [2400, 1200, 720], [2400, 2000, 1200]]); G(q, z, [(2, 3)])
ok(L(A((20, 50), (30, 60)), A((15, 8), (16, 7))), (1.329, 1.286, 1.343), 6e-4); ok(y.prod(), 206.7, .06); ok(240/13.2, 18.18)
q = A((20, 40), (40, 20)); z = A((10, 15), (14, 12)); ok(couts(q, z), [[800, 760], [700, 800]]); ok(eff(q, z), .95, 1e-6)
p4 = np.vstack([p3, A(20, 20, 20)]); x4 = np.vstack([x3, A(2, 2, 2)]); V(p4, x4, (True, False)); G(p4, x4, [(1, 2), (2, 3), (3, 1), (4, 1), (4, 2), (4, 3)]); ok(eff(p4, x4), .9, 1e-6)
x4[2] = (1, 1, 2); ok(couts(p4, x4)[:, 2], (90, 80, 70, 80)); ok(couts(p4, x4)[2], (90, 110, 70, 120)); V(p4, x4, (True, True)); G(p4, x4, [(1, 2), (1, 3), (2, 3), (4, 1), (4, 2), (4, 3)]); ok(p4 @ A(3, 0, 2), (90, 130, 80, 100)); ok(u(p4, x4, (3, 2, 1, 4), (3, 0, 2)), 2.5)
print(n, "contrôles sans écart")
