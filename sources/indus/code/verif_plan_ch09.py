# Nombres du plan du chapitre 9, recalcules sans les formules du texte
import numpy as np
from scipy.optimize import brentq
ok=ko=0
def c(n,v,a,t=.004):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(x-y)<=t*max(1,abs(y)): ok+=1
        else: ko+=1; print('ECART',n,x,y)
# prix : n vendeurs identiques, seuil de patience pour garder tout le profit
seuil=lambda n:brentq(lambda d:(1/n)/(1-d)-1,.01,.999)
c('nombre',[seuil(n) for n in(2,3,4,10)],[.5,.6667,.75,.9])
# bonnes annees : demande 1 ou 2, une annee sur deux, deux vendeurs, profit par unite de demande <= 1
def tenir(d):                                    # plus grand profit tenable, (bas, haut), par iteration
    b,h=1.,2.
    for _ in range(5000): V=d/(1-d)*(b+h)/4; b,h=min(1,2*V),min(2,2*V)
    return b,h
c('seuil cycle',[brentq(lambda d:tenir(d)[1]-1.999999,.5001,.6)],[.571],.002)
for d in(.52,.55,.6): print('patience',d,tenir(d),'prix relatif haut',tenir(d)[1]/2)
for d in(.52,.55): c('bonne annee',[tenir(d)[1]],[(d/(1-d))/(2-d/(1-d))])
# marche qui grandit ou decline de g par an, deux vendeurs : somme des profits a venir
c('declin',[brentq(lambda d:.5*sum((d*g)**k for k in range(4000))-1,.05,.95/g if g>1 else .98) for g in(.9,1.,1.1)],[.5556,.5,.4545])
# deux marches : A vu au bout d'un an, B au bout de deux ; toutes les tricheries possibles, punition dans les deux
def ecart(d,lie):
    if not lie: return max(1*(1-d)-.5, (1+d)*(1-d)-.5)
    best=0
    for a in(0,1,2):                             # annee de la tricherie en A (0 jamais)
        for b in(0,1,2):
            if a==b==0: continue
            fin=min([x for x in(a and a+1,b and b+2) if x]); v=0
            for t in range(1,fin): v+=d**(t-1)*((1. if a==t else .5)+(1. if b and b<=t else .5))
            best=max(best,v)
    return best*(1-d)-1
c('seuils',[brentq(lambda d:ecart(d,False),.3,.95),brentq(lambda d:ecart(d,True),.3,.95)],[.7071,.6404])
# prix caches (Green et Porter, version simple) : demande nulle avec probabilite a, guerre de T ans si l'on ne vend rien
def V(d,a,T): return (1-a)*.5/(1-(1-a)*d-a*d**(T+1))
tient=lambda d,a,T:V(d,a,T)>=(1-a)+d**(T+1)*V(d,a,T)-1e-12
def mini(d,a): return next((t for t in range(1,300) if tient(d,a,t)),None)
print([(d,a,mini(d,a)) for d,a in((.8,.1),(.8,.2),(.6,.2),(.9,.3))]); c('guerre',[mini(.8,.1),V(.8,.1,2)*.2/.5,mini(.8,.2),V(.8,.2,3)*.2/.5],[2,.787,3,.575])
for d,a in((.6,.15),(.6,.17),(.7,.28),(.7,.29)): c('existe',[mini(d,a) is not None],[d*(1-a)>=.5])
# clemence : chacun gagne 50 par an, tricher rapporte 100 puis plus rien ; enquete avec chance a ; sans aveu, preuve avec chance q
# condamnee, l'entente finit ; amende A ; le premier qui avoue paie r*A ; deux aveux : une chance sur deux d'etre le premier
def silence(a,q,A,d=.8):
    v=0
    for _ in range(3000): v=50+(1-a)*d*v+a*(q*(-A)+(1-q)*d*v)
    return v
def aveux(a,A,r,d=.8):
    v=0
    for _ in range(3000): v=50+(1-a)*d*v+a*(-(r*A+A)/2)
    return v
def se_taire(a,q,A,r,d=.8): return -q*A+(1-q)*d*silence(a,q,A,d) >= -r*A    # se taire reste-t-il un equilibre ?
c('150',[silence(.3,.3,150),se_taire(.3,.3,150,0)],[134.19,1])
c('240',[silence(.3,.3,240),se_taire(.3,.3,240,0),se_taire(.3,.3,240,.5),aveux(.3,240,0)],[104.41,0,1,31.82])
c('bande',[brentq(lambda A:-.3*A+.56*silence(.3,.3,A),50,400),brentq(lambda A:silence(.3,.3,A)-100,50,400)],[212.1,253.3])
c('pervers',[silence(.05,.9,800),aveux(.05,800,0)],[59.32,125.])
print(ok,'bons,',ko,'ecarts')
