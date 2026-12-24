"""Contrôle des nombres du chapitre 2, « Des achats à l'utilité »."""
import itertools as it, math
import numpy as np
from scipy.optimize import linprog
n = 0
def ok(a, b, tol=6e-3):
    global n
    a, b = np.array(a, float).ravel(), np.array(b, float).ravel(); assert a.shape == b.shape and (abs(a-b) <= tol).all(), (a, b); n += 1
def E(P, X): P, X = np.array(P, float), np.array(X, float); return P@X.T-(P*X).sum(1)[:, None]
def garp(P, X):
    a = E(P, X).round(9); R = a <= 0
    for k in range(len(a)): R |= R[:, [k]] & R[[k], :]
    return not (R & (a.T < 0)).any()
def cyc(c):
    d = c.copy()
    for k in range(len(d)): d = np.minimum(d, d[:, [k]]+d[[k], :])
    return d.diagonal().min()
def harp(P, X): P, X = np.array(P, float), np.array(X, float); return cyc(np.log(P@X.T/(P*X).sum(1)[:, None])) > -1e-9
def ql(P, X): return cyc(E(P, X)) > -1e-9
def afriat(a, U, L): return all(U[s] <= U[t]+L[t]*a[t, s]+1e-9 for t in range(len(U)) for s in range(len(U)))
def bornes(P, X, p0, m0, test=garp, N=20000):
    q = [x for x in np.linspace(0, m0/p0[0], N+1) if test(P+[p0], X+[(x, (m0-p0[0]*x)/p0[1])])]; return q[0], q[-1]
P, X = [(30, 60), (60, 30), (40, 40)], [(20, 10), (10, 20), (15, 15)]; D = X[:2]+[(18, 18)]
ok(E(P, X), [0, 300, 150, 300, 0, 150, 0, 0, 0]); ok(E(P, D), [0, 300, 420, 300, 0, 420, -240, -240, 0]); ok((garp(P, X), garp(P, D), garp([(40, 40)]*2, D[:2])), (1, 1, 1))
def u(P, X, U, L): return lambda x: min(U[t]+L[t]*(np.dot(P[t], x)-np.dot(P[t], X[t])) for t in range(len(U)))
ok(afriat(E(P, X), [0]*3, [1]*3), 1); ok(afriat(E(P, D), [-240, -240, 0], [1]*3), 1); ok(afriat(E(P, D), [-240, -240, 0], [4/7, 4/7, 1]), 1); ok(afriat(E(P, D), [-240, -240, 0], [.57, .57, 1]), 0)
v = u(P, D, [-240, -240, 0], [1]*3); ok([v(x) for x in D+[(15, 15), (24, 8), (40, 0), (0, 40)]], [-240, -240, 0, -240, -240, -240, -240]); ok([v(x) for x in ((12, 24), (24, 12), (18, 18))], [0]*3)
C = [(10, 20, 30), (30, 10, 20), (20, 30, 10)], [(2, 1, 2), (2, 2, 1), (1, 2, 2)]; ok(E(*C), [0, -10, 10, 10, 0, -10, -10, 10, 0]); ok(garp(*C), 0)
# tranches
c1 = lambda x: 7*min(x[0], 7)+20*max(x[0]-7, 0)+10*x[1]; ok((c1((7, 7)), c1((12, 0)), c1((0, 12)), 7+71/20, 71/10), (119, 149, 120, 10.55, 7.1)); q = lambda x: x[0]**2+x[1]**2
ok((q((0, 12)), q((10.55, 0)), q((7, 7.1))), (144, 111.3, 99.4), .06); g = np.linspace(0, 10.55, 5000); ok(max(q((a, (120-c1((a, 0)))/10)) for a in g), 144)
# prévoir
ok(bornes(P, X, (10, 10), 320), (8, 24)); ok(bornes(P, X, (10, 10), 300), (10, 20)); ok(bornes(P, X, (10, 10), 320, harp), (10.667, 21.333)); ok(bornes(P[:1], X[:1], (10, 10), 320), (0, 24)); ok(bornes(P, X, (20, 50), 1200), (10, 60)); ok(bornes(P, X, (60, 120), 2400), (0, 40)); ok(bornes(P, X, (10, 10), 100), (0, 10)); ok(bornes(P+[(40, 40)], X+[(30, 30)], (10, 10), 320), (8, 24))
ok([np.dot(p, x) for p, x in (((20, 50), X[0]), ((20, 50), X[2]), ((20, 50), X[1]))], (900, 1050, 1200))
# formes
H = [(30, 60), (60, 30)], [(20, 10), (36, 8)]; ok(E(*H), [0, 360, -900, 0]); ok((garp(*H), harp(*H), ql(*H)), (1, 0, 0)); ok((1560/1200*1500/2400, 22.5*30+300, 22.5*60+150), (.8125, 975, 1500)); ok((ql(P, X), ql(P, D), harp(P, X), harp(P, D)), (1,)*4); ok((1.25**2, 1.35*1200/1440, 1.25*1.35/1.2), (1.5625, 1.125, 1.41))
c = {(1, 2): 3, (2, 1): -2, (1, 3): 5, (3, 1): -4, (2, 3): 1, (3, 2): 0}; f = {1: -4, 2: -1, 3: 0}; ok(all(f[s] <= f[t]+w for (t, s), w in c.items()), 1)
# programme linéaire
def pl(a):
    T = len(a); G = []
    for t, s in it.permutations(range(T), 2): r = np.zeros(2*T+1); r[s] += 1; r[t] -= 1; r[T+t] = -a[t, s]; r[-1] = -1; G.append(r)
    return linprog(np.eye(2*T+1)[-1], G, np.zeros(len(G)), bounds=[(None, None)]*T+[(1, None)]*T+[(0, None)]).fun
