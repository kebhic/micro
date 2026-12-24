"""Vérifie les nombres du chapitre 8 de Microéconomie 2 (exemples et exercices)."""
import numpy as np
from math import sqrt, log
from scipy.optimize import minimize, minimize_scalar
n = 0
def ok(a, b, tol=6e-3):
    global n; n += 1
    assert np.allclose(a, b, atol=tol, rtol=0), (n, a, b)
def mx(g, a, b): r = minimize_scalar(lambda x: -g(x), bounds=(a, b), method='bounded', options={'xatol': 1e-10}); return r.x, -r.fun
f = lambda E, K: 4*(E*K)**.25
def LT(p, w, r):
    s = minimize(lambda z: -(p*f(*np.exp(z))-w*np.exp(z[0])-r*np.exp(z[1])), [2., 2.], method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-13, 'maxiter': 9999}); E, K = np.exp(s.x); return E, K, f(E, K), -s.fun
def CT(p, w, r, K): E, v = mx(lambda E: p*f(E, K)-w*E-r*K, 1e-6, 2000); return E, f(E, K), v
ok((f(64, 64), f(128, 128)), (32, 45.3), .05); ok(LT(8, 1, 1), (64, 64, 32, 128), .01); ok(LT(8, 4, 1), (8, 32, 16, 64), .01)
ok(8*.5*32, 128); ok(((192)*2, 10+10), (384, 20))
def cout(w, r, h, lo=1e-6, hi=1e4): return mx(lambda E: -(w*E+r*h(E)), lo, hi)          # h(E) : machines nécessaires
E, c = cout(1, 1, lambda E: 4096/E); ok((E, -c), (64, 128), .01); E, c = cout(4, 1, lambda E: 4096/E); ok((E, -c, 4096/E), (32, 256, 128), .01)
ok(LT(8, 1, 1)[2]/4, 8)                                                                # coût marginal
for w, r in ((1, (400, 200, 200)), (4, (900, 150, 300))): E, c = cout(w, 1, lambda E: 1/(1/100-1/E), 100.001, 5000); ok((-c, E, 1/(1/100-1/E)), r, .02)
for w, r in ((1, (200, 100, 100)), (4, (400, 50, 200))): E, c = cout(w, 1, lambda E: 1e4/E); ok((-c, E, 1e4/E), r, .02)
for w, r in ((1, (50, 25, 25)), (4, (80, 4, 64))): E, c = cout(w, 1, lambda E: (10-sqrt(E))**2, 1e-6, 100); ok((-c, E, (10-sqrt(E))**2), r, .02)
ok((600/900, 200/400, 16/80, 2.25, 1.6), (.67, .5, .2, 900/400, 80/50)); ok((.9*.5, .2*.5), (.45, .1))
d = 1e-2; ok(((LT(8, 1+d, 1)[2]-LT(8, 1-d, 1)[2])/2/d, (LT(8+d, 1, 1)[0]-LT(8-d, 1, 1)[0])/2/d), (-16, 16), .05)
x, v = mx(lambda x: 5*sqrt(x)-2*x, 0, 50); ok((v, x), (25/8, 25/16))
def coh(q, z): M = np.array(q)@np.array(z).T; return (M <= np.diag(M)[:, None]+1e-9).all(), M
o, M = coh([[10, 5], [10, 4]], [[20, -10], [22, -13]]); assert not o; ok(M, [[150, 155], [160, 168]])
o, M = coh([[8, 1, 1], [8, 4, 1], [8, 2, 1]], [[32, -64, -64], [16, -8, -32], [0, 0, 0]]); ok(M[2][:2], (64, 80)); ok((2/3*128+64/3, 128/sqrt(2)), (106.7, 90.5), .05)
bt = lambda x, o: min(y+w/p*(x-a) for p, w, a, y in o); O = [(4, 1, 16, 8), (4, 2, 4, 4), (6, 2, 9, 6)]; ok((bt(9, O[:2]), bt(9, O)), (6.25, 6)); ok(bt(8, O[:2]), 6)
ct = lambda y, K: y**4/256/K+K
ok([ct(y, 64) for y in (16, 32, 48)], (68, 128, 388)); ok([y*y/8 for y in (16, 32, 48)], (32, 128, 288)); ok([y*y/16 for y in (16, 32, 48)], (16, 64, 144))
y, v = mx(lambda y: -ct(y, 64)/y, 1, 60); ok((y, -v, y/8), (24.31, 3.51, 3.04)); y, v = mx(lambda y: -ct(y, 16)/y, 1, 60); ok((y, -v, y/8), (12.2, 1.75, 1.52), .05)
ok(CT(8, 4, 1, 64), (10.08, 20.16, 56.95)); ok(8*32-4*64-64, -64); ok(ct(16, 16), 32)
# exercices
ok(mx(lambda x: 10*sqrt(x)-x, 0, 99), (25, 25), .01); ok((2*16**2/8, 1/(1+1)), (64, .5)); ok(mx(lambda x: x/(1+x*x), 0, 9), (1, .5))
E, c = cout(4, 1, lambda E: 100/E); ok(-c, 40); E, c = cout(4, 9, lambda E: 1/E); ok(-c, 12)
E, c = cout(1, 4, lambda E: 1/(1-1/E), 1.0001, 50); ok((E, 1/(1-1/E), -c), (3, 1.5, 9)); ok(log(4/3)/log(2), .415, 6e-4); ok((1/16)**.5, .25); ok(.5/1.5, 1/3)
ok(.3*-.35+.7*.15, 0); ok(LT(10, 4, 1), (12.5, 50, 20, 100), .01)
s = minimize(lambda z: -(9*np.exp((z[0]+z[1])/3)-np.exp(z[0])-np.exp(z[1])), [2., 2.], method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-12}); ok((np.exp(s.x[0]), -s.fun), (27, 27), .01); ok(np.linalg.det([[3, -4], [-4, 5]]), -1)
q, z = [[4, -1], [4, -2], [6, -2]], [[8, 16], [4, 4], [6, 9]]; o, M = coh(q, z); assert o; ok(M, [[16, 12, 15], [0, 8, 6], [16, 16, 18]]); ok(np.array(z)@[4, -1.5], (8, 10, 10.5)); ok(16/1.5, 10.67)
o, M = coh([[10, -5], [10, -8]], [[20, 10], [24, 12]]); assert not o; ok(M[0], (150, 180))
ok(CT(16, 1, 1, 64), (161.3, 40.3, 419.8), .06); ok(LT(16, 1, 1), (256, 256, 64, 512), .05)
ok(LT(12, 1, 4), (72, 18, 24, 144), .02); ok(LT(12, 3, 4), (13.9, 10.4, 13.9, 83.1), .06); ok(CT(12, 3, 4, 18), (16.6, 16.6, 77.8), .06); ok((144-77.8, 144-83.1), (66.2, 60.9))
ok((96, 128/sqrt(2.5)), ((128+64)/2, 81), .06); ok(LT(6, 1, 1)[2], 24, .01)
print(n, "contrôles sans écart")
