"""Contrôles du chapitre 10, « Effets externes et biens collectifs ». Lancer : python code/verif_ch10.py"""
import numpy as np
from scipy.optimize import brentq
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    bon = np.allclose(a, b, atol=tol); ok += bon; ko += not bon
    if not bon: print("ÉCART", nom, np.round(a, 4), b)
def dons(m, k=1, g0=0):                                         # logarithmes : ln x + (1/k) ln G ; x = kG
    m = np.array(m, float); return brentq(lambda G: g0+np.maximum(m-k*G, 0).sum()-G, 1e-9, m.sum()+g0+1)
V = lambda q, a: a*q-q*q/2
v("éclairage", [(100-30)/2, V(35, 60)+V(35, 40)-1050, V(30, 60)+V(30, 40)-900], [35, 1225, 1200]); v("chacun", [V(30, 60)-900, V(30, 40), V(35, 60)-25*35, V(35, 40)-5*35], [450, 750, 612.5, 612.5]); v("paie", [25*35, 5*35], [875, 175])
f = lambda x1: (200-2*x1)/1.5                                    # x1 + x2 + G = 200, G = x1 + x2/2
v("partage", [[f(x), x+f(x)/2] for x in (20, 80)], [[106.7, 73.3], [26.7, 93.3]], .05); v("parts égales", [200/3.5, 1.5*200/3.5], [57.1, 85.7], .05)
v("n identiques", [dons([100]*n) for n in (1, 2, 5, 10, 100)], [50, 66.7, 83.3, 90.9, 99.0], .05)
v("revenus", [dons(m) for m in ([100, 100], [120, 80], [150, 50], [180, 20], [200, 100, 50])], [66.667, 66.667, 75, 90, 100], .001); v("seuil", 2*200/3, 133.3, .05)
v("impôt donateurs", dons([85, 85], 1, 30), 66.667, .001); v("impôt non-donateur", dons([150, 30], 1, 20), 85)
v("Lindahl log", [100, 60/100, 40/100], [100, .6, .4])
def pertes(b, c, s2, e2=0): return ((s2+e2)/(2*(b+c)), (b*b*s2/c**2+e2)/(2*(b+c)))
v("Weitzman", [pertes(1, 3, 144), pertes(3, 1, 144)], [[18, 2], [18, 162]]); v("avantage", [144*2/18, 144*-2/2], [16, -144])
for b, c in ((1, 3), (3, 1)):                                    # calcul direct, avantage 100 - bq, coût 20 + cq + θ
    qs = 80/(b+c); p = 100-b*qs; o = lambda t: (80-t)/(b+c)
    v("direct", [np.mean([.5*(b+c)*(qs-o(t))**2 for t in (-12, 12)]), np.mean([.5*(b+c)*((p-20-t)/c-o(t))**2 for t in (-12, 12)])], pertes(b, c, 144))
def clarke(w):
    w = np.array(w, float); d = w.sum() >= 0; S = w.sum()-w; return int(d), np.maximum(S, 0)-S*d
def net(vrai, dit): d, t = clarke(dit); return np.array(vrai)*d-t
v("pont", [clarke([40, -10, -20])[0], *clarke([40, -10, -20])[1]], [1, 30, 0, 0]); v("mensonge", net([40, -10, -20], [40, -50, -20]), [0, -20, 0]); v("entente", net([-30, 5, 5], [-30, 50, 50]), [-30, 5, 5]); v("sans entente", [clarke([-30, 5, 5])[0], *clarke([-30, 5, 5])[1]], [0, 10, 0, 0])
v("éclairage Clarke", [(45-35)**2/2, (35-25)**2/2], [50, 50])
rng = np.random.default_rng(1); pire = 0
for _ in range(3000):
    w = rng.integers(-50, 51, 4); i = rng.integers(4); z = w.copy(); z[i] = rng.integers(-200, 201); pire = max(pire, net(w, z)[i]-net(w, w)[i])
v("aucun mensonge utile", pire, 0)
# exercices
v("ex1", [(80-24)/2, 50-28, 30-28], [28, 22, 2]); v("ex5", 200/4, 50); v("ex6", [12+8+3-15, 16-15], [8, 1]); v("ex8", dons([100]*3), 75)
v("ex9", [dons(m) for m in ([240, 60], [220, 80], [200, 100], [180, 120])], [120, 110, 100, 100]); v("ex10", [dons([100, 100], 2), 200/3], [40, 66.667], .001); v("ex11", 85-66.667, 18.33, .005)
h = brentq(lambda g: 1/(85-g)-1/(2*g+30)-.5/g, 1, 84); v("ex12", [1/50-1/100-.5/50, h, 2*h+30], [0, 39.35, 108.70], .005)
v("ex15", pertes(2, 2, 100), [12.5, 12.5]); v("ex16", pertes(0, 2, 100), [25, 0]); v("ex17", pertes(1, 3, 144, 64), [26, 10]); v("ex18", [4*.9/2, 4*-4/2], [1.8, -8])
v("ex19", [clarke([25, -10, -20])[0], *clarke([25, -10, -20])[1]], [0, 0, 5, 15]); v("ex20", net([25, -10, -20], [100, -10, -20])[0], -5); v("ex23", clarke([40, -19.9, -20])[1]/3, [13.3, 0, 0], .001)
w = np.array([90, 60, 30, 20]); v("ex24", [w.sum(), *(160*w/200), *(w-160*w/200)], [200, 72, 48, 24, 16, 18, 12, 6, 4]); v("ex24 Clarke", [clarke(w-40)[0], *clarke(w-40)[1], *net(w-40, w-40)], [1, 10, 0, 0, 0, 40, 20, -10, -20]); v("ex24 bases", clarke(w-np.array([80, 50, 20, 10]))[1], 0)
v("c", [dons([100]*4), dons([160, 40]), *pertes(2, 4, 36)], [80, 80, 3, .75]); v("c7", clarke([12, -5, -4])[1], [9, 0, 0])
print(ok, "contrôles justes,", ko, "écart(s)")
