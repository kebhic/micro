# Plan du chapitre 5 : nombres annonces
import numpy as np
from math import comb
from scipy.integrate import quad
from scipy.stats import norm
ok=ko=0
def v(n,b):
    global ok,ko
    ok+=bool(b); ko+=not b; print('' if b else 'ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
w=8.; A=np.linspace(0,40,400001)
def H(z,w=w):                               # chance que la chance de l'un depasse celle de l'autre de moins de z
    z=np.clip(np.asarray(z,float)/(2*w),-1,1); return np.where(z<0,(1+z)**2/2,1-(1-z)**2/2)
def mieux(a2,D,w=w,c=1,h=0): u=D*H(A-a2-h,w)-c*A*A/2; return A[u.argmax()]
v('duel : ecart 160, effort 10',pr(mieux(10,160),10,1e-3) and pr(10*10-50,50) and 180-20==160 and (180+20)/2==100)
v('trop peu de chance (w=4) : pas d equilibre',abs(mieux(10,80,4)-10)>1)
v('limite 2w>=a',pr(mieux(10,102,5.1),10,.01) and abs(mieux(10,98,4.9)-10)>.5)
# n candidats, chance uniforme : pente 1/(2w) pour toutes les places
def pente(n,k,f,F,a,b): return quad(lambda e:(n-1)*comb(n-2,k-1)*F(e)**(n-1-k)*(1-F(e))**(k-1)*f(e)**2,a,b)[0]
v('uniforme : pente independante de n et k',all(pr(pente(n,k,lambda e:1/16,lambda e:(e+8)/16,-8,8),1/16,1e-6) for n in(2,3,5,10) for k in range(1,n)))
q=[pente(10,k,norm.pdf,norm.cdf,-9,9) for k in range(1,10)]; print('cloche, 10 candidats, k places :',np.round(q,3)); v('cloche : mieux a la moitie',int(np.argmax(q))+1==5 and pr(q,q[::-1],1e-6))
def rang(n,D,w):                            # gagner contre n-1 autres a l'effort 10
    d=(A-10)/(2*w); p=np.where(d<0,np.clip(1+d,0,1)**n/n,np.clip(d,0,1)+(1-np.clip(d,0,1)**n)/n); return A[(D*p-A*A/2).argmax()]
v('n candidats : il faut 2w>=(n-1)a',pr(rang(3,204,10.2),10,.01) and abs(rang(3,196,9.8)-10)>.01 and pr(rang(5,410,20.5),10,.01))
# chance commune : on se compare (lineaire, r=1)
s0,s=3.,1.; b=s0/(s0+s); res=(s0+s)-s0**2/(s0+s); v('comparer',pr([b,res,1/(1+4),1/(1+res),.5/(1+4),.5/(1+res)],[.75,1.75,.2,.364,.1,.182]))
B=np.linspace(-1,2,3001); v('poids optimal',pr(B[((1-B)**2*s0+s+B*B*s).argmin()],.75,.002))
# sabotage, peine 3 s^2/2, une unite vaut 10
g=np.linspace(0,12,12001); G=10*(g-g/3)-g*g/2-g*g/6; v('sabotage : ecart 80 au lieu de 160',pr(g[G.argmax()],5,.002) and pr(5*16,80) and pr([10*(10-10/3)-50-100/6,G.max()],[0,16.67]))
# inegaux : la peine de l'un est double
x=10/(1+10/32); v('inegaux',pr([x,x/2],[7.62,3.81]) and pr(mieux(x/2,160),x,.01) and pr(mieux(x,160,c=2),x/2,.01) and pr(mieux(5,160,h=5),10,.01) and pr(mieux(10,160,c=2,h=-5),5,.01))
v('deux tours',290-130==160 and pr((290+130)/2-50,160))
print(ok,'bons',ko,'ecarts')
