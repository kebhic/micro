# Contrôles numériques du chapitre 10 : python code/verif_ch10.py
import numpy as np
from math import sqrt, exp
from scipy.optimize import brentq, minimize_scalar
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
A = dict(b=40., e=10., d=.5, s=.05, rho=.05)
def ws(u, **k): q = {**A, **k}; return q['b']+q['e']+q['e']/q['d']*(q['rho']+q['s']/u)
def cho(y=60, **k): return brentq(lambda u: ws(u,**k)-y, 1e-5, 1)
def val(w, a, **k):              # resolution directe des trois equations de valeur
    q = {**A, **k}; r, s, d = q['rho'], q['s'], q['d']
    M = np.array([[r+s,0,-s],[0,r+s+d,-(s+d)],[-a,0,r+a]]); return np.linalg.solve(M, [w-q['e'], w, q['b']])   # VE, VS, VU
g = np.random.default_rng(3)
for _ in range(3000):            # rente >= e/d <=> travailler ; formule du salaire ; employeur seul
    k = dict(b=g.uniform(0,50), e=g.uniform(1,20), d=g.uniform(.05,2), s=g.uniform(.01,.5), rho=g.uniform(.01,.2)); a = g.uniform(.05,3); w = g.uniform(20,150)
    E, S, U = val(w,a,**k); assert (E-U >= k['e']/k['d']) == (E >= S)
    u = k['s']/(k['s']+a); E, S, U = val(ws(u,**k),a,**k); assert abs(E-S) < 1e-6 and abs(k['rho']*U+k['e']+(k['rho']+k['s'])*k['e']/k['d']-ws(u,**k)) < 1e-6
c("sixmois", [10/2.1, 10/.5], [4.762,20]); c("table", [ws(x) for x in (.05,.1,.2,.5,1)]+[1/(.05/x-.05) for x in (.05,.1,.2,.5)], [71,61,56,53,52,1.053,2.222,5,20]); c("plein", ws(.001), 1051)
u = cho(); E, S, U = val(60,.4); c("equilibre", [u, .05/u-.05, E, S, U], [1/9,.4,980,980,960]); c("59", [(49+48)/.1, (59+.55*960)/.6], [970,978.33])
c("allocation", [cho(b=30), .05*19-.05, 1/.9, 30+.9*20, val(60,.9,b=30)[2]], [1/19,.9,1.111,48,960]); c("stable", [cho(s=.025), .025*18-.025, 1/.425], [1/18,.425,2.353])
f = lambda F, **k: brentq(lambda L: F(L)-ws(1-L,**k), .3, .995); Lm, Lo = f(lambda L: 100-40*L), f(lambda L: 100-20*L); G = lambda L: 50*L-20*L*L
c("trop", [Lm, Lo, ws(1-Lm), ws(1-Lo), G(Lo)/G(Lm), 100*Lm-20*Lm**2-ws(1-Lm)*Lm], [.918,.966,63.26,80.67,1.020,16.87])
dk = lambda k: sqrt(.1*10/k); c("cameras", [dk(4), 58+1/dk(4), dk(1), 58+1/dk(1), dk(9), 58+1/dk(9), dk(.25), dk(12), 5/dk(12), 58+1/dk(12)], [.5,60,1,59,1/3,61,2,.2887,17.32,61.46]); c("metiers", [58+.5, 58+10, 68/58.5], [58.5,68,1.162])
c("pension", [60-20/4, 4*55+20, 10/12, 20*.5/12, 60-20/10, 60-20/5, 45+180+20-5], [55,240,.833,.833,58,56,240]); c("carriere", [45+55+65+75, 75-25, 60-25], [240,50,35])
h = lambda w, r0=30, k=250: sqrt(k*(w-r0))/2; c("talent", [h(45),h(60),h(69),1.4*h(45)-45,1.4*h(60)-60,1.4*h(69)-69,45/h(45),60/h(60),69/h(69),2*h(60),2*h(45)], [30.62,43.30,49.37,-2.13,.62,.12,1.470,1.3856,1.3976,86.6,61.24])
m = lambda r0, k: minimize_scalar(lambda w: w/h(w,r0,k), bounds=(r0+.1,200), method='bounded').x; c("solow", [m(30,250), m(20,200), h(40,20,200), m(10,100)], [60,40,31.62,20], .02)
j = lambda w, J, k: (w+k)/min(w/J,1); c("juste", [j(50,55,11), j(55,55,11), j(60,55,11), j(50,52,8), j(52,52,8)], [67.1,66,71,60.32,60])
c("e1", 14/.6, 23.33); c("e2", [ws(.1,d=1), cho(d=1)], [55.5,.0526]); c("e3", ws(.1,s=.5), 151); c("e6", cho(66), 1/15); c("e7", [cho(s=.1), 1/(.45-.1)], [.2222,2.857]); c("e8", [cho(55), .75/(8/9)], [.25,.844]); c("e10", [1/13, 1/17.8], [.0769,.0562])
L = f(lambda L: 100-40*L, b=30); c("e11", [L, 100-40*L, 100-40*L-12, ws(1-Lm)-12], [.9522,61.91,49.91,51.26]); c("e12", [ws(.05), 71-62, 9*.95, 95-20*.9025-62*.95, 18.05-8.55], [71,9,8.55,18.05,9.5]); c("e13", [40/(.05+1.95), .05/2], [20,.025]); c("e18", [exp(-.2), 20*(1-exp(-.2))], [.8187,3.625])
Z = dict(b=30., e=12., d=.4, s=.06, rho=.04); u = cho(54,**Z); c("e24", [u, .06/u-.06, val(54,.3,**Z)[2]*.04, cho(54,**{**Z,'d':.8}), cho(54,**{**Z,'b':26.}), 54-30/20, 54-12-.1*15, 40.5+.04*15, 39+.04*30], [.1667,.3,39,.0789,.1216,52.5,40.5,41.1,40.2])
c("compl", [8/.4, ws(.04), cho(61), 1/.45], [20,76,.1,2.222]); c("cadeau", 51.7/40.7, 1.27, .03)
print(ok, "bons,", ko, "écarts")
