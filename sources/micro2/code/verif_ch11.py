"""Vérifie les nombres du chapitre 11 de Microéconomie 2 (exemples et exercices)."""
import numpy as np
from scipy.optimize import minimize_scalar, minimize
n = 0
def ok(a, b, tol=6e-3):
    global n; n += 1
    assert np.allclose(a, b, atol=tol, rtol=0), (n, a, b)
def mx(g, a, b): r = minimize_scalar(lambda x: -g(x), bounds=(a, b), method='bounded', options={'xatol': 1e-10}); return r.x, -r.fun
u = lambda t, q: t*q-q*q/2
# club
ok(mx(lambda p: (p-2)*(28-3*p), 2, 8), (17/3, 121/3)); W = 2*(u(8, 7/3)-14/3)+u(12, 19/3)-38/3; ok((W, 86-W, W-121/3), (65.8, 20.2, 25.5), .051); ok(mx(lambda p: (p-2)*(12-p), 2, 12), (7, 25)); ok(2*18+50, 86)
def deux(ns, nb, s=8, b=12, c=2): return mx(lambda p: (ns+nb)*(s-p)**2/2+(p-c)*(ns*(s-p)+nb*(b-p)), c, s)
ok(deux(2, 1), (10/3, 56.67)); ok(deux(1, 1), (4, 40)); ok(98/9, (8-10/3)**2/2); ok(3*18, 54); p = 10/3; W = 2*u(8, 8-p)+u(12, 12-p)-2*(28-3*p); ok((W-56.667, 86-W), (26.67, 2.67))
ok(mx(lambda p: (p-2)*(8-p), 2, 8), (5, 9)); ok(deux(1, 1, 10, 14), (4, 68)); ok(deux(3, 1, 10, 14), (3, 130)); ok(mx(lambda p: (p-4)*(10-p), 4, 10), (7, 9)); ok((50-20, 32, 130-80, 72-20), (30, 32, 50, 52))
def menu(ns, nb, s=8, b=12, c=2):          # résolution directe, avec les quatre contraintes
    f = lambda z: -(ns*(z[1]-c*z[0])+nb*(z[3]-c*z[2]))
    C = [lambda z: u(s, z[0])-z[1], lambda z: u(b, z[2])-z[3], lambda z: u(b, z[2])-z[3]-u(b, z[0])+z[1], lambda z: u(s, z[0])-z[1]-u(s, z[2])+z[3], lambda z: z[0]]
    r = minimize(f, [1, 1, 8, 20], constraints=[{'type': 'ineq', 'fun': g} for g in C]); return (*r.x, -r.fun)
ok(menu(2, 1), (4, 24, 10, 54, 66), .01); ok(menu(1, 1), (2, 14, 10, 62, 52), .01); ok(menu(2, 1, 10, 14), (6, 42, 12, 72, 108), .01); ok(menu(2, 1, c=0), (6, 30, 12, 48, 108), .01); ok(menu(2, 3)[0], 0, .01)
ok((u(12, 10)-54, u(12, 4)-24, u(8, 10)-54), (16, 16, -24)); ok((u(12, 6)-30, 3*18), (24, 54)); ok((24/4, 54/10), (6, 5.4))
# encadrement
def dW(P, q0, q1, c): return sum(a*(y-x)-b*(y*y-x*x)/2-c*(y-x) for (a, b), x, y in zip(P, q0, q1))
ok(dW([(60, .5), (40, .5)], (60, 20), (50, 30), 10), -50); ok(dW([(60, .5), (30, .5)], (50, 0), (50, 20), 10), 300); ok(dW([(20, 1), (10, 1)], (11.5, 1.5), (9, 4), 2), -6.25)
ok(mx(lambda p: (p-2)*(30-2*p), 2, 10), (8.5, 84.5)); ok(9*9+4*4, 97); ok((12/(1-1/3), 12/(1-1/1.5)), (18, 36)); ok(mx(lambda x: 2*(x-6)*(56-x)+2*(x-10)*(40-x), 10, 40), (28, 1664))
# lots
def sep(v, c=0): return sum(max(sum(x >= p for x in col)*(p-c) for p in col) for col in zip(*v))
def lot(v, c=0): s = [sum(x) for x in v]; return max(sum(x >= p for x in s)*(p-c) for p in s)
A = [(9, 3), (3, 9)]; ok((sep(A), lot(A), sep(A, 4), lot(A, 8)), (18, 24, 10, 8)); B = [(10, 2), (6, 6), (2, 10)]; ok((sep(B), lot(B), sep(B, 5), lot(B, 10)), (24, 36, 10, 6)); D = [(10, 10), (4, 4)]; ok((sep(D), lot(D)), (20, 20))
# Ramsey : maximisation directe
def ramsey(P, c, K):
    W = lambda q: -sum(a*x-b*x*x/2-c*x for (a, b), x in zip(P, q)); G = lambda q: sum((a-b*x-c)*x for (a, b), x in zip(P, q))-K
    q0 = np.array([(a-c)/b for a, b in P]); r = minimize(W, .7*q0, constraints={'type': 'ineq', 'fun': G}, options={'ftol': 1e-12}); return r.x, [a-b*x for (a, b), x in zip(P, r.x)], r.fun-W(q0)
