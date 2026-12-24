"""Contrôles du chapitre 4, « L'utilité espérée ». Lancer : python code/verif_ch04.py"""
import numpy as np
from math import log, exp, sqrt, log10
from scipy.optimize import linprog
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    bon = np.allclose(a, b, atol=tol); ok += bon; ko += not bon
    if not bon: print("ÉCART", nom, a, b)
N = np.array; g = N([0, 400, 1000]); u = N([0, .6, 1])
s = .4*N([.6, .4, 0]) + .6*N([.1, .5, .4])
v("saison", s, [.30, .46, .24]); v("moyenne", s@g, 424); v("U saison", s@u, .516)
M = lambda f: sum(2.**-k*f(2.**(k-1)) for k in range(1, 900))
for n, r in ((10, 6), (20, 11), (24, 13), (40, 21)): v("banque", M(lambda x: min(x, 2.**n)), r)
ce = lambda w: exp(M(lambda x: log(w+x)))-w
v("log", [ce(0), ce(10), ce(100), ce(1000)], [2, 3.04, 4.39, 5.97], .006)
v("billet", [sqrt(1000*21000)-1000, sqrt(91000*111000)], [3583, 100504], 1)
V = lambda q, x=1000: q*x - x*sqrt(q*(1-q))
v("écart type", [V(.82), V(.5, 400), V(.41)], [436, 0, -82], .5)
v("comparer", [N([.2, .5, .3])@u, N([.1, .75, .15])@u, N([.2, .5, .3])@g, N([.1, .75, .15])@g], [.6, .6, 500, 450])
v("degrés", -5+10*u, [-5, 1, 5]); v("600 en moyenne", .6*1000, 600)
v("interroger", np.interp(400, [0, 60, 250, 550, 1000], [0, .25, .5, .75, 1]), .625)
for p0, p1, U in ((.75, 0, .15), (.85, .15, .15), (.5, 0, .3), (.7, .3, .3), (0, 0, .6), (.4, .6, .6), (0, .5, .8), (.2, .8, .8), (.2, .3, .6), (.1, .15, .6)): v("droites", .6-.6*p0+.4*p1, U)
A, B, C, D = N([0, 1, 0]), N([.01, .89, .10]), N([.89, .11, 0]), N([.90, 0, .10])
v("Allais", (A-B)+(D-C), [0, 0, 0]); v("Allais lots", [B.sum(), D.sum()], [1, 1])
c, d, e = N([-.3, .8, -.5]), N([.4, -.9, .5]), N([-1, 0, 1]); v("poids", 9*c+8*d+.5*e, [0, 0, 0])
a, b = N([-.5, 1, -.5]), N([.2, -1, .8]); w = N([0, .7, 1]); v("v = 0,7", all(w@x > 0 for x in (a, b, c, e)) and w@d < 0, True)
v("c et d", [.5/.8, .5/.9], [.625, .556], 1e-3)
v("Menger", [exp(2)-1, exp(4)-1, (exp(8)-1)/1e3, (exp(16)-1)/1e6, exp(32)/1e13], [6.4, 53.6, 2.98, 8.9, 7.9], .05)
v("ex 1", .5*N([.5, .5, 0])+.5*N([0, .2, .8]), [.25, .35, .4]); v("ex 1 moyenne", [N([.25, .35, .4])@g, N([.5, .5, 0])@g, N([0, .2, .8])@g], [540, 200, 880])
v("ex 4", sum((1/3)**(k-1)*2/3*2**(k-1) for k in range(1, 200)), 2); v("ex 5", [M(sqrt), M(sqrt)**2], [1.707, 2.914], 1e-3)
v("ex 6", .6*N([.49, 0, .51])+.4*N([1, 0, 0]), [.694, 0, .306]); v("ex 12", 100+500*u, [100, 400, 600])
v("ex 15", [(sqrt(x)-10)/20 for x in (100, 225, 400, 900)], [0, .25, .5, 1]); v("ex 16", (log10(2000)-2)/2, .651, 1e-3)
v("ex 20", N([-.4, 1, -.6])+2*N([.2, -.5, .3]), [0, 0, 0]); v("ex 20 loteries", N([.6, 0, .4])-N([.4, .5, .1]), [.2, -.5, .3])
h = M(lambda x: x/(1+x)); v("ex 23", [h, h/(1-h)], [.632, 1.72], 1e-3)
T = N([[0, .8, .2, 0], [.25, 0, .75, 0], [.45, 0, 0, .55]]); v("cultures", T@N([0, .5, .8, 1]), [.56, .6, .55]); v("moyennes", T@N([100, 300, 600, 1000]), [360, 475, 595])
print(ok, "contrôles justes,", ko, "écart(s)")
