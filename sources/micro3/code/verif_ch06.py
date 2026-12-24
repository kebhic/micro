"""Contrôles du chapitre 6, « Comparer des risques ». Lancer : python code/verif_ch06.py"""
import numpy as np
from math import exp, log, cosh, sqrt
from scipy.optimize import brentq
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    bon = np.allclose(a, b, atol=tol); ok += bon; ko += not bon
    if not bon: print("ÉCART", nom, a, b)
ar = lambda l: (np.array(l[0], float), np.array(l[1], float))
def m(l): x, p = ar(l); return x @ p
def var(l): x, p = ar(l); return (x - x@p)**2 @ p
def S(l, t): x, p = ar(l); return [float(np.maximum(s - x, 0) @ p) for s in t]
def F(l, t): x, p = ar(l); return [float(p[x <= s].sum()) for s in t]
def ln(l): x, p = ar(l); return exp(np.log(x) @ p)
def rac(l): x, p = ar(l); return (np.sqrt(x) @ p)**2
def inv(l): x, p = ar(l); return 1/((1/x) @ p)
h = [.5, .5]; q = [.25, .5, .25]
A, B, C = ([300, 700], h), ([100, 500, 900], q), ([100, 900], h); D, E = ([100, 600], [.2, .8]), ([400, 900], [.8, .2])
sec, irr = ([100, 500, 900], [.4, .4, .2]), ([100, 500, 900], [.2, .4, .4])
v("irrigation", [F(sec, [100, 500, 900]), F(irr, [100, 500, 900])], [[.4, .8, 1], [.2, .6, 1]]); v("écart", m(irr)-m(sec), 160); v("910", m(([1000, 100], [.9, .1])), 910)
v("équivalents", [rac(A), rac(B), rac(C), ln(A), ln(B), ln(C)], [479, 449, 400, 458, 387, 300], .6)
g = [300, 500, 700, 900]; v("aires", [S(l, g) for l in (A, B, C)], [[0, 100, 200, 400], [50, 100, 250, 400], [100, 200, 300, 400]])
X, Y = ([200, 600], h), ([100, 400, 700], q); v("faux éclatement", [m(X), m(Y), var(X), var(Y), S(X, [400])[0], S(Y, [400])[0]], [400, 400, 40000, 45000, 100, 75])
D1 = ([100, 800], h); v("moyennes", [S(A, [300, 700, 800]), S(D1, [300, 700, 800])], [[0, 200, 300], [100, 300, 350]]); v("400 sûrs", [S(A, [400, 700]), S(([400], [1]), [400, 700])], [[50, 200], [0, 300]])
v("jumeaux", [m(D), m(E), var(D), var(E)], [500, 500, 40000, 40000]); v("jumeaux EC", [rac(D), rac(E), ln(D), ln(E)], [466, 484, 419, 470], .6); v("jumeaux aires", [S(D, [400, 600]), S(E, [400, 600]), S(D, [500]), S(E, [500])] [0:2], [[60, 100], [0, 160]])
v("croisement", [S(D, [500])[0], S(E, [500])[0]], [80, 80])
E1 = ([390, 940], [.8, .2]); v("E'", [m(E1), var(E1)], [500, 48400]); v("E' EC", [rac(E1), ln(E1)], [481, 465], .6); v("A et D", [S(A, [400, 600]), S(D, [400, 600])], [[50, 150], [60, 100]])
v("villages", [np.cumsum(sorted(x)) for x in ([200, 200, 500, 700], [100, 300, 500, 700], [150, 150, 650, 650])], [[200, 400, 900, 1600], [100, 400, 900, 1600], [150, 300, 950, 1600]])
def ep(du, y1, l): x, p = ar(l); return brentq(lambda s: -du(y1-s) + du(x+s) @ p, -.99*x.min(), .99*y1)
Z = ([400, 1600], h); d = [lambda c: c**-.5, lambda c: np.exp(-.002*c), lambda c: 1/c]
v("épargnes", [ep(f, 1000, Z) for f in d], [126.2, 148.4, 155.7], .1); v("cosh", log(cosh(1.2))/.004, 148.4, .1); v("quadratique", ep(lambda c: 1-c/2000, 1000, Z), 0)
v("prime de précaution", 1000-inv(Z), 360); v("prime de risque", 1000-ln(Z), 200)
s1, s2 = ([600, 700, 1300], [.5, .25, .25]), ([1000, 300, 900], [.5, .25, .25]); v("séparer", [ln(s1), ln(s2)], [757, 721], .6); v("séparer m, var", [m(s1), m(s2), var(s1)-var(s2)], [800, 800, 0])
def pl(r, p, a=.002): r, p = np.array(r), np.array(p); return brentq(lambda z: p @ (r*np.exp(-a*z*r)), 1, 5000)
v("placement", [pl([-.5, 2], [.1, .9]), pl([-.5, 1, 3], [.1, .45, .45])], [717, 775], .5); ec = lambda r, p, z: -log(np.array(p) @ np.exp(-.002*z*np.array(r)))/.002
for k, z, c in ((0, 716.7, 681.4), (.25, 720.6, 674.9), (.5, 732.2, 655.5), (.75, 751, 622.4), (1, 774.7, 574.6)):
    r, p = [-.5, 2-k, 2+k], [.1, .45, .45]; w = pl(r, p); v("éclater le gain", [w, ec(r, p, w)], [z, c], .06)