q, p, l = ramsey([(60, .5), (40, .5)], 10, 1088); ok(q, (80, 48), .02); ok(p, (20, 16), .02); ok(l, 136, .02); m = 20-128**.5; ok((10+m, 2*m*m), (18.7, 150.9), .051); ok((.5*.5, .375*16/24), (.25, .25))
q, p, l = ramsey([(10, 1), (18, 1)], 2, 51.2); ok(q, (6.4, 12.8), .01); ok(p, (3.6, 5.2), .01); ok(l, 6.4, .01); ok(np.roots([1, -60, 500]), (50, 10)); ok(mx(lambda q: (12-q/5)*q-100, 0, 60), (30, 80)); ok(.5*6*30, 90); ok(mx(lambda k: 6800*k*(1-k), 0, 1), (.5, 1700))
# monopsone : recherche sur grille
L = np.linspace(0, 70, 70001)
def mine(m, a=10, b=1, v=70): w = np.maximum(a+b*L, m); pi = v*L-L*L/2-w*L; i = pi.argmax(); return L[i], w[i], pi[i]
for m, r in ((0, (20, 30, 600)), (40, (30, 40, 450)), (50, (20, 50, 200)), (60, (10, 60, 50))): ok(mine(m), r, .02)
for m, r in ((0, (18, 13)), (14, (20, 14)), (16, (24, 16)), (19, (21, 19)), (22, (18, 22))): ok(mine(m, 4, .5, 40)[:2], r, .02)
ok((.5*20*10, .5*9*6, 1650-750), (100, 27, 900)); ok((4/5, 1/2), (.8, .5)); ok(70-30+30, 10+60)
# CREG
F54 = 3*6*4.37; F52 = 3*(6*29.85+66.40); e54 = lambda q: 1.7787*min(q, 125)+4.1789*min(max(q-125, 0), 125)+4.812*min(max(q-250, 0), 750)+5.4796*max(q-1000, 0); e52 = lambda q, s: q*(8.1147*s+1.7807*(1-s))
ok((F54, F52, e54(250), e54(1000), e52(250, .2), e52(1000, .2), e52(1000, .35)), (78.7, 736.5, 744.7, 4353.7, 761.9, 3047.5, 3997.6), .051); ok((F54+e54(250), F52+e52(250, .2), F54+e54(1000), F52+e52(1000, .2), F52+e52(1000, .35)), (823, 1498, 4432, 3784, 4734), .51); ok((F54+e54(1000)-F52-1780.7)/6334, .302, 6e-4)
# train
def train(ns, nb, mini=0): return mx(lambda q: ns*(4*q-q*q/2)-2*q*nb+nb*18, mini, 6)
ok(train(2, 1), (3, 27)); ok(train(1, 1), (2, 20)); ok(train(2, 1, 4), (4, 26), .01); ok(train(1, 1, 4)[1], 18, .01); ok(mx(lambda q: 3*(4*q-q*q/2), 0, 6), (4, 24))
# exemples ajoutés à la relecture
sc = lambda a, p, b=.5: (a-p)**2/(2*b); ok((sc(60, 30), sc(60, 35), sc(40, 30), sc(40, 25)), (900, 625, 100, 225)); ok((20*(60+20), 25*50+15*30), (1600, 1700)); ok(625-900+225-100+1700-1600, -50)
fo = lambda c: mx(lambda p: (10-p)**2/2+(p-c)*(10-p), 0, 10); ok(fo(1), (1, 40.5)); ok(fo(2), (2, 32)); ok(100/2-10, 40)
ok(12*10-50-(12*4-8), 30); ok((8*4-8, 8*10-50-24), (24, 6)); ok(3*(24-8)+3*(5-2), 57); ok(2*(24-8)+(54-20), 66)
ok(sorted(np.roots([-.25, 40, -1200])), (40, 120)); ok(50-120/4, 20); ok(mx(lambda q: (40-q/4)*q-1200, 0, 160), (80, 400)); ok((50*4/5, 50*1/2), (40, 25))
print(n, "contrôles sans écart")
