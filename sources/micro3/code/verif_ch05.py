"""Contrôles du chapitre 5, « L'aversion au risque ». Lancer : python code/verif_ch05.py"""
import numpy as np
from math import exp, log, sqrt, comb
from scipy.optimize import minimize_scalar, brentq
ok = ko = 0
def v(nom, a, b, tol=.05):
    global ok, ko
    bon = np.allclose(a, b, atol=tol); ok += bon; ko += not bon
    if not bon: print("ÉCART", nom, a, b)
def c(r, x, p=(.5, .5)):
    x, p = np.array(x, float), np.array(p, float)
    return exp(p @ np.log(x)) if r == 1 else float((p @ x**(1-r))**(1/(1-r)))
def cara(a, x, p=(.5, .5)): return -log(np.array(p) @ np.exp(-a*np.array(x, float)))/a
def opt(f, lo, hi): return minimize_scalar(lambda z: -f(z), bounds=(lo, hi), method="bounded", options=dict(xatol=1e-9)).x
R = [100, 900]
v("récolte", [c(.5, R), c(1, R), c(2, R)], [400, 300, 180]); v("joueur", c(-1, R), 640.3)
def A(u, x, h=1e-2): return -((u(x+h)-2*u(x)+u(x-h))/h**2)/((u(x+h)-u(x-h))/(2*h))
v("A", [A(np.sqrt, 100.)*100, A(np.log, 100.)*100, A(lambda x: -1/x, 100.)*100, A(lambda x: -exp(-.02*x), 100.)*100], [.5, 1, 2, 2], 1e-3)
v("petit", [1000-c(1, [900, 1100]), 1000-c(1, [500, 1500])], [5.01, 133.97], .01); v("7 %", 125/133.97, .93, .01)
v("incomparables", [200-c(1, [150, 250]), 2000-c(1, [1950, 2050]), 200-cara(.002, [150, 250]), 2000-cara(.002, [1950, 2050])], [6.35, .63, 2.5, 2.5], .01)
v("fortune", [w-c(1, [w-400, w+400]) for w in (500, 1000, 5000)], [200, 83.5, 16]); v("cara 400", 1000-cara(.002, [600, 1400]), 145.4)
v("crra", [c(1, [.5, 1.5]), c(2, [.5, 1.5])], [.866, .75], .001)
v("sans contrat", c(1, [100, 900], [.25, .75]), 519.6)
def couv(u, w, q=.3, p=.25, L=800): return opt(lambda z: p*u(w-L+(1-q)*z)+(1-p)*u(w-q*z), 0, L)
e2 = lambda x: -exp(-.002*x)
v("couverture", [couv(log, 900), couv(log, 1900), couv(e2, 900), couv(e2, 5000)], [642.9, 404.8, 674.3, 674.3]); v("fortunes", [100+.7*642.857, 900-.3*642.857], [550, 707.1])
v("nul à 3600", couv(log, 3600), 0, .01); v("trop cher", [couv(log, 900, .75), couv(log, 900, .74) > .5], [0, True], .01)
v("juste", couv(log, 900, .25), 800, .01)
def plac(u, w, up=.5, dn=.3): return opt(lambda a: (u(w+up*a)+u(w-dn*a))/2, 0, w)
v("placement", [plac(log, 1000), plac(log, 2000), plac(e2, 1000), plac(sqrt, 1000)], [666.7, 1333.3, 319.3, 1000]); v("ex 18", plac(log, 1000, 1, .5), 500)
def parc(n, r): return c(r, [100+800*k/n for k in range(n+1)], [comb(n, k)/2**n for k in range(n+1)])
v("parcelles racine", [parc(n, .5) for n in (2, 3, 4, 5, 8, 10)], [448.6, 467.3, 476.5, 481.8, 489.2, 491.5]); v("parcelles log", [parc(n, 1) for n in (2, 3, 4, 5, 8, 10)], [387.3, 428, 449.1, 461.1, 477.6, 482.5])
v("Samuelson", cara(.005, [-100, 200]), -1.65, .01); v("ex 23", (exp(.05)+exp(-.1))/2, .978, .001)
v("Rabin", [210*11, 2100*(1.1**8-1), 2100*(1.1**7-1) < 2310], [2310, 2401.5, True]); v("Rabin log", 1210*1000, 1100**2, 1)
v("ex 1", [c(.5, [400, 1600]), c(1, [400, 1600])], [900, 800]); v("ex 2", c(.5, [1000, 100], [.9, .1]), 867.9)
b = (1000-sqrt(1e6-320000))/2; v("ex 5", [c(1, [100, 900])-100, b, (100-b)*(900-b)], [200, 87.7, 10000])
v("ex 8", 1000-c(2, [900, 1100]), 10); v("ex 16", log(9/7)/.002, 125.7)
v("ex 17", [950*550, 900*600], [522500, 540000])
f = lambda s: c(1, [600+800*s, 600-400*s]); s = opt(f, 0, 1); z = opt(lambda z: c(1, [1400-.6*z, 200+.4*z]), 0, 1200)
v("ex 24", [s*1000, f(s), f(0), f(1), z, 1400-.6*z, 200+.4*z, c(1, [1400-.6*z, 200+.4*z])], [375, 636.4, 600, 529.2, 916.7, 850, 566.7, 694.0], .1)
g = max((c(1, [600+800*s-.6*z, 600-400*s+.4*z]), s) for s in np.linspace(0, 1, 21) for z in np.linspace(0, 950, 191)); v("ex 24, tout en tomates", g, [694, 1], .1)
v("ex 24, riche", opt(lambda s: c(1, [1600+800*s, 1600-400*s]), 0, 1), 1, .001); v("c1", c(.5, [1600, 0], [.25, .75]), 100)
v("r pour 350", brentq(lambda r: c(r, R)-350, .1, .99), .741, .001)
print(ok, "contrôles justes,", ko, "écart(s)")
