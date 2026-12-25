# Contrôles numériques du chapitre 3 : python code/verif_ch03.py
import numpy as np
from math import sqrt
from scipy.optimize import linprog
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
fa = lambda p, r: p*(1-r)/((1-p)*r)
def fil(u, p, pts):                    # recouvrante par programme linéaire
    x = np.unique(np.r_[pts, np.linspace(0, 1, 201), p]); v = np.array([u(t) for t in x], float)
    r = linprog(-v, A_eq=[np.ones(len(x)), x], b_eq=[1, p], bounds=(0, 1)); return -r.fun
esc = lambda S, G: (lambda q: max([0]+[g for s, g in zip(S, G) if q >= s-1e-12]))
# 1. laboratoire
for p, r, a in ((.3,.5,.6),(.1,.5,.2),(.1,.8,.125),(.2,.25,.8),(.3,2/3,.45),(.3,.75,.4),(.25,.5,.5),(.1,.2,.5)):
    c("accord", [fil(esc([r],[1]), p, [r]), p+(1-p)*fa(p,r)], [a, a])
c("fausses", [fa(.3,.5), fa(.2,.25), fa(.1,.2)], [.4286,.75,.444])
# 2. partages
def source(p, m, q): return [mk*qk/p for mk, qk in zip(m, q)], [mk*(1-qk)/(1-p) for mk, qk in zip(m, q)]
b, f = source(.3, [1/6,5/6], [.8,.2]); c("fabriquer", [b[0], f[0], sum(b), sum(f)], [.444,.0476,1,1]); c("trois avis", [3/8*.4+7/16*.8, 5/8*.8, 3/4*.4+.2], [.5,.5,.5])
b, f = source(.3, [.25,.75], [.9,.1]); c("e2", [b[0], f[0]], [.75,.0357]); c("e3", .1+.15+.18, .43); b, f = source(.5, [.5,.5], [.75,.25]); c("c3", [b[0], f[0]], [.75,.25])
# 3. paliers
A, B = esc([.4,.8],[1,3]), esc([.4,.8],[1.5,2]); c("paliers", [fil(A,.5,[.4,.8]), fil(B,.5,[.4,.8]), fil(B,.3,[.4,.8])], [1.875,1.625,1.125])
c("poids", [3/8*0+5/8*3, 3/4*1.5+2/4, 3/4*1.5], [1.875,1.625,1.125]); c("controles", [.3/.5, .2/.4], [.6,.5])
c("e5", [fil(lambda q:q*q,.3,[]), fil(sqrt,.3,[])], [.3,.5477]); D = esc([.25,.75],[1,3]); c("e6", fil(D,.5,[.25,.75]), 2)
S = lambda q: float(.4-1e-9 <= q <= .6+1e-9); c("e7", [fil(S,p,[.4,.6]) for p in (.3,.5,.8)], [.75,1,.5]); c("c4", fil(esc([.5,.9],[1,2]),.7,[.5,.9]), 14/9)
# 4. receveur
g = lambda r, p=.3: p*(2*r-1)/r
for r, a, z in ((.5,.6,0),(.6,.5,.1),(.8,.375,.225),(1,.3,.3),(.75,.4,.2),(.9,.333,.267)): c("exigence", [.3/r, .3-.7*fa(.3,r), g(r)], [a,z,z])
c("mauvais", [.7*fa(.3,r) for r in (.5,.6,.8,1)], [.3,.2,.075,0]); c("e9", .3-2*.15, 0)
V = lambda q: 1. if q >= .8-1e-12 else (q if q >= .2 else 0.); c("e11", [fil(V,.3,[.2,.8]), .375*.6, .3-.2], [.375,.225,.1])
c("e4", [.24+.14, .24/.38, .2*7/3, .8+.2*(3/7-.2)/.8], [.38,.63,.467,.857])
# 5. conseils
def LP(p, d, w=None):
    p, d = np.array(p, float), np.array(d, float); w = np.ones(len(p)) if w is None else np.array(w, float)
    r = linprog(-p*w, A_ub=[-p*d], b_ub=[0], bounds=(0, 1)); return list(r.x)+[r.x @ p, -r.fun, -r.ineqlin.marginals[0]]
P, d = [.2,.3,.5], [30,-10,-20]
c("ecole", LP(P,d), [1,1,.3,.65,.65,.05]); c("sans", np.dot(P,d), -7); c("prix", LP(P,[32,-10,-20])[3], .67)
c("e13", LP([.1,.3,.6],d)[:4], [1,1,0,.4]); c("e14", LP([.2,.2,.3,.3],[50,-5,-20,-100])[:5], [1,1,1,.1,.73]); c("e14l", LP([.2,.2,.3,.3],[50,-5,-20,-100])[-1], .01, 1e-4)
c("e15", LP(P,d,[1,1,3])[:5], [1,0,.6,.5,1.1]); c("e15b", .2+.3+.45, .95); c("e16", np.dot([.4,.3,.3],d), 3); c("c6", LP(P,[30,-15,-20])[3], .575)
# 6-7
c("e17", [.6*.5, .3*.6], [.3,.18])
z = lambda q, n, b=1: (1-(1-b)**n, 1-(1-q)**n); av = lambda b, f, p=.3: p*b/(p*b+(1-p)*f)
c("registre", [z(.2,n)[1] for n in (1,2,3,5)]+[av(*z(.2,n)) for n in (1,2,3,5)]+[.3+.7*z(.2,n)[1] for n in (1,2)], [.2,.36,.488,.672,.68,.54,.47,.39,.44,.552])
c("imparfait", [4/7, .3+.7*3/7, av(1,.5)], [.571,.6,.4615]); c("e20", [av(*z(.1,5)) >= .5, av(*z(.1,6)) >= .5, .3+.7*z(.1,5)[1], .9**5, .9**6], [1,0,.587,.5905,.5314])
c("e21", [1-p/(1-p) for p in (.4,.3,.1)], [.333,.571,.889]); c("e22", [av(*z(.2,n,.9)) for n in (1,2,3)]+[.27+.14,.297+.252], [.66,.54,.47,.41,.549]); c("c7", [av(*z(.3,n)) for n in (1,2)], [.588,.457])
c("e24", LP([.3,.3,.4],[20,-5,-25])[:4], [1,1,.45,.78]); c("e24a", np.dot([.3,.3,.4],[20,-5,-25]), -5.5)
c("Turner", [37+11+3, 22+1, 48/51, 38/74, 38+36], [51,23,.94,.51,74])
print(ok, "contrôles bons,", ko, "écarts")
