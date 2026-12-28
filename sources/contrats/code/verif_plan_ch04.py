# Plan du chapitre 4 : nombres annonces
import numpy as np, itertools
from scipy.optimize import linprog
ok=ko=0
def v(n,b):
    global ok,ko
    ok+=bool(b); ko+=not b; print('' if b else 'ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
# 1. une part 1/n : gain total rapporte a l'ideal
v('un nieme',pr([2/n-1/n**2 for n in(2,3,5,10)],[.75,.556,.36,.19]))
# 2. deux associes : resultat 60, ou 20 ; peine 10 chacun ; 0,8 ensemble, 0,4 si un seul
gain=.4*40; v('utile',gain>10 and gain<20)
def equilibre(P,x,c,neg=True):     # P[a1][a2] : chances ; parts s1+s2=x ; obtenir (1,1)
    n=len(x); D1=np.array(P[1][1])-np.array(P[0][1]); D2=np.array(P[1][1])-np.array(P[1][0])
    # s1 libre ; s2=x-s1
    A=[-D1,D2]; b=[-c,-c+D2@x]; r=linprog(np.zeros(n),A_ub=A,b_ub=b,bounds=[(None,None) if neg else (0,t) for t in x]); return r.status==0
x2=np.array([60,20.]); g=lambda p:[p,1-p]
P2=[[g(.1),g(.4)],[g(.4),g(.8)]]; v('total seul : impossible',not equilibre(P2,x2,10))
x3=np.array([60,20,20.]); P3=[[[.1,.45,.45],[.4,.5,.1]],[[.4,.1,.5],[.8,.1,.1]]]     # defaut du mur, du toit ; joueur 1 = macon
v('defaut vu : possible, sans rien prendre',equilibre(P3,x3,10,False)); s=np.array([30,0,20.]); v('contrat',pr(np.dot(np.array(P3[1][1])-np.array(P3[0][1]),s),12))
v('peine max',equilibre(P3,x3,15.9) and equilibre(P3,x3,40))
# 3. un tiers qui prend : 30 et 30 si reussi, rien sinon
v('tiers',pr(.4*30,12) and pr(.2*20,4))
# 4. payer inegalement des gens pareils : chances 0,1 0,2 0,4 0,8 ; peine 3
p=[.1,.2,.4,.8]; c=3
def equil(b):                      # equilibres purs
    E=[]
    for a in itertools.product((0,1),repeat=3):
        k=sum(a)
        if all((p[k]-p[k-1])*b[i]>=c-1e-9 if a[i] else (p[k+1]-p[k])*b[i]<=c+1e-9 for i in range(3)): E.append(a)
    return E
print('7,5 chacun',equil([7.5]*3)); print('30 15 7,5 (+)',equil([30.01,15.01,7.51])); print('30 chacun',equil([30.01]*3))
v('couts',pr([.8*22.5,.8*52.5,.8*90],[18,42,72])); 
best=min(sum(b) for b in itertools.product(np.arange(2.5,35,2.5)+.01,repeat=3) if equil(b)==[(1,1,1)]); v('le moins cher a un seul equilibre',abs(best-52.53)<1e-6)
# 5. s'aider : chance 0,5 +0,3 travail (peine 3), +0,2 si l'autre aide (peine 1)
v('aide',pr([3/.3,1/.2],[10,5]))
print(ok,'bons',ko,'ecarts')
