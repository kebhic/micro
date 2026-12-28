# Nombres du plan du chapitre 10 (Sans fin), recalcules.
import numpy as np
from scipy.optimize import brentq
T=np.arange(3000)
print('patient 20 ans', (.8/.9)**20)
# 1. log, A patient .9, B .8, chacun possede 1 par date (total 2) : methode de Negishi
bA,bB=.9,.8
def eq(eA,eB):
    W=eA+eB
    def D(a):
        cA=W*a*bA**T/(a*bA**T+(1-a)*bB**T); p=(a*bA**T+(1-a)*bB**T)/W; return (p*(cA-eA)).sum()
    a=brentq(D,1e-6,1-1e-6); cA=W*a*bA**T/(a*bA**T+(1-a)*bB**T); p=(a*bA**T+(1-a)*bB**T)/W; return a,cA,p/p[0]
a,cA,p=eq(np.ones(3000),np.ones(3000)); r=p[:-1]/p[1:]-1
print('poids A',a,'cA',cA[[0,1,5,10,20,40]].round(3),'cB',(2-cA)[[0,1,5,10,20,40]].round(3),'taux %',(100*r[[0,5,10,20,40]]).round(2))
W=np.cumsum((p*(1-cA))[::-1])[::-1]/p; print('dette de B (valeur a rembourser) en t',(-np.cumsum(p*(1-(2-cA)))/p)[[0,1,5,10,20,40]].round(3),'limite',1/(1/bA-1)/1)
# 2. meme patience, jours pairs / impairs
for b in(.9,.5): print('pairs impairs',b,2*0+1/(1+b),b/(1+b))
# 3. part des n premieres annees dans une valeur perpetuelle constante
for r in(.026,.03,.05): print('part 40/99/999 ans',r,[round(1-(1+r)**-n,4) for n in(40,99,100,999)])
# 4. liminf : cout de k a partir de la date S
print('cout de 1 a partir de S, beta=.9',[round(.9**S/(1-.9),4) for S in(0,20,50,100)])
