# Plan du chapitre 7 : nombres annonces. Utilite racine ; un paiement d'utilite u coute u^2.
import numpy as np
from scipy.optimize import minimize
from itertools import product
ok=ko=0
def v(n,b):
    global ok,ko
    ok+=bool(b); ko+=not b; print('' if b else 'ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
p,c,d,U=.5,1,.25,4; g=c/d; H=lambda n:sum(1/k for k in range(1,n+1))
v('une date : 49 et 9, cout 29',pr([5+2,5-2,(49+9)/2],[7,3,29]) and g==4)
v('payer une fois, en T fois',pr([T*p*(1-p)*(g/T)**2 for T in(1,2,10)],[4,2,.4]))
def direct(T):                       # moindre cout, toutes les histoires, sans formule
    hs=[h for t in range(1,T+1) for h in product((1,0),repeat=t)]; ix={h:i for i,h in enumerate(hs)}; n=len(hs)
    w=np.array([.5**len(h) for h in hs])
    def val(h):                      # coefficients de la suite, effort toujours fait, apres l'histoire h
        a=np.zeros(n); 
        for k in hs:
            if k[:len(h)]==h and len(k)>len(h): a[ix[k]]=.5**(len(k)-len(h))
        return a
    A=[w]; b=[T*(U+c)]; 
    for t in range(T):
        for h in product((1,0),repeat=t):
            r=np.zeros(n); G,B=h+(1,),h+(0,); r[ix[G]]+=1; r[ix[B]]-=1; r+=val(G)-val(B); A.append(r); b.append(g)
    A=np.array(A); b=np.array(b); Wi=np.diag(1/w); u=Wi@A.T@np.linalg.solve(A@Wi@A.T,b); return (w*u*u).sum(),{h:u[ix[h]] for h in hs}
for T in(1,2,3,4,5,6): K,u=direct(T); v(f'{T} dates : secret = 4 x harmonique = {4*H(T):.2f}, au lieu de {4*T} ; plus petite utilite {min(u.values()):.2f}',pr(K,25*T+4*H(T),1e-6) and min(u.values())>0)
K,u=direct(2); v('deux dates : utilites',pr([u[(1,)],u[(0,)],u[1,1],u[1,0],u[0,1],u[0,0]],[6,4,8,4,6,2]) and K==K)
K,u=direct(3); v('trois echecs de suite',pr([u[(0,)]**2,u[0,0]**2,u[0,0,0]**2],[18.78,11.11,1.78]))
v('le salaire attendu monte',pr([(64+16)/2,(36+4)/2],[40,20])); v('envie d epargner',1/12<.5*(1/16+1/8)); s=4
v('une reserve de 4',pr(np.sqrt(32)+.5*(np.sqrt(68)+np.sqrt(20)),12.016,.001) and pr(np.sqrt(68)-np.sqrt(20),3.77))
v('salaire qui ne baisse pas',pr(8+.5*16+.5*8,20)); print(ok,'bons',ko,'ecarts')
