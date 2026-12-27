# Nombres du plan du chapitre 6 (Compter), recalcules.
# A possede (10,r), u=x1-1/(2 x2^2) ; B possede (s,10), u=x2-1/(2 x1^2). t = racine cubique de p1/p2 : s t^3 - t^2 + t - r = 0
import numpy as np
from math import sqrt
from scipy.optimize import brentq
ok=ko=0
def c(n,x,y,t=.0051):
    global ok,ko
    if np.allclose(x,y,atol=t): ok+=1
    else: ko+=1; print('ECART',n,x,y)
eq=lambda r,s:sorted(z.real for z in np.roots([s,-1,1,-r]) if abs(z.imag)<1e-9 and z.real>0)
D=lambda r,s:18*r*s-4*r-4*s+1-27*r*r*s*s                      # discriminant
def z2(t,r,s,K=10):                                           # demande excedentaire du bien 2, coins compris
    P=t**3; a=np.minimum(t,K*P+r); b=np.minimum(1/t,(K+s*P)/P); return a+(K+s*P-P*b)-(K+r)
c('trois',eq(2/7,2/7),[.5,1,2]); assert all(abs(z2(t,2/7,2/7))<1e-9 for t in eq(2/7,2/7))
c('cuspide',D(1/3,1/3),0,1e-12)
s=2/7; b=sorted(np.roots([-27*s*s,18*s-4,1-4*s]).real); c('plis r',b,[.210,.308],.0006)
t=sorted(np.roots([3*s,-2,1]).real); c('plis t',t,[.726,1.608],.0006); R=lambda t:s*t**3-t*t+t
c('r(t)',[R(t[0]),R(t[1])],[.308,.210],.0006); a=1/s-2*t[0]; e=1/s-2*t[1]; c('sauts P',[t[0]**3,a**3,t[1]**3,e**3],[.382,8.60,4.155,.0229],.006)
c('nombre',[len(eq(r,s)) for r in(.20,.25,.30,.32)],[1,3,3,1])
sg=[np.sign(3*s*t*t-2*t+1) for t in(.5,1,2)]; c('indices',sg,[1,-1,1]); c('somme',sum(sg),1)
# le calcul direct, coins compris, retrouve le meme nombre d'equilibres
T=np.exp(np.linspace(-6,6.001,400000))
for r in(.05,.2,.25,2/7,.3,.32,.6):
    for q in(2/7,.1,.4):
        Z=z2(T,r,q); m=(np.sign(Z[1:])!=np.sign(Z[:-1])).sum(); c(('direct',r,q),m,len(eq(r,q)))
        for t0 in eq(r,q):
            P=t0**3
            if q==2/7 and r>=.2: assert 10+(r-t0)/P>0 and 10+q*P-t0*t0>0
# comparaison : aire des (r,s) de ]0,1[^2 a trois equilibres
n=2000; g=(np.arange(n)+.5)/n; A,B=np.meshgrid(g,g); print('part a trois',(D(A,B)>0).mean())
# parite et frequence : deux personnes, u=-(a^4/x1^3... ) CES tirees au hasard, elasticite sig, k = poids du bien 1 dans la demande
rng=np.random.default_rng(6)
def nb(sig,m=20000):
    P=np.exp(np.linspace(-150,150,6000)); N=[]
    for _ in range(m):
        w=rng.uniform(0,1,(2,2)); al=rng.uniform(0,1,2); z=0.
        for h in(0,1): k=al[h]; z=z+(k*P**-sig*w[h,1]-(1-k)*w[h,0])/(k*P**(1-sig)+1-k)
        N.append((np.sign(z[1:])!=np.sign(z[:-1])).sum())
    return np.bincount(N)
for sig in(1,.5,.25,.1,.05): print('CES',sig,nb(sig))
print(ok,'bons',ko,'ecarts')
