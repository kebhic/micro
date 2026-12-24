# Contrôles numériques du chapitre 12 : python code/verif_ch12.py
import numpy as np
from scipy.optimize import minimize
ok = ko = 0
def v(nom, a, b, tol=1e-4):
    global ok, ko
    if np.allclose(a, b, atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
def contrat(ph, pb, e=2, U=10):   # utilité racine ; on choisit les utilités u_i
    ph, pb = np.array(ph, float), np.array(pb, float)
    r = minimize(lambda u: ph@u**2, np.full(len(ph), U+e*1.), constraints=[
        dict(type="ineq", fun=lambda u: ph@u-e-U), dict(type="ineq", fun=lambda u: (ph-pb)@u-e)],
        bounds=[(0, None)]*len(ph), options=dict(ftol=1e-13, maxiter=500))
    return r.fun, r.x
c, u = contrat([.8,.2], [.4,.6]); v("gérant", [c, *u**2], [148, 169, 64], 1e-2)
v("effort vu", [12**2, 10**2, 144-100, 148-100], [144, 100, 44, 48]); v("seuils", [44/.4, 48/.4], [110, 120])
v("formule", 144+.8*.2*(2/.4)**2, 148)
# un second signal, indépendant : rapport favorable 0,9 avec effort, 0,6 sans
P = lambda a, b: np.outer(a, b).ravel()
c, u = contrat(P([.8,.2],[.9,.1]), P([.4,.6],[.6,.4])); v("deux signaux", c, 144+4/3, 1e-2); print("paiements", (u**2).round(1))
c2, u2 = contrat(P([.8,.2],[.5,.5]), P([.4,.6],[.5,.5])); v("signal inutile", [c2, *u2**2], [148,169,169,64,64], 2e-2)
# le résultat moyen peut être mieux payé que le meilleur
c, u = contrat([.2,.3,.5], [.4,.1,.5]); print("trois résultats", c.round(2), (u**2).round(1)); v("trois", 144+4/(.2+.3*4/9+0), c, .01)
# contrat linéaire : x = 20 e + bruit, coût e²/2, r = 0,01, écart-type 100
S = lambda b: 20*20*b-(20*b)**2/2-.01*100**2*b**2/2
g = np.arange(0, 1.0001, .001); v("linéaire", [g[S(g).argmax()], S(.8), S(1), S(0), 200], [.8, 160, 150, 0, 200])
# responsabilité limitée : coût 20, probabilités 0,8 et 0,4
v("limitée", [20/.4, .8*50, .8*50-20], [50, 40, 20])
# équipe : production 20(e1+e2), coût e²/2 chacun
f = lambda e: 40*e-e**2; v("équipe", [f(10), f(20)], [300, 400])
# assurance : richesse 225, perte 125, accident 0,2 avec prudence, 0,5 sans, prudence coûte 1
d = 1/.3; m = np.sqrt(200-.16*d**2); u1, u2 = m+.2*d, m-.8*d
v("assurance", [.8*u1**2+.2*u2**2, u1**2, u2**2, m-1], [200, 217.44, 130.24, 13.079], .01)
v("comparaisons", [np.sqrt(162.5), .8*15+.2*10-1, np.sqrt(200)-1], [12.748, 13, 13.142], .001)
pr = 225-u1**2; ind = u2**2-100+pr; print("prime", pr, "indemnité", ind, "franchise", 125-ind)
# exemples et exercices
def deux(p, p0, e=2, U=10):
    g = e/(p-p0); a, b = (U+(1-p0)*g)**2, (U-p0*g)**2; return [a, b, p*a+(1-p)*b]
v("ex. brouillard", deux(.8,.6), [196,16,160]); v("e1", deux(.8,.4,2,12), [225,100,200]); v("e2", deux(.9,.5), [156.25,56.25,146.25])
v("e3", deux(.5,.25,1,6), [81,25,53]); v("c1", deux(.8,.4,2,8), [121,36,104]); v("c2", deux(.6,.2)[2]-144, 6)
we = 100/2**.5; v("e4", [we, 4*we, .25*we+3*we], [70.71, 282.84, 229.81], .01)
v("e5", [np.sqrt(150)-np.sqrt(140), .4*(np.sqrt(150)-np.sqrt(140)), .4*150+.6*140], [.415, .166, 144], .001)
def idx(p, q, e=2, U=10):
    p, q = np.array(p), np.array(q); l = 1-q/p; I = p@l**2; return I, (U+e+e/I*l)**2
I, w = idx([.1,.2,.3,.4],[.4,.3,.2,.1]); v("e8", [I,*w], [1.2083,49.5,124.8,157.5,175.3], .1)
c, u = contrat([.1,.2,.3,.4],[.4,.3,.2,.1]); v("e8 optim", u**2, w, .1)
I, w = idx([.45,.05,.35,.15],[.25,.25,.15,.35]); v("marché", [1+I,4/I,*w], [2.27,3.15,161.3,32.5,166.4,98], .05)
v("inspecteurs", [4/1-4/3, 4/3-4/7], [2.667,.762], .001); v("pris", .8*12+.2*2, 10)
v("location", [.8*300+.2*100-44, .4*300+.6*100, 260-144], [216,180,116])
T = lambda b, th, rk: b*th**2-b**2*th**2/2-rk*b**2/2
for th, rk, b0, t in ((10,100,.5,25),(20,400,.5,100),(20,50,.8889,177.78),(30,100,.9,405)): v("part", [g[T(g,th,rk).argmax()], T(b0,th,rk)], [b0,t], .01)
v("fixe", .8*320-128-32, 96); v("métayer", [T(.5,20,400),T(1,20,400),T(1,20,100),T(.5,20,100)], [100,0,150,137.5]); v("sigma", np.sqrt(50*8/.03), 115.5, .1)
v("équipes", [20*4*5-4*12.5, 400-3*(20/3)**2/2, 10*10-2*12.5], [350, 333.33, 75], .01)
d = .5/.3; m = np.sqrt(200-.16*d**2); a, b = (m+.2*d)**2, (m-.8*d)**2; v("e22", [a, b, 225-a, b-100+225-a, 125-(b-100+225-a)], [209.1,163.7,15.9,79.6,45.4], .06)
print(ok, "contrôles justes,", ko, "écart(s)")
