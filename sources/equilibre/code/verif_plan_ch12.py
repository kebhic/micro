"""Contrôles du plan du chapitre 12 « Des générations »."""
import numpy as np
from fractions import Fraction as F
from scipy.optimize import minimize_scalar
ok=0
def v(nom,a,b,t=1e-9):
    global ok; assert abs(a-b)<=t,(nom,a,b); ok+=1
rng=np.random.default_rng(0)
# 1. utilité ln c1 + ln c2, jeune 3, vieux 1
v("r",1/3-1,-2/3); v("gain",2/np.sqrt(3),1.1547,1e-4)
# 2. transfert minimal : (y-e)(o'+e') = y o'  ;  z=1/(p e) baisse exactement de 1/(o' p')
for _ in range(500):
    y,o,e,p=rng.uniform(.5,5),rng.uniform(.5,5),0,rng.uniform(.1,9); e=rng.uniform(0,.9)*y
    e2=o*e/(y-e); p2=p*y/o; v("linéaire",1/(p2*e2),1/(p*e)-1/(o*p2),1e-9*(1+1/(p*e)+1/(p2*e2)))
# 3. le critère : dons possibles pour toujours si et seulement si somme 1/(o p) finie
def survie(ys,os,e0,T):
    e=e0
    for t in range(T):
        if e>=ys[t]: return t
        e=os[t+1]*e/(ys[t]-e)
    return T
T=4000
for nom,ratio in (("t",lambda t:(t+2)/(t+1)),("t2",lambda t:((t+2)/(t+1))**2),("3",lambda t:3.),("1",lambda t:1.),("1/3",lambda t:1/3)):
    # vieux 1, jeune y_t = p_{t+1}/p_t
    ys=[ratio(t) for t in range(T+1)]; os=[1.]*(T+2); p=np.cumprod([1.]+ys)[:T]; S=(1/p[1:]).sum() if ratio(1)>=1 else np.inf
    print(nom,"somme",round(float(S),3),[ (e,survie(ys,os,e,T)) for e in (.01,.1,.5,1.5)])
v("don max",1/sum(F(1,3**t) for t in range(1,60)),2,1e-9)
# 4. monnaie : 1/m' = 3/m - 2
m=F(9,10); L=[]
for t in range(7): L.append(float(m)); m=m/(3-2*m)
print("papier",[round(x,3) for x in L])
for t in range(7): v("formule",1/L[t],1+3**t/9,1e-9)
for m0 in rng.uniform(0,1,50):
    m,m2=m0,m0/(3-2*m0); R=m2/m   # le jeune choisit bien d'épargner m
    s=minimize_scalar(lambda s:-(np.log(3-s)+np.log(1+R*s)),bounds=(-.9,2.9),method="bounded",options=dict(xatol=1e-12)).x; v("épargne",s,m,1e-6)
# au-dessus de 1, le papier explose en temps fini
m=1.1;n=0
while 0<m<1.5: m=m/(3-2*m);n+=1
print("1,1 tient",n,"dates")
# 5. verger : fruits d par date, jeune 3-d ... prix q : 2q=y-(o)*q/(q'+d) stationnaire
for d in (.5,.1,.01):
    # stationnaire : R=(q+d)/q, épargne q=(y-o/R)/2, y=3,o=1 (+ les fruits d)
    f=lambda q:q-(3-q/(q+d))/2
    from scipy.optimize import brentq
    q=brentq(f,.5,1.5); print("verger",d,"prix",round(q,4),"taux",round(d/q,4)); assert d/q>0; ok+=1
# 6. retraites : pension = cotisants par retraité x taux x salaire
for n in (5,2.2): print(n,"taux pour une pension de 60 % :",round(60/n,1))
# population : 1+n ; r<n ou r>n
for n in (0,.5,-.2):
    y,o=2,1; R=o/y; V0=np.log(y)+np.log(o); t=1e-4; dV=np.log(y-t)+np.log(o+(1+n)*t)-V0; assert (dV>0)==(R<1+n); ok+=1
# le critère, exactement : z_T = 1/e0 - somme ; on compare la formule et la simulation, récoltes au hasard
for _ in range(300):
    T_=60; ys=rng.uniform(.5,3,T_+1); os=rng.uniform(.5,3,T_+2); p=np.cumprod(np.r_[1,ys/os[1:]])[:T_+1]
    S=np.cumsum(1/(os[1:T_+1]*p[1:T_+1])); e0=rng.uniform(.01,1.5); z=1/e0-S; bad=np.argmax(z<=0) if (z<=0).any() else T_
    r=survie(ys,os,e0,T_); assert r==bad or abs(z).min()<1e-9,(r,bad); ok+=1
print("2,2 cotisants x 18,25 % =",2.2*18.25,"; 5 x 18,25 =",5*18.25,"; pour 80 % :",80/18.25)
print(ok,"bons")
