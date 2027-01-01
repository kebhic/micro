# Chapitre 6 : les nombres du texte, recalcules.
import numpy as np
from math import ceil
from scipy.optimize import linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
rng=np.random.default_rng(6)
def paie(h,e,M=None):
    V=np.array([e,1-e,0,0]); r=linprog(V,A_ub=[np.array([e,0,1-e,0])-V,np.array([0,1-e,0,e])-V],b_ub=[-h,-h],bounds=(0,M)); return r.fun if r.status==0 else None
v('deux fois la peine, 200 tirages',all(pr(paie(h,e),2*h,1e-5) for h,e in zip(rng.uniform(1,9,200),rng.uniform(.02,.98,200))))
v('plafond, 200 tirages',all((paie(h,e,M) is not None)==(h/M<=e<=1-h/M) for h,e,M in zip(rng.uniform(1,9,200),rng.uniform(.02,.98,200),rng.uniform(5,60,200))))
v('primes',pr([4/.1,4/.9,4/.2,4/.8,3/.05,3/.95,5/.25,5/.75,5/12,7/12],[40,4.44,20,5,60,3.158,20,6.667,.4167,.5833])); v('defauts',pr([8+.08*30,8+.08*5],[10.4,8.4])); v('amendes',.5*(4+4)==4 and pr(.1*(4+36),4))
# la fenetre : definition contre formule, billet le plus favorable au macon, grille fine
def sur(c,p,k,f):
    S=np.linspace(0,c/p*3,601)[None]; r=np.linspace(0,c/p*3*k,601)[:,None]; perte=np.where(r<k*S-1e-9,r/k,S); return bool(((p*perte>=c-1e-9)&(np.maximum(r,k*S)<=f+1e-9)).any())
bon=True; n=0
for _ in range(400):
    c,p,k,f=rng.uniform(1,15),rng.uniform(.1,1),rng.uniform(.1,1),rng.uniform(0,20)
    if abs(k*c/p-f)<.1: continue
    n+=1; bon&=sur(c,p,k,f)==(k*c/p<=f)
v('fenetre, %d tirages'%n,bon); w=lambda c,p,k:k*c/p
v('fenetre, nombres',pr([w(10,.5,.6),w(10,.75,.6),10/.75,10/(6/9),w(6,.3,.5),w(10,.8,.6),w(10,.5,.4),w(8,.4,.5),15/.6,.6*60],[12,8,13.33,15,10,7.5,8,10,25,36]))
v('billets',pr([.5*20,10/.5,6/.6,.5*10,.7*40],[10,20,10,5,28])); v('erreur',pr([10/.4,.6*25,.1*15,.1*25],[25,15,1.5,2.5]))
# secret : tous les contrats, par grille
best=max(8-(wp-2)-r if r>=.6*(10-wp)-1e-9 else 0 for wp in np.linspace(2,10,81) for r in np.linspace(0,8,161)); v('secret',pr([best*.25,2*.4,4.8*.25],[.8,.8,1.2]))
v('secret, exercices',pr([.5*.8*.4*8,1/1.6,.25*(10-8),.25*(8-2.4),.4*.5*.5*10],[1.28,.625,.5,1.4,1]))
v('place',pr([12/.3,12/.1,12/.5,(12-6)/.3,15/.25],[40,120,24,20,60])); v('nombre',ceil(12/5)==3 and pr([12/2,12/3],[6,4]))
def etages(S,k,q,d):
    j,x=1,k*S
    while x>=d: x*=k/q; j+=1
    return j
v('chaine',pr([20*.75**i for i in range(5)],[20,15,11.25,8.44,6.33]) and pr([12*.75**i for i in range(5)],[12,9,6.75,5.06,3.80]) and etages(20,.6,.8,5)==5 and etages(20,.6,.8,2)==8 and pr([20/.25,16/.375,10/.5],[80,42.67,20]))
v('chaine qui grossit',pr([20*1.2**i for i in (1,2,3)],[24,28.8,34.56])); v('chaine, exercice',pr([16*.625**i for i in range(4)],[16,10,6.25,3.91]))
v('marche',pr([12/.6,.5*20,12/.5,.3*20,10/2,w(12,.4,.5),15+10],[20,10,24,6,5,15,25])); v('donnees',pr(171712/1773842*100,9.68) and 29-23==6)
print(ok,'bons',ko,'ecarts')