W = E([(30, 60), (60, 30)], [(10, 15), (15, 10)]); ok(W, [0, -150, -150, 0]); ok((pl(E(*C)), pl(W), pl(100*W), pl(E(P, X)), pl(E(P, D))), (10, 150, 15000, 0, 0)); ok(1050/1200, .875)
# exercices
T1 = [(10, 20), (20, 10), (20, 20)], [(20, 10), (10, 20), (20, 20)]; ok(E(*T1), [0, 100, 200, 100, 0, 200, -200, -200, 0]); ok(afriat(E(*T1), [-200, -200, 0], [1]*3), 1); w = u(*T1, [-200, -200, 0], [1]*3); ok([w(x) for x in T1[1]+[(15, 15), (30, 5)]], [-200, -200, 0, -200, -200])
ok(E([(20, 20), (10, 30)], [(20, 20), (30, 10)]), [0, 0, 200, 0]); ok(E([(10, 10), (20, 10)], [(10, 20), (20, 10)]), [0, 0, -100, 0]); ok(garp([(10, 10), (20, 10)], [(10, 20), (20, 10)]), 0); ok(E([(20, 10), (10, 20)], [(15, 5), (5, 15)]), [0, -100, -100, 0])
Z = [(20, 20), (10, 30)], [(20, 20), (10, 10)]; ok(E(*Z), [0, -400, 400, 0]); ok((ql(*Z), afriat(E(*Z), [0, -400], [1, 1])), (1, 1)); ok((200**.5, 200**.5/1200, 15/1200, 200**.5+200**.5/8, 20*200**.5), (14.14, .0118, .0125, 15.91, 282.8), .05)
K = [(10, 10), (20, 10), (10, 40)], [(25, 35), (15, 20), (30, 35)]; ok(E(*K), [0, -250, 50, 350, 0, 450, -50, -750, 0]); ok((garp(*K), harp(*K), afriat(E(*K), [-50, -750, 0], [1, 2, 1]), 350/600*850/500), (1, 0, 1, .992)); k = u(*K, [-50, -750, 0], [1, 2, 1])
for x in ((10, 10), (40, 5), (3, 50)): ok(k(x), min(10*x[0]+10*x[1]-650, 40*x[0]+20*x[1]-1750, 10*x[0]+40*x[1]-1700))
ok([np.dot((10, 20), x) for x in K[1]], (950, 550, 1000)); ok(bornes(*K, (10, 20), 600), (13.333, 60)); ok(garp(K[0]+[(10, 20)], K[1]+[(10, 25)]), 0); ok((10*10+20*25, 20*10+10*25), (600, 450))
ok(bornes(P[:1], X[:1], (40, 60), 1400), (0, 20)); ok(bornes(P[:1], X[:1], (40, 60), 1200), (0, 30)); ok(E([(40, 40)]*3, [(10, 20), (20, 10), (18, 18)]), [0, 0, 240, 0, 0, 240, -240, -240, 0])
uh = lambda x: min(5/6*np.dot(P[0], x)/1200, 5/6*np.dot(P[1], x)/1200, 40*sum(x)/1440); ok([uh(x) for x in D], [5/6, 5/6, 1]); ok(uh((3, 7))*1440, v((3, 7))+1440)
print(n, "contrôles sans écart")
