# Contrôles numériques du chapitre 8 : python code/verif_ch08.py
import numpy as np
from math import sqrt, exp
from scipy.optimize import brentq, minimize_scalar
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
V = lambda r, a, b: (1-r)*sqrt(a)+r*sqrt(b)
def S(e, p=.25, q=.5, W=100., D=72.):
    g = e/(q-p); M = sqrt(W-p*D-p*(1-p)*g*g); return (M+p*g)**2, (M-(1-p)*g)**2, M-e
def force(e, p=.25, q=.5, W=100., D=72.):   # meilleur contrat avec soin, par recherche directe
    b = np.linspace(W-D, W-p*D, 400001); a = (W-p*D-p*b)/(1-p); k = np.sqrt(a)-np.sqrt(b) >= e/(q-p)-1e-9
    u = np.where(k, (1-p)*np.sqrt(a)+p*np.sqrt(b)-e, -9); i = u.argmax(); return a[i], b[i], u[i]
def soigne(a, b, e=.5, p=.25, q=.5): return sqrt(a)-sqrt(b) >= e/(q-p)-1e-9
c("complet", [V(.25,100,28)-.5, V(.5,100,28), sqrt(82), sqrt(82)-.5, 36-18], [8.32,7.65,9.055,8.555,18]); c("petite", [sqrt(86)-sqrt(76), soigne(86,76)], [.556,0])
a, b, U = S(.5); c("franchise", [a,b,a-b,100-a,72-a+b,U,.75*a+.25*b,sqrt(a)-sqrt(b)], [90.51,56.46,34.06,9.486,37.94,8.514,82,2])
for e in (.25,.5,.75,1): c("force", force(e), S(e), 2e-3)
c("quatre", [64, (V(.25,100,28)-.5)**2, U*U, (sqrt(82)-.5)**2], [64,69.27,72.49,73.19])
es = sqrt(34)/2-2; c("seuil", [es, S(es)[2], *S(es)[:2], S(es)[0]-S(es)[1], 4*es*es+16*es-18, V(.5,*S(es)[:2])], [.9155,8,96.65,38.06,58.59,0,8]); c("e1", [*S(1), S(1)[0]-S(1)[1]], [97.78,34.67,7.888,63.1]); c("verrou", sqrt(82-9-.75)-.5, 8); c("e1sup", (sqrt(100)-sqrt(28))/4, 1.177)
F = a-b; z = a-.51*F; c("rachat", [z, sqrt(z), .01*F, .25*(72-F), .5*(72-F), .51*F], [73.15,8.553,.34,9.486,18.97,17.37])
g = np.random.default_rng(1)                # theoreme 2 : le rachat au prix q plait toujours
n = 0
for _ in range(3000):
    p = g.uniform(.02,.6); q = g.uniform(p+.02,.95); D = g.uniform(10,95); e = g.uniform(.001,2)
    ga = e/(q-p); d = 100-p*D-p*(1-p)*ga*ga
    if d <= 0 or sqrt(d) < (1-p)*ga: continue
    A, B, u = S(e,p,q,100,D)
    if u > sqrt(100-q*D): n += 1; assert sqrt((1-q)*A+q*B) > u and A-B < D
c("rachats essayes", n > 500, 1)
def att(pi, p=.25): r = p*(1-pi)/((1-p)*pi); I = min(max((100*r*r-28)/((1-pi)+r*r*pi),0),72); return I, V(p,100-pi*I,28+(1-pi)*I)
c("dinar", [*att(.35), att(.35)[1]-.5, sqrt(74.8), brentq(lambda x: .25*(1-x)/(.75*x)-sqrt(.28),.3,.5), (100-(V(.25,100,28)-.5)**2)/72], [13.16,8.837,8.337,8.649,.3865,.4268])
for pi in np.linspace(.2501,.9,400):        # le marche se vide
    s = att(pi)[1]-.5; I = np.linspace(0,72,1441); v = (.5*np.sqrt(100-pi*I)+.5*np.sqrt(28+(1-pi)*I)); j = v.argmax()
    if v[j] > s: assert I[j] > 71.9 and pi < .427
    else: assert att(pi)[0] == 0
