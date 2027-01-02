# Plan du chapitre 8 : nombres, contre calcul bayesien direct et optimisation.
import numpy as np
from scipy.optimize import minimize_scalar
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
A,R=4.,12.   # variances du talent, du hasard
def poids(T,A=A,R=R,q=0):
    """effet d'un point de plus a la date t sur les salaires suivants, par projection gaussienne directe"""
    S=np.array([[A+q*min(i,j) for j in range(T)] for i in range(T)])   # cov des talents
    e=np.zeros(T)
    for k in range(1,T):
        c=np.linalg.solve(S[:k,:k]+R*np.eye(k),S[:k,k]); e[:k]+=c
    return e
v('cinq ans',pr(poids(5),[.76,.51,.31,.14,0]))
v('formule',pr(poids(9)[0],sum(4/(4*k+12) for k in range(1,9))))
v('trop d effort : 7 ans non, 8 ans oui',poids(7)[0]<1<poids(8)[0] and pr([poids(7)[0],poids(8)[0]],[.996,1.096],.001))
v('plus de hasard, moins',pr(poids(5,4,36)[0],sum(1/(k+9) for k in range(1,5))) and poids(5,4,36)[0]<poids(5)[0]<poids(5,12,12)[0])
print('hasard 36 :',poids(5,4,36).round(2),' talent 12 :',poids(5,12,12).round(2))
v('talent qui change',pr(poids(5,4,12,1),[1-.75**j for j in (4,3,2,1,0)],1e-9)); print('change :',poids(5,4,12,1).round(2),poids(21,4,12,1)[0].round(3))
v('equipe',pr(4/(2*4+2*12),.125))
# la prime prend le relais : deux dates, aversion r=1/15, revenu total
r=1/15; w=A/(A+R); S1=A*R/(A+R)
b2=minimize_scalar(lambda b:-(b-b*b/2-r/2*b*b*(S1+R)),bounds=(0,1),method='bounded').x
B=minimize_scalar(lambda a:-(a-a*a/2-r/2*((a+b2)**2*A+(a*a+b2*b2)*R)),bounds=(0,1),method='bounded').x
b1=B-(1-b2)*w; v('primes',pr([b2,B,b1],[.5,13/31,13/31-.125],1e-4)); print('prime',b1.round(3),b2.round(3),'effort',B.round(3))
print(ok,'bons,',ko,'ecart')
