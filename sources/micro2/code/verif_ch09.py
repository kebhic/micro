"""Vérifie les nombres du chapitre 9 de Microéconomie 2 (exemples et exercices)."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from math import sqrt
n = 0
def ok(a, b, tol=6e-3):
    global n; n += 1
    assert np.allclose(a, b, atol=tol, rtol=0), (n, a, b)
def lt(F): r = minimize_scalar(lambda y: F/y+y, bounds=(.1, 99), method='bounded'); return r.x, r.fun
def ct(N, a, b, F): p = brentq(lambda p: N*p/2-a+b*p, .01, 999); return p, p/2, p*p/2-F-p*p/4
ok(lt(100), (10, 20)); ok(ct(60, 1000, 20, 100)[0], 20); ok(ct(60, 1200, 20, 100), (24, 12, 44)); ok(ct(80, 1200, 20, 100)[2], 0); ok(ct(60, 1005, 20, 100)[0], 20.1)
ok(lt(36), (6, 12)); ok(ct(40, 360, 10, 36), (12, 6, 0)); ok(ct(40, 240, 10, 36), (8, 4, -20)); ok(ct(20, 240, 10, 36), (12, 6, 0)); ok(ct(2, 105, 4, 100), (21, 10.5, 10.25)); ok((1000-440)/10, 56)
def rob(p): m = 12+p*p; return m/2/p-2*p, m/2+p*p-12
ok(rob(2), (0, 0)); ok(rob(1), (4.5, -4.5)); ok(rob(3), (-2.5, 7.5)); ok((2*3-2*1)/4, 1); ok(-(2*3-2)/4, -1)
def dep(al, s, Om, k=400):
    M = np.array(al).T@np.array(s); v = np.ones(len(M))/len(M)
    for _ in range(k): v = M@v
    return v, v/np.array(Om), np.array(s)@v, M
a3 = [[.6, .2, .2], [.4, .4, .2], [.4, .2, .4]]; I3 = np.eye(3)
v, p, m, M = dep(a3, I3, [100, 50, 25]); ok(v, (.5, .25, .25)); ok(p/p[0], (1, 1, 2)); v, p, _, _ = dep([[.2, .4, .4]]+a3[1:], I3, [100, 50, 25]); ok(v, [1/3]*3); ok(p/p[0], (1, 2, 4))
for k, x in ((0, .333), (1, .467), (2, .493), (3, .499)): ok(dep(a3, I3, [1]*3, k)[0][0], x, 6e-4)
ok(1-3*.2, .4); v, p, m, _ = dep(a3, I3, [80, 50, 25]); ok(p/p[1], (1.25, 1, 2)); ok(np.array(a3)[:, 0]*m/p[0], (48, 16, 16)); v, p, m, _ = dep(a3, I3, [100, 50, 25]); ok(np.array(a3)[:, 0]*m/p[0], (60, 20, 20))
b2 = [[.5, .5], [.25, .75]]; v, *_ = dep(b2, np.eye(2), [10, 10]); ok(v[1]/v[0], 2); v, _, m, M = dep(b2, [[.5, 0], [.5, 1]], [10, 10]); ok(M, [[.375, .25], [.625, .75]]); ok(v[1]/v[0], 2.5); ok(m/v[0], (.5, 3))
for k, x in ((1, .375), (2, .344), (3, .336)): ok(dep(b2, np.eye(2), [1, 1], k)[0][0], x, 6e-4)
L = lambda A: np.linalg.inv(np.eye(len(A))-np.array(A)); A = [[.2, .3], [.4, .1]]; l = np.array([1.2, .3]); ok(L(A), [[1.5, .5], [.667, 1.333]], 6e-4); ok(l@L(A), (2, 1)); x = L(A)@[10, 20]; ok(x, (25, 33.33)); ok(l@x, 40)
ok(l@np.array(A), (.36, .39)); ok(l@np.array(A)@np.array(A), (.228, .147), 6e-4); ok(l+l@np.array(A)+l@np.array(A)@np.array(A), (1.788, .837), 6e-4); ok((2-1.56, 1-.69), (.44, .31)); ok(np.array([.6, 0])@L(A), (.9, .3))
p = np.array([.5, .3])@L([[.1, .3], [1, .1]]); ok(p, (1.47, .82)); ok(p@[.2, .4]+1.2, 1.82); ok((.2*p[0], .4*p[1]), (.29, .33)); p = np.array([1.2, .5])@L([[.2, .1], [.4, .1]]); ok(p, (1.88, .76))
P, Q = np.array([2, 1]), np.array([1, 2]); A1, A2, B1, B2 = map(np.array, ([2, 4], [0, 4], [4, 0], [4, 2])); ok((P@A1, P@B1, Q@A2, Q@B2), [8]*4); ok((P@A2, Q@A1, Q@B1, P@B2), (4, 10, 4, 10)); ok((P@(A2+B2), Q@(A1+B1)), (14, 14)); ok((P@(2*A2+B2), Q@(2*A1+B1)), (18, 24)); ok(2*A1+B1, (8, 8)); ok(2*A2+B2, (4, 10))
g = lambda m: 5+(m-50)/20; ok((g(400), g(800), g(500), g(700)), (22.5, 42.5, 27.5, 37.5))
mm = (np.arange(300000)+.5)*1500/300000; pain = lambda p, m: np.where(m <= 600+10*p, m/p, 20-(m-1200)/p); ok([pain(p, mm).mean() for p in (30, 50, 75)], (17, 12.87, 9.8)); ok([float(pain(p, 1350)) for p in (30, 50, 75)], (15, 17, 18))
ok(np.linalg.solve([[2, -1], [-1, 2]], [23, 20]), (22, 21)); ok(43/2, 21.5); ok(np.linalg.solve([[3, -1], [-2, 4]], [10, 0]), (4, 2)); ok(np.linalg.solve([[3, 1], [1, 3]], [80, 80]), (20, 20)); ok(np.linalg.solve([[3, 1], [1, 3]], [3, 0]), (1.125, -.375))
ok(.4/.8, .5); ok(10/.8*.4, 5); A = [[.1, .4], [.2, .3]]; ok(np.array([.7, .3])@L(A), (1, 1)); ok(L(A)@[10, 10], (20, 20)); assert (np.linalg.inv(np.eye(2)-np.array([[.6, .5], [.5, .6]])) < 0).all()
A = [[.1, .3, .1], [0, .2, .1], [.1, .1, .2]]; ok(np.array([.8, .4, .6])@L(A), (1, 1, 1)); t = .2*L(A)[0]; ok(L(A)[0], (1.133, .450, .198), 6e-4); ok(t, (.227, .090, .040), 6e-4); ok((t@[10, 70, 20], t@[10, 30, 60]), (9.35, 7.34)); ok(t*[10, 70, 20], (2.27, 6.30, .79)); ok(t*[10, 30, 60], (2.27, 2.70, 2.37)); ok(L(A)[0]*[20, 100, 80], (22.66, 44.96, 15.83)); ok(.2*L(A)[0]@[20, 100, 80], 16.69); assert 5**-8/6 < 1e-6 < 5**-7/6
print(n, "contrôles sans écart")
