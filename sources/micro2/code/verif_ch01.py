"""Vérifie les nombres du chapitre 1 de Microéconomie 2 (exemples et exercices)."""
from math import sqrt, isclose, log
import random
n = 0
def ok(a, b, tol=6e-3):
    global n; n += 1
    assert abs(a - b) <= tol, (n, a, b)
ok(20*10*6, 1200); ok(30*10*4, 1200); ok(12*12*8, 1152)
def liste(l, rang): return {x: sum(2.0**-(k+1) for k, y in enumerate(l) if rang[x] > rang[y]) for x in l}
r = dict(c=2, a=1, d=1, b=0)
u = liste("abcd", r); ok(u["c"], .8125, 0); ok(u["a"], .25, 0); ok(u["d"], .25, 0); ok(u["b"], 0, 0)
u = liste("dcba", r); ok(u["c"], .6875, 0); ok(u["a"], .125, 0); ok(u["b"], 0, 0)
def diag(v, x):
    a, b = 0, max(x)
    for _ in range(60):
        t = (a+b)/2
        if v([t]*len(x)) >= v(x): b = t
        else: a = t
    return b
f1 = lambda x: x[0]*x[1]; f2 = lambda x: x[0]+2*x[1]; f3 = lambda x: sqrt(x[0])+sqrt(x[1]); f4 = lambda x: min(2*x[0], x[1]); f5 = lambda x: x[0]*x[1]*x[2]
for f, v in ((f1, 14.14), (f2, 13.33), (f3, 14.57), (f4, 10)): ok(diag(f, (20, 10)), v)
ok(diag(f5, (20, 10, 6)), 10.63); ok(diag(f5, (8, 27, 1)), 6)
for f, v in ((f1, 10), (f2, 15), (f4, 10)): ok(diag(f, (5, 20)), v)
ok(20/2**11, .0098, 1e-4); assert 20/2**14 > .001 >= 20/2**15 and 20/2**10 > .01
ok(sqrt(50), 7.07)                                   # satiété et diagonale
ok(4000**(1/3), 15.87); ok(32000**(1/3), 31.75)
h = lambda q: 60*q - q*q/4
ok(h(20), 1100); ok(h(10), 575); ok(h(30), 1575); ok(1000+h(20), 2100); ok(1500+h(10), 2075)
ces = lambda x, p: ((x[0]**p + x[1]**p)/2)**(1/p)
for p, v in ((1, 15), (.5, 14.57), (-1, 13.33)): ok(ces((20, 10), p), v)
for p, v in ((1, 10), (.5, 9), (-1, 6.4)): ok(ces((16, 4), p), v)
ok(ces((16, 4), 1e-7), 8); ok(ces((20, 10), 1e-7), 14.14)
for x in ((16, 4), (9, 9), (25, 1), (36, 0)): ok(ces(x, .5), 9)
ok(ces((20.5, 2.5), .5), 9.33); ok(ces((9, 0), .5), 2.25)
ok(10+5/sqrt(2), 13.54); ok(10-5/sqrt(2), 6.46); ok(2.25/1.75, 1.29)
# TMS et dérivées croisées, par différences finies
def d(f, x, i, e=1e-4): y = list(x); z = list(x); y[i] += e; z[i] -= e; return (f(y)-f(z))/(2*e)
def d12(f, x, e=1e-2): return (f((x[0]+e, x[1]+e))-f((x[0]+e, x[1]-e))-f((x[0]-e, x[1]+e))+f((x[0]-e, x[1]-e)))/(4*e*e)
x = (20, 10)
for f, s in ((f1, 1), (lambda x: log(x[0])+log(x[1]), 0), (lambda x: -1/(x[0]*x[1]), -1/40000)):
    ok(d(f, x, 0)/d(f, x, 1), .5, 1e-5); ok(d12(f, x), s, 1e-7)
for f in (lambda x: log(x[0])+2*log(x[1]), lambda x: x[0]*x[1]**2): ok(d(f, x, 0)/d(f, x, 1), .25, 1e-5)
for k in (.5, 1, 2): ok(d12(lambda x: (x[0]*x[1])**k, (2, 3)), k*k*6**(k-1), 1e-3); ok(d12(lambda x: -(x[0]*x[1])**-k, (2, 3)), -k*k*6**(-k-1), 1e-3)
for (a, b), t in (((16, 4), .5), ((9, 9), 1), ((25, 1), .2)): ok(d(lambda x: ces(x, .5), (a, b), 0)/d(lambda x: ces(x, .5), (a, b), 1), t, 1e-5)
# classements de trois options
from itertools import product
c = {tuple(sorted(set(v)).index(w) for w in v) for v in product(range(3), repeat=3)}; ok(len(c), 13, 0)
# quasi-concavité de la CES et de min(x1+2x2, 2x1+x2), au hasard
random.seed(1)
for _ in range(4000):
    a = [random.uniform(.1, 50) for _ in range(2)]; b = [random.uniform(.1, 50) for _ in range(2)]; t = random.random(); m = [(1-t)*p+t*q for p, q in zip(a, b)]
    for p in (.5, .9, -1, -4): assert ces(m, p) >= min(ces(a, p), ces(b, p)) - 1e-9
    g = lambda x: min(x[0]+2*x[1], 2*x[0]+x[1]); assert g(m) >= min(g(a), g(b)) - 1e-9
print(n, "nombres vérifiés, aucun écart")
