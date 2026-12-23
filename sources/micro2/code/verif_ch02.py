"""Vérifie les nombres du chapitre 2 de Microéconomie 2 (exemples et exercices)."""
import numpy as np, random
from math import sqrt, log
n = 0
def ok(a, b, tol=6e-3):
    global n; n += 1
    assert np.allclose(a, b, atol=tol, rtol=0), (n, a, b)
def dem(b, c, p, m):                       # u = somme b log(x-c), dichotomie sur T
    b, c, p = map(lambda z: np.array(z, float), (b, c, p)); lo, hi = 0, (m + p@abs(c))/b.sum()+1
    f = lambda T: np.maximum(c+b*T/p, 0)
    for _ in range(200):
        T = (lo+hi)/2
        if p@f(T) < m: lo = T
        else: hi = T
    return f(T), T
P = [30, 60, 100]
for m, x, T in ((900, (15, 7.5, 0), 450), (1200, (20, 10, 0), 600), (1800, (26.67, 13.33, 2), 800), (600, (10, 5, 0), 300)):
    a, t = dem([1]*3, [0, 0, -6], P, m); ok(a, x); ok(t, T, 1e-3)
a, t = dem([1]*3, [0, 0, -6], [30, 60, 50], 900); ok(a, (13.33, 6.67, 2)); ok(t, 400)
a, t = dem([1]*3, [0, -2, -5], [10]*3, 50); ok(a, (3.5, 1.5, 0)); ok(t, 35)
a, t = dem([1]*4, [0, -2, -4, -8], [10, 20, 30, 40], 300); ok(a, (15.33, 5.67, 1.11, 0)); ok(t, 153.33)
B, C = [.5, .3, .2], [4, 3, 0]
for p, m, x in ((P, 1800, (29, 10.5, 3)), ([30, 60, 50], 1800, (29, 10.5, 6)), ([40, 60, 100], 1800, (22.25, 10.3, 2.92)), (P, 400, (5.67, 3.5, .2)), (P, 900, (14, 6, 1.2))):
    ok(dem(B, C, p, m)[0], x)
for m, w in ((1800, (.483, .35, .167)), (400, (.425, .525, .05)), (900, (.467, .4, .133))):
    s = dem(B, C, P, m)[0]*P/m; ok(s, w, 6e-4); ok(sum(s*(np.array(B)/s)), 1)
ok(np.array(B)/(dem(B, C, P, 900)[0]*P/900), (1.071, .75, 1.5), 6e-4)
# élasticités du ménage, différences finies
f = lambda p, m: dem(B, C, p, m)[0]; p = np.array(P, float); x = f(p, 1800); w = p*x/1800
E = np.array([[p[j]/x[i]*(f(p+1e-3*np.eye(3)[j], 1800)-f(p-1e-3*np.eye(3)[j], 1800))[i]/2e-3 for j in range(3)] for i in range(3)])
ok(E, [[-.931, -.103, 0], [-.057, -.8, 0], [-.08, -.12, -1]], 6e-4); ok(w@E, -w, 1e-5)
# tableaux à deux biens
def tab(w1, h1, e11):
    w2 = 1-w1; h2 = (1-w1*h1)/w2; e12 = -h1-e11; e21 = (-w1-w1*e11)/w2; e22 = -h2-e21; ok(w1*e12+w2*e22, -w2, 1e-12); return h2, e12, e21, e22
ok(tab(.25, .4, -.6), (1.2, .2, -.133, -1.067), 6e-4); ok(tab(.4, .5, -.3), (1.333, -.2, -.467, -.867), 6e-4)
ok((1+.1-.24)/.5, 1.72); ok(.25*4800/1200, 1); ok(.2*sqrt(25), 1)
# racines, indirecte, Roy
ces = lambda p, q, m: (m*q/(p*(p+q)), m*p/(q*(p+q))); ok(ces(30, 60, 1200), (26.67, 6.67)); ok((sqrt(26.6667)+sqrt(6.6667))**2, 60)
v2 = lambda p, q, m: m*m/(4*p*q); ok(v2(30, 60, 1200), 200); ok(v2(45, 45, 1200), 177.8, .06); ok(1800**3/27/180000, 1200)
ph = lambda q: v2(q, 60, 20*q+600); ok([ph(20), ph(30), ph(45)], (208.3, 200, 208.3), .06)
v3 = lambda q: q[3]**3/(27*q[0]*q[1]*q[2]); z = np.array([30, 60, 100, 1800.])
g = [(v3(z+1e-3*e)-v3(z-1e-3*e))/2e-3 for e in np.eye(4)]; ok(g[0], -40, 1e-3); ok(g[1], -20, 1e-3); ok(g[3], 2, 1e-5); ok(-np.array(g[:3])/g[3], (20, 10, 6), 1e-4)
vl = lambda p, m: np.array(B)@np.log(f(p, m)-C); h = 1e-3
ok((vl(p+[h, 0, 0], 900)-vl(p-[h, 0, 0], 900))/(2*h), -14/600, 1e-5); ok((vl(p, 900+h)-vl(p, 900-h))/(2*h), 1/600, 1e-6)
# retour à l'utilité par recherche au hasard : v(q,1) >= u, égalité approchée
random.seed(2); best = min(1/(4*q*((1-20*q)/10)) for q in (random.uniform(1e-4, .0499) for _ in range(20000))); ok(best, 200, .01)
ok(1/1200*30, 1/40, 1e-9); ok((1200*100/6000, 1200*400/6000), (20, 80)); ok((1200*.125/3, 1200*.25/3), (50, 100))
# composite, compléments, divers
U = lambda x, M: x*M*M/24000; ok(U(20, 1200), 1200); ok(U(20, 1000), 833.33); ok(20*600/72*600/120, 833.33); ok(U(20, 600), 300); ok(20*600/90*600/70, 1142.9, .06)
ok(1800/450, 4); ok(900+0, 15*30+7.5*60); ok(15*6, 90); ok(1200/2/60*1.0, 10)
assert 1/4050 > 1/4500                       # exercice 19 d
# quasi-convexité de l'utilité indirecte du ménage, au hasard
for _ in range(3000):
    s = [np.array([random.uniform(10, 120) for _ in range(3)]+[random.uniform(1500, 4000)]) for _ in (0, 1)]; t = random.random(); q = (1-t)*s[0]+t*s[1]
    V = lambda s: 3*log(s[3])-log(s[0]*s[1]*s[2]); assert V(q) <= max(V(s[0]), V(s[1]))+1e-9
random.seed(3); G = np.array([np.diff(np.sort([0]+[random.random() for _ in range(2)]+[1])) for _ in range(60000)]).mean(0); ok(G, 1/3)
print(n, "contrôles, aucun écart")
