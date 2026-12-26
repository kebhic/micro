# Contrôles numériques du chapitre 6 : python code/verif_ch06.py
import numpy as np
from math import sqrt
from scipy.optimize import brentq, minimize_scalar
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
W, D, p, q = 100., 72., .25, .5
V = lambda r, a, b: (1-r)*sqrt(a)+r*sqrt(b); m = lambda r, L=D: W-r*L; gain = lambda r, a, b, L=D: m(r, L)-(1-r)*a-r*b
def tri(p, q, L=D, cible=None):
    s = sqrt(m(q, L)) if cible is None else cible
    b = lambda a: (m(p, L)-(1-p)*a)/p
    a = brentq(lambda a: V(q, a, b(a))-s, m(p, L), W); return a, b(a)
def commun(h, p=p, q=q, L=D):
    r = h*q+(1-h)*p; M = m(r, L); f = lambda a: -V(p, a, (M-(1-r)*a)/r)
    s = minimize_scalar(f, bounds=(M, W), method='bounded', options={'xatol':1e-10}); return -s.fun, s.x, (M-(1-r)*s.x)/r
def paire(h, L=D):   # balayage direct, sans formule : p=1/4, q=1/2
    k = h/(1-h); mq, mp = m(q, L), m(p, L); best = None
    for v in np.linspace(mq, mp-1e-6, 8001):
        M = mp-k*(v-mq); x = sqrt(v); d = x*x-4*(x*x-M)
        if d < 0: continue
        t = (-x+sqrt(d))/2; z = (x+t/2, v, (x+t)**2, (x-t)**2)
        if best is None or z[0] > best[0]: best = z
    return best
c("point", [100-10, 100-10-72+50, V(p,90,68), V(q,90,68), V(p,100,28), V(q,100,28)], [90,68,9.177,8.867,8.823,7.646]); c("point gain", [gain(p,90,68), gain(q,90,68)], [-2.5,-15])
c("visibles", [m(p), m(q), sqrt(82)], [82,64,9.055]); c("perte82", gain(q,82,82), -18)
c("crois", [V(p,90,50), V(p,78,78), V(q,90,50), V(q,78,78)], [8.883,8.832,8.279,8.832]); c("craintif", [V(q,90,60), sqrt(74)], [8.616,8.602])
c("commun5", [W-.375*D, sqrt(73), V(q,93,46), V(p,93,46), gain(p,93,46), gain(q,93,46), gain(q,73,73), .5*.75-.5*5.5], [73,8.544,8.213,8.928,.75,-5.5,-9,-2.375])
a, b = tri(p, q); T = V(p, a, b); c("tri", [a, b, sqrt(a), sqrt(b), T, T*T], [96.65,38.06,9.831,6.169,8.9155,79.486]); c("racine34", [(4+sqrt(34))**2, T], [a, 3.5*0+ (3*(4+sqrt(34))+(12-sqrt(34)))/4])
c("lecture", [W-a, D-(a-b), (D-a+b)/D, a-b, 82-T*T, (D-a+b)*p], [3.35,13.41,.186,58.59,2.51,3.35])
c("dix", [100-72*.275, sqrt(80.2), commun(.1)[0]], [80.2,8.955,8.9695]); c("cinquante", commun(.5), [8.824,98.5,30.4], .06)
hs = brentq(lambda h: commun(h)[0]-T, .01, .9); c("h*", hs, .1841, 5e-5)
F = lambda r: (100-72*r)*(9/(16*(1-r))+1/(16*r)); c("formule B2", [F(.25+.25*h) for h in (.1,.1841,.3)], [commun(h)[0]**2 for h in (.1,.1841,.3)], 1e-4)
def exact(h):
    k = h/(1-h); x2 = (82+64*k)/(1+5*k/3+4*k*k/9); x = sqrt(x2); t = 2*k*x/3; return x+t/2, x2, (x+t)**2, (x-t)**2
