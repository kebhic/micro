# Contrôles numériques du chapitre 2 : python code/verif_ch02.py
import itertools
import numpy as np
from math import sqrt, log
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
K = lambda n, k, h=100: h/(n+1)+k*n
def res(F, k, haut=2000): return brentq(lambda x: quad(F, 0, x, limit=400, points=[25,40,60,75,100] if x > 100 else None)[0]-k, 0, haut)
U = lambda a, b: (lambda p: min(1, max(0, (p-a)/(b-a))))
# 1. recherche fixée
c("tableau", [K(n,2) for n in range(1,9)], [52,37.33,31,28,26.67,26.29,26.5,27.11]); c("six", 1+np.argmin([K(n,2) for n in range(1,30)]), 6)
c("gains", [100/n-100/(n+1) for n in (2,6,7)], [16.67,2.38,1.79])
# 2. réserve
for k, R in ((.5,10),(2,20),(8,40),(18,60),(4.5,30),(12.5,50),(5,31.62)): c("R", res(U(0,100),k), R)
def disc(P, k): # essaie tous les seuils
    P = np.array(P, float); b = 1e9
    for r in P: A = P <= r; b = min(b, P[A].mean()+k/A.mean())
    return b
c("trois prix", [disc([30,50,70],k) for k in (3,8,12)], [39,52,58]); c("G trois", [20/3, 60/3, (39-30)/3], [6.667,20,3])
c("dix", [24**2/200, .8**10], [2.88,.107])
# 3. coût, dispersion
c("voiture", [res(U(0,10000),2,20000), 10000/200], [200,50], .05); c("serres", [res(U(25,75),2), 50/(200**.5)], [39.14,3.536])
# 4. emploi, par itération de la valeur
def job(b, d, S=None):
    W = np.linspace(0,100,20001) if S is None else np.array(S,float); V = 0.
    for _ in range(3000): V = np.maximum(W/(1-d), b+d*V).mean()
    return (1-d)*(b+d*V)
for b, d, w, t in ((20,.9,67.5,3.08),(30,.9,70.1,3.35),(20,.95,75.8,4.13),(30,.95,77.6,4.47),(0,.9,62.7,2.68),(50,.9,76.0,4.16)): x = job(b,d); c("emploi", [x,100/(100-x)], [w,t], .06)
c("deux salaires", [job(20,.9,[50,80]), job(20,.5,[50,80])], [69.09,42.5], .02); c("salaire moyen", [(67.51+100)/2,(70.14+100)/2], [83.75,85.07]); c("six", [.675**6,.7014**6], [.0946,.119])
# 5. boîtes : essai de toutes les règles
def best(B):
    def V(m, r): return max([m]+[-B[i][2]+sum(q*V(max(m,y), tuple(j for j in r if j != i)) for y, q in zip(B[i][0],B[i][1])) for i in r])
    return V(0, tuple(range(len(B))))
g = (np.arange(1000)+.5)/10; u = np.full(1000,.001)
c("deux boites", best([((50,),(1,),1),((100,0),(.25,.75),5)]), 56.75); c("sure", -6+25+37.5, 56.5)
c("trois boites", best([((60,),(1,),2),(g,u,8),((100,0),(.1,.9),3)]), 59.94); c("projets", best([((40,),(1,),4),((200,0),(.1,.9),5),(g,u,2)]), 64.03)
c("indices", [100-sqrt(1600),100-30,100-sqrt(400),200-50], [60,70,80,150]); c("meme moyenne", best([((50,),(1,),5),((100,0),(.5,.5),5)]), 67.5); c("trop", best([((30,0),(.2,.8),8)]), 0)
# 7. dispersion
def bj(q):
    a = (1-q)/(2*q); lo = 100*(1-q)/(1+q); S = lambda p: a*(100-p)/p
    return lo, lo+quad(S,lo,100)[0], lo+quad(lambda p: S(p)**2,lo,100)[0]
m = lambda q: 100*(1-q)/(2*q)*log((1+q)/(1-q)); D = lambda q: (m(q)-100*(1-q))/q
for q in np.linspace(.05,.98,40): lo, a, b = bj(q); c("formules", [m(q), D(q)], [a, a-b], 1e-5); c("milieu", 1-(1-q)/(2*q)*(q)/(1-q), .5)
c("moitie", bj(.5), [33.33,54.93,45.07]); c("D", [D(q) for q in (.1,.2,.3,.5,.7,.9,.95,.25)], [3.0,5.5,7.4,9.9,10.2,7.1,4.9,6.5], .06)
r = minimize_scalar(lambda q: -D(q), bounds=(.1,.99), method="bounded"); q0 = r.x; c("max", [q0,-r.fun], [.635,10.387])
E = lambda k: [brentq(lambda q: D(q)-k, 1e-4, q0), brentq(lambda q: D(q)-k, q0, 1-1e-9)]
for k, z in ((2,[.064,.987]),(5,[.179,.948]),(8,[.337,.868])): c("eq", E(k), z, 6e-4)
c("prix", [m(q) for q in E(5)]+[100*(1-q) for q in E(5)], [83.0,9.9,82.1,5.2], .06)
Q = np.linspace(.001,.999,4000); d = np.array([D(q) for q in Q]); c("une bosse", (np.diff(np.sign(np.diff(d[100:]))) != 0).sum(), 1)
# exercices
c("e1", [K(n,8) for n in (1,2,3,4)], [58,49.33,49,52]); c("e2", [40+20/2**n+2*n for n in (1,2,3,4)]+[disc([40,60],2)], [52,49,48.5,49.25,44]); c("e3", [1+np.argmin([K(n,1) for n in range(1,40)]), sqrt(200)], [9,14.14])
c("e4", .7**3, .343); R = 60000**(1/3); c("e5", [R,1/(R/100)**2], [39.15,6.52])
c("e7", 2+2+quad(lambda x: (2+x-x*x/200)/100,20,100)[0], 37.07); c("e7b", 45**2/200, 10.125); c("e8", [100/11+10, 100/10+10], [19.09,20])
c("e9", [r/2+200/r for r in (10,15,20,30,40)], [25,20.83,20,21.67,25]); c("e10", [res(U(40,60),2), 400/40], [48.94,10]); c("e11", [sqrt(480),120/sqrt(480),sqrt(480)/20-1], [21.91,5.477,.0954])
c("e16", .36*36+(6400-1296)/200+16, 54.48); c("e21", [bj(.2)[0],bj(.2)[1],bj(.2)[2],D(.2)], [66.67,81.09,75.63,5.465]); c("e22", [m(.3)-m(.5), bj(.3)[2], bj(.3)[2]-bj(.5)[2]], [17.29,64.8,19.7], .06)
r = minimize_scalar(lambda q: -q*(D(q)-5), bounds=(.3,.94), method="bounded"); c("site", [r.x, D(r.x)-5, -r.fun, m(r.x), 10.387-D(r.x)], [.729,5.077,3.700,34.47,.31])
c("c2", [K(3,5),K(4,5)], [40,40]); c("c3", disc([10,20,30],1), 13); c("c5", 80-20, 60); c("c6", [bj(.6)[0],m(.6)], [25,46.2], .02); c("c8", [(100-10)/5,(100-10)/.5], [18,180])
print(ok, "contrôles bons,", ko, "écarts")
