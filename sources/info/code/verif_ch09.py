# Contrôles numériques du chapitre 9 : python code/verif_ch09.py
import numpy as np
from math import comb, ceil
from scipy.optimize import brentq
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
p1, p2, X1, X2 = .9, .5, 130., 150.
def B(R, X=(130,150), p=(.9,.5), s=(.8,.2)):
    X, p, s = map(np.array, (X,p,s)); k = X >= R; return R*(p*s)[k].sum()/s[k].sum()
Rh = lambda p1=.9, X1=130, p2=.5, X2=150: (p1*X1-p2*X2)/(p1-p2)
c("deux", [.9*10,.9*120,.5*30,.5*120], [9,108,15,60]); c("etaler", [.5*50,.5*(50+100)], [25,75]); c("courbe", [B(130),B(131),B(150)], [106.6,65.5,75])
T = dict(X=(120,150,240), p=(1,.8,.5), s=(1,1,1)); c("moyenne", [B(120,**T),B(150,**T),B(240,**T),B(120.001,**T),B(121,**T),92/.65], [92,97.5,120,78,78.65,141.54])
g = np.random.default_rng(2)
for _ in range(400):                         # theoreme d'Arnold et Riley ; dents de scie
    n = g.integers(2,7); m = g.uniform(100,150); p = np.sort(g.uniform(.1,1,n)); X = m/p; s = g.dirichlet(np.ones(n)); R = g.uniform(m*.5, X.max(), 50)
    assert max(B(r,X,p,s) for r in R) < m+1e-9 and abs(B(X.max(),X,p,s)-m) < 1e-9
    for x in np.sort(X)[:-1]: assert B(x+1e-7,X,p,s) < B(x,X,p,s)
c("conduite", [Rh(), .9*105, .5*150, .9*(130-105)], [105,94.5,75,22.5]); ap = lambda r: 100-94.5/(1+r); c("apport", [ap(0),ap(.05),ap(.1)], [5.5,10,14.09]); c("soeurs", [90/.9,.9*30], [100,27]); c("file", [94.5/.9,.9*25,10.5,.5*106], [105,22.5,10.5,53])
gain = lambda p, X, R, C=0: p*(X-R)-(1-p)*C
c("gage", [.9*110.5+.1*5.5, gain(.9,130,110.5,5.5), gain(.5,150,110.5,5.5)], [100,17,17]); 
def bes(K): C = (p1*X2-K)/(p1*(1-p2)/p2-(1-p1)); return C, X2-(1-p2)/p2*C
for K, r in ((100,(43.75,106.25,17)),(105,(37.5,112.5,12))): C, R = bes(K); c("tri", [C,R,gain(.9,130,R,C)], r); c("tri2", [gain(.5,150,R,C), .9*R+.1*C], [0,K])
R = 98/.9; c("vente", [R, gain(.9,130,R,43.75), 17-gain(.9,130,R,43.75)], [108.89,14.625,2.375]); assert gain(.5,150,R,43.75) < 0
def gr(i, j, R, k, P=(.9,.5), X=(130,150)): return P[i]*(X[i]-R)-P[i]*(1-P[j])*k
for _ in range(2000):                        # proposition du groupe
    P = sorted(g.uniform(.05,.99,2))[::-1]; a, b = P; x1 = g.uniform(110,200); x2 = x1*g.uniform(1.01,1.9); h = Rh(a,x1,b,x2); k = g.uniform(0,40)
    for d in (-.01,.01):
        R = h+(a+b-1)*k+d; X = (x1,x2); f = lambda i, j: gr(i,j,R,k,P,X)+gr(j,i,R,k,P,X); assert (f(0,0) >= max(f(0,1),f(1,1))) == (d < 0)
        R = h-(1-a)*k+d; assert (gr(0,0,R,k,P,X) >= gr(1,0,R,k,P,X)) == (d < 0)
    R = h+(a+b-1)*k; assert abs(a*R+a*(1-a)*k-(a*h+a*b*k)) < 1e-9
k = 25/1.4; c("groupe", [k,105+.4*k,94.5+.45*k,105+1.4*k], [17.857,112.14,102.54,130]); c("paires", [.9*.4*20,.5*.4*20], [7.2,4])
q = lambda R, X=150, z=15, lo=.4: max(lo, z/(X-R)); f = lambda R: (1+q(R))/2*R-100; R = brentq(f,100,134); c("trop", [R,q(R),(1-q(R))/.6,115/150,(1-115/150)/.6,.6*150], [125,.6,.667,.7667,.389,90])
D = 100; x = np.linspace(0,200,2000001); c("dette", [np.minimum(x,D).mean(), D/200, .75*100, np.minimum(x,80).mean()], [75,.5,75,64]); c("banque", [.1*5*2,.1*2], [1,.2])
F = lambda n: sum(comb(n,i)*.9**i*.1**(n-i) for i in range(ceil(100*n/115))); c("defaut", [F(1),F(2),F(10),F(100)], [.1,.19,.2639,.1239], 1e-3); assert F(1000) < .0011; print("   1000 prets :", F(1000))
c("ex1", [.9*20,.9*110,.5*40,.5*110], [18,99,20,55]); c("ex2", [.5*80,80], [40,(60+100)/2]); c("ex4", 105/.9, 116.67); c("ex5", [B(130,s=(.5,.5)), (100/130-.5)/.4], [91,.673]); c("ex6", .5*220, 110); c("ex8", [B(120),B(125),.9*5], [98.4,102.5,4.5]); c("ex9", [100/.91,.09*100/.91,.9*(130-100/.91)], [109.89,9.89,18.1])
c("ex10", [Rh(X2=140), .9*Rh(X2=140)], [117.5,105.75]); c("ex12", [84/.9,.9*(130-84/.9),21], [93.33,33,21]); c("ex13", .9*115.5+.1*10.5, 105); c("ex15", 100/.9-105, 6.11)
k = 5.5/.45; c("ex16", [k,105+.4*k,105+1.4*k,gr(0,0,105+.4*k,k)], [12.22,109.89,122.11,17]); c("ex17", [105-.1*k,.9*(105-.1*k)+.09*k], [103.78,94.5]); c("ex18", [Rh(.6,200,.3,300),.6*98+.24*20,60+.18*20], [100,63.6,63.6])
R = 150-15/(115/150); c("ex19", [R,(1+115/150)/2*R-100], [130.43,15.22]); c("ex20", [12/(160-400/3),.75*400/3,112/160], [.45,100,.7]); c("ex22", [75-5,65,.95*190-190**2/400], [70,65,90.25])
h = Rh(.8,150,.4,200); k = 50/1.2; c("ex24", [h,.8*h,.8*120+.2*20,k,80+.32*k,Rh(.9,150,.4,200),.9*110], [100,80,100,41.67,93.33,110,99])
c("compl", [B(130,s=(.9,.1)),.9*5,.9*125,Rh(X2=160),100-.9*92.5,105+4,40-8], [111.8,4.5,112.5,92.5,16.75,109,32])
print(ok, "bons,", ko, "écarts")
