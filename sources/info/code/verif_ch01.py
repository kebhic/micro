# Contrôles numériques du chapitre 1 : python code/verif_ch01.py
import numpy as np
from math import sqrt, comb
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
J = lambda q: np.array([[q, 1-q], [1-q, q]])
S = np.array([[100, 0], [40, 40]], float)                 # agriculteur
MA = np.array([[-60, 90], [0, 0]], float)                 # maçon
def W(g, p, s): p = np.array([p, 1-p]); return (g @ (p[:, None]*np.array(s, float))).max(0).sum() - (g @ p).max()
def av(p, a, b): return p*a/(p*a+(1-p)*b)
O, T, I = J(.8), [[.6, .4], [0, 1]], [[1, 0], [.4, .6]]
# sections 2 et 3
c("revise", [av(.5,.8,.2), av(.5,.2,.8), av(.2,.8,.2), av(.2,.2,.8)], [.8,.2,.5,4/68]); c("moyenne", .32*.5+.68*4/68, .2)
c("rare", av(.001,1,.05), .0196, 1e-4); c("huit", [W(S,.5,O), W(S,.5,J(1))], [10, 20])
c("cent semaines", 40*40-10*60, 1000); c("decide", [W(S,.9,O), av(.9,.2,.8)], [0, .69]); c("bornes", [av(8/11,.2,.8), av(1/7,.8,.2)], [.4,.4])
c("sommet", [W(S,.4,O), W(S,.4,J(1))], [14.4, 24]); c("borne .9", W(S,.9,J(1)), 4)
for p in np.linspace(0, 1, 41):
    f = 56*p-8 if p <= .4 else 32-44*p; c("bosse", W(S,p,O), max(0, f))
    c("parfait", W(S,p,J(1)), 60*p if p <= .4 else 40*(1-p))
# section 4
for q in np.linspace(.5, 1, 26): c("bulletin", W(S,.5,J(q)), max(0, 50*q-30))
rng = np.random.default_rng(0)
for _ in range(200):
    G = rng.uniform(1, 100); b = rng.uniform(0, G/2); q = rng.uniform(.5, 1); c("formule", W(np.array([[G, 0], [b, b]]), .5, J(q)), .5*max(0, b-(1-q)*G))
bin_ = lambda n, q: np.array([[comb(n,k)*q**k*(1-q)**(n-k) for k in range(n+1)], [comb(n,k)*(1-q)**k*q**(n-k) for k in range(n+1)]])
c("deux", [W(S,.5,bin_(2,.6)), .08/.26, .26*(40-100*.08/.26)], [2.4, .3077, 2.4]); c("tout", [20-15, 10-9, 20-25], [5, 1, -5])
# section 5
c("trois", [W(S,.5,x) for x in (O,T,I)], [10,8,12]); c("retour", [W(S[:, ::-1],.5,x) for x in (O,T,I)], [10,12,8])
c("messager", O @ J(.75), J(.65)); c("val messager", W(S,.5,J(.65)), 2.5)
def courbe(s, f):
    s = np.array(s, float).T; s = s[np.argsort([-a/b if b else -1e9 for a, b in s])]; P = np.vstack([[0, 0], np.cumsum(s, 0)])
    return np.interp(f, P[:,1]+1e-12*np.arange(len(P)), P[:,0])
g = np.linspace(.001, .999, 200); d = lambda a, b: courbe(a, g)-courbe(b, g)
c("croisements", [(d(a,b).max() > .01) and (d(a,b).min() < -.01) for a, b in ((O,T),(O,I),(T,I))], [1,1,1]); c("sous O", d(O, J(.65)).min() >= -1e-9, 1)
V = [[.6,.3,.1],[.1,.3,.6]]; P = [(0,0),(.1,.6),(.4,.9),(1,1)]
for r, z in ((.01,[1,.598,.892,1.98]),(.05,[5,2.19,1.26,1.9])): c("banque", [100*r*(1-h)+2*(1-r)*f for f, h in P], z)
# section 6
c("annonce", [.5*sqrt(400), sqrt(200)], [10, 14.142]); c("course", [100-30, 50-30], [70, 20])
# exercices
c("e2", 1/(1+999*.0025), .286); c("e3", .4*.9+.6*.3, .54); c("e5", .06/.46, .1304); c("e6", [W(S,.3,O), W(S,.3,J(1))], [8.8, 18])
S3 = np.vstack([S, [20, 60]]); c("e8", [W(S3,.5,O), W(S3,.5,J(1)), (S3 @ [3/7, 4/7]).max()], [16, 30, 42.857])
Fo = np.array([[70, -30], [0, 0]]); c("e9", [W(Fo,.2,[[.9,.1],[.1,.9]]), W(Fo,.2,J(1))], [10.2, 14])
c("e11", [W(np.array([[100,0],[b,b]]),.5,O) for b in (20,40,50,60,80)], [0,10,15,10,0]); c("e12", [W(S,.8,J(1)), W(S,.2,J(1))], [8, 12])
c("e13", av(.7, 2/9, 7/9), .4); c("e14", W(S,.5,bin_(3,.6)), 2.4)
for C, q, r in ((100,.75,1.25),(150,2/3,-.833),(125,.7,0)):
    z = np.linspace(.6,1,40001); y = 50*z-30-C*(z-.5)**2; c("e15", [z[y.argmax()], y.max()], [q, r])
c("e16", W(S,.5,O @ J(2/3)), 0); R = [[.5,.3,.2],[.2,.3,.5]]; c("e18", [W(S,.5,R), W(S,.5,[[.5,.5],[.2,.8]]), W(S,.5,[[.8,.2],[.5,.5]])], [4,1,4])
c("e19", [courbe(O,.5), courbe(R,.5), d(O,R).min() >= -1e-9], [.875,.8,1]); c("e20", [W(MA,.5,x) for x in (O,T,I)], [15,18,12])
D = bin_(2,.6); c("e21", [courbe(J(.7),.16), courbe(J(.7),.64), courbe(D,.16), courbe(D,.64), d(J(.7),D).min() >= -1e-9], [.3733,.8457,.36,.84,1]); c("e23", sqrt(100), 10)
c("e24", [W(S,.5,J(q)) for q in (.6,.8,.95)], [0,10,17.5]); c("e24b", [50*17.5-400, 400/13.5], [475, 29.63]); c("e24d", [av(.2,.6,.4), av(.8,.4,.6)], [.2727,.7273]); c("e24f", [W(S,.9,J(.95)), av(.9,.05,.95), W(S,.9,O)], [1.1,.3214,0])
c("c", [W(S,.5,J(.9)), W(S,.5,J(.68)), W(S,.5,bin_(2,.8)), W(MA,.5,J(1)), av(.01,1,.05), .8-.6/6], [15,4,11.6,30,.168,.7])
print(ok, "contrôles bons,", ko, "écarts")