f = lambda x: att(x)[1]-.05-sqrt(100-72*x); pi = brentq(f,.251,.45); I = att(pi)[0]; g1, g2 = (pi-.25)*I, (.5-pi)*72
c("melange", [pi, I, sqrt(100-72*pi), g1, g2, g2/(g1+g2), S(.05)[2], S(.05)[0]-S(.05)[1], 100-pi*I, 28+(1-pi)*I], [.2987,37.6,8.860,1.83,14.5,.888,9.005,3.6,88.77,54.37], .015)
c("clause", [b-.51*F, V(.5,z,b-.51*F), V(.25,z,b-.51*F)-.5, 72-F-F], [39.09,7.40,7.48,3.889])
def med(x, A=120, B=30): m=(A-x)/B; s=150-.5*(30-x)*m; t=s-A*A/2/B+A*m-B*m*m/2-x*m; return [m, .5*(30-x)*m, s, t, ((sqrt(s)+sqrt(t))/2)**2]
c("soins0", med(0), [4,60,90,90,90]); c("soins15", med(15), [3.5,26.25,123.75,67.5,93.5], .02); c("soins30", med(30), [3,0,150,45,89.83]); c("soins20", med(20), [3.333,16.67,133.33,60,93.05])
for (A,B),x,m0,v in (((120,30),14.6,4,93.51),((90,20),16.2,4.5,88.25),((60,10),16.9,6,71.58)): r = minimize_scalar(lambda t: -med(t,A,B)[4], bounds=(0,30), method='bounded'); c("sensible", [round(r.x,1), A/B, -r.fun], [x,m0,v])
x = 14.570273; m, _, s, t, _ = med(x); ub = (1/sqrt(s)+1/sqrt(t))/4; c("condition", (30-x)/30/m, (.5/sqrt(t)-ub)/ub, 1e-3)
c("controle", [.3*100, 10+.1*100], [30,20]); u = lambda A, R, P: sum(p*sqrt(A-r) for p, r in zip(P,R)); P = (.5,.25,.25)
c("formes", [u(88,(0,20,40),P), u(88,(0,12,48),P), u(88,(0,0,60),P), 8.4840**2, 8.4510**2, 8.3585**2], [8.484,8.451,8.3585,71.98,71.42,69.86])
for _ in range(300):                        # theoreme d'Arrow, pertes et contrats au hasard
    k = 5; L = np.sort(g.uniform(0,90,k)); w = g.dirichlet(np.ones(k)); R = L*g.uniform(0,1,k); F1 = brentq(lambda y: w@np.minimum(L,y)-w@R, 0, 90); assert w@np.sqrt(100-np.minimum(L,F1)) >= w@np.sqrt(100-R)-1e-12
c("tirage", [.8*.25+.2*.5, .9*.25+.1*.5], [.3,.275])
c("ex1", [V(.25,100,28)-1, 10-sqrt(28)], [7.82,4.71]); c("ex2", sqrt(95.6)-sqrt(75.6), 1.08); T = S(.4,.1,.3,100,64); c("ex3", [*T, T[0]-T[1], sqrt(80.8)], [97.14,61.72,9.256,35.42,8.989]); c("ex4", [*S(.25), S(.25)[0]-S(.25)[1]], [86.40,68.81,8.795,17.59]); c("ex5", 9.4861/37.9439, .25)
k = exp(.4); y = 82/(.75*k+.25); c("ex6", [k*y, y, (k-1)*y], [89.37,59.90,29.46]); c("ex7", brentq(lambda e: S(e,.1,.3,100,64)[2]-sqrt(80.8),.1,1), .638); c("ex10", [sqrt(77), 82-U*U], [8.775,9.51]); c("ex11", (a-U*U)/F, .529); A, B, w = S(.25); c("ex12", [(A+B)/2, sqrt((A+B)/2), 72-A+B, .25*(72-A+B)], [77.60,8.809,54.41,13.60])
c("ex13", [att(.3)[0], att(.3)[1]-.5, sqrt(78.4), .2*72], [36.86,8.407,8.854,14.4]); d = z-(72-F); c("ex14", [d, sqrt(d), (sqrt(z)-sqrt(d))/2, (sqrt(z)-U)/((sqrt(z)-sqrt(d))/2)], [35.2,5.933,1.31,.0295]); c("ex16", [.5*1.5*30, .5*1*20], [22.5,10]); c("ex18", ((sqrt(110)+sqrt(70))/2)**2, 88.87); c("ex20", 72-att(.3)[0], 35.14)
c("ex21", [u(94,(0,10,10),(.7,.2,.1)), u(94,(0,3.75,22.5),(.7,.2,.1))], [9.536,9.532], 5e-4); T = S(.6,.2,.5,100,64); c("ex24", [*T, T[0]-T[1], (T[0]+T[1])/2, sqrt((T[0]+T[1])/2), .3*(64-T[0]+T[1]), .8*10+.2*6-.6, sqrt(68), sqrt(87.2)-.6, .7*sqrt(87.2)+.3*sqrt(23.2)], [94.16,59.35,8.704,34.82,76.76,8.761,8.755,8.6,8.246,8.738,7.982])
c("c4", a-.55*F, 71.8, .03); c("rand", [2170-648, 2170-845, .931-.079, .931-.17], [1522,1325,.852,.761])
print(ok, "bons,", ko, "écarts")