v("ln 36", log(36)/.005, 716.7, .05); v("2/(az)", 2/(.002*717), 1.39, .01)
v("ex 1", [m(([200, 400], [.3, .7])), m(([200, 400, 600], [.5, .3, .2]))], [340, 340]); Y7 = ([100, 500, 900], [.2, .6, .2]); v("ex 7", [*S(Y7, [300, 500]), var(Y7), var(A)], [40, 80, 64000, 40000])
c1, c2 = ([550, 950, 1000], [.25, .25, .5]), ([600, 900, 1000], [.25, .25, .5]); v("ex 11", [m(c1), m(c2)], [875, 875]); v("ex 11 aires", [S(c1, [600, 900, 950, 1000]), S(c2, [600, 900, 950, 1000])], [[12.5, 87.5, 100, 125], [0, 75, 100, 125]])
v("ex 13", [S(([450], [1]), [450, 700]), S(A, [450, 700])], [[0, 250], [75, 200]]); v("ex 13 EC", [rac(A), inv(A)], [479, 420], .6)
v("ex 14", [m(A)-.0025*var(A), m(([300, 900], h))-.0025*var(([300, 900], h))], [400, 375])
v("ex 15", [(np.array(l[0])-500.)**3 @ np.array(l[1])/1e6 for l in (D, E)], [-12, 12]); v("ex 17", [np.var([100, 400, 400, 700]), np.var([200, 200, 600, 600])], [45000, 40000])
v("ex 20", ep(d[2], 1000, ([600, 1400], h)), 74.5, .1)
V1, V2, V3 = ([400, 600], h), ([200, 500, 800], q), ([300, 850], h); t = [200, 300, 400, 500, 600, 800, 850]
v("semences", [S(l, t) for l in (V1, V2, V3)], [[0, 0, 0, 50, 100, 300, 350], [0, 25, 50, 75, 150, 300, 350], [0, 0, 50, 100, 150, 250, 275]]); v("croisement 700", [S(V1, [700])[0], S(V3, [700])[0]], [200, 200])
v("semences EC", [ln(V1), ln(V3), inv(V1), inv(V3), ln(([350, 450, 625, 725], [.25]*4))], [490, 505, 480, 443, 517], .6); v("réserves", [ep(d[2], 500, V1), ep(d[2], 500, V2)], [9.8, 48.3], .1)
print(ok, "contrôles justes,", ko, "écart(s)")
