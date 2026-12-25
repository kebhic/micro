# Nombres du plan du chapitre 3
import numpy as np
from scipy.optimize import linprog
# 1. laboratoire : p=0,3 ; seuil 0,5
def pers(p,s): f=p*(1-s)/((1-p)*s); return min(1,p/s), min(1,f)
for p,s in ((.3,.5),(.3,.6),(.1,.5),(.3,.4),(.3,.8)): print('p',p,'seuil',s,'accord',pers(p,s)[0],'fausse alerte',pers(p,s)[1])
# receveur : +1 si accord a raison, -1 a tort, 0 refus (seuil 1/2)
print('receveur parfait',.3,'choisi',.3-.3)
# 2. programme lineaire : recommandations obeies, etats qualite, gains du receveur
def prog(p,r,v=None):
    n=len(p); v=np.ones(n) if v is None else np.array(v,float)
    R=linprog(-np.array(p)*v,A_ub=[-np.array(p)*np.array(r)],b_ub=[0],bounds=[(0,1)]*n); return R.x,-R.fun,R.ineqlin.marginals
print('3 etats', prog([.3,.3,.4],[40,-10,-60]))
print('ecole', prog([.2,.3,.5],[30,-10,-20]))
# 3. valeur en trois paliers : rien 0 ; petite commande 1 si avis>=.4 ; grande 3 si avis>=.8
g=np.linspace(0,1,1001); v=np.where(g>=.8-1e-12,3,np.where(g>=.4-1e-12,1,0)).astype(float)
def env(p):
    R=linprog(-v,A_eq=[np.ones_like(g),g],b_eq=[1,p],bounds=(0,1)); return -R.fun,[(float(round(g[i],3)),float(round(x,3))) for i,x in enumerate(R.x) if x>1e-6]
for p in (.2,.3,.5,.6,.9): print('paliers',p,v[int(p*1000)],env(p))
v=np.where(g>=.8-1e-12,2,np.where(g>=.4-1e-12,1.5,0)).astype(float)
for p in (.2,.3,.5,.6,.9): print('paliers b',p,v[int(p*1000)],env(p))
# 4. agence plus exigeante : gain +1 accord a raison, -1 accord a tort
for s in (.5,.6,.8,.99): a,f=pers(.3,s); print('exigence',s,'accord',round(a,3),'gain agence',round(.3-.7*f,3))
# 5. essais caches : bon produit toujours positif, mauvais positif une fois sur cinq
for n in range(1,6): f=1-.8**n; print('essais',n,'fausse alerte',round(f,3),'avis',round(.3/(.3+.7*f),3),'accord',round(.3+.7*f,3) if .3/(.3+.7*f)>=.5 else 0)