for h in (.05,.1,.15,.2,.25): c("paire", paire(h), exact(h), .02)
c("paire20", exact(.2), [8.923,67.85,92.35,47.12]); c("paire10", exact(.1)[:2], [8.9715,74.84]); c("paire5", exact(.05)[:2],[9.0094,78.39])
k = 3*(sqrt(34)-4)/16; c("h**", [k, k/(1+k)], [.3433,.2556], 5e-5); c("au-dela", paire(.3)[:2], [T,64], .01); c("subv", [3.846*.25, 82-.75*92.35-.25*47.12], [.96,.96], .01)
c("env", [V(q,*exact(.2)[2:]), sqrt(67.85)], [8.237,8.237])
# trois risques
a3 = tri(.5,.75); s3 = V(.5,*a3); a1 = tri(.25,.5,cible=s3); c("trois", [m(.75), *a3, *a1], [46,94.28,33.72,99.01,30.99], .02); c("trois couv", [(D-a3[0]+a3[1])/D, (D-a1[0]+a1[1])/D], [.159,.055]); c("trois eq", [s3**2, V(.25,*a1)**2], [60.19,78.40], .06)
# villes
c("villes", [W-D*(.25+.25*h) for h in (.1,.3,.5)], [80.2,76.6,73])
# exercices
c("e1", [100-12, 100-12-72+40, gain(p,88,56), gain(q,88,56)], [88,56,2,-8]); c("e2", [V(p,88,56), V(q,88,56), V(p,100,28), V(q,100,28)], [8.906,8.432,8.823,7.646])
c("e3", [sqrt(82)-8.823, W-8.823**2, 82-8.823**2, 64-7.646**2], [.232,22.16,4.16,5.54], .01)
c("e4", [V(p,95,45), sqrt(80), V(q,95,45)], [8.987,8.944,8.227])
c("e5", [V(p,88,60), V(q,88,60), sqrt(80.2), gain(p,88,60), V(p,92,52), V(q,92,52), gain(p,92,52)], [8.972,8.563,8.955,1,8.997,8.401,0])
z = tri(p,q,64.); c("taxis", [m(q,64), m(p,64), *z, (64-z[0]+z[1])/64, V(p,*z)**2, 100-64/3, sqrt(100-64/3), V(p,95,50), V(q,95,50), gain(p,95,50,64), 3*1.6214/(2*sqrt(68))], [68,84,97.37,43.89,.164,82.03,78.67,8.870,9.078,8.409,.25,.2949])
z = tri(p,q,96.); c("e8", [m(q,96), m(p,96), *z, (96-z[0]+z[1])/96], [52,76,93.86,22.41,.256], .01)
for pp, w in ((.4,[90.71,41.94,.323,2.23,.36]), (.1,[99.05,36.58,.132,1.37,.0695])):
    z = tri(pp,q); c("e9", [*z, (D-z[0]+z[1])/D, m(pp)-V(pp,*z)**2, brentq(lambda h: commun(h,pp,q)[0]-V(pp,*z),1e-3,.99)], w)
c("partiel", [sqrt(79.3), V(p,88,57.5), V(q,88,57.5), .7125*88+.2875*57.5, commun(.15)[0], commun(.2)[0]], [8.905,8.931,8.482,79.23,8.936,8.907]); c("complet", [(82-T*T)/18, .75/6.25], [.1397,.12], 5e-4)
c("genereux", [V(q,96.25,39.25), gain(q,96.25,39.25)], [8.038,-3.75]); c("rival10", [V(p,91.5,51.5), V(q,91.5,51.5), gain(p,91.5,51.5)], [8.968,8.371,.5])
c("double", V(q,93.3,48.12), 8.298); c("envie3", V(.75,*a1), 6.663); c("soulage", [(D-86.3+64.2)/D, 10.84/9, exact(.2)[0]**2, 600*(82-T*T)/1000], [.693,1.204,79.63,1.508], .01)
print(ok, "bons,", ko, "écarts")
