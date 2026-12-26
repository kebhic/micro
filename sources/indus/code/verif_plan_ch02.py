# Nombres du plan du chapitre 2, retrouves numeriquement
import numpy as np
from scipy.optimize import minimize_scalar
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-11}).x
ok=ko=0
def c(n,v,a,t=.06):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(x-y)<=t: ok+=1
        else: ko+=1; print('ECART',n,x,y)
N,k=100,30
def rue(x1,x2,t):                       # deux places x1<x2, trajet t*d^2 ; prix d'equilibre, profits
    d=x2-x1; m=(x1+x2)/2; p=q=k+1.
    s=lambda p,q:m+(q-p)/(2*t*d)
    for _ in range(300):
        p=mx(lambda z:(z-k)*s(z,q),k,k+200); q=mx(lambda z:(z-k)*(1-s(p,z)),k,k+200)
    return p,q,(p-k)*N*s(p,q),(q-k)*N*(1-s(p,q))
c('bouts',rue(0,1,20),[50,50,1000,1000]); c('quarts',rue(.25,.75,20),[40,40,500,500]); c('avance',[rue(.25,1,20)[2]],[880.2])
# aucune place ne vaut mieux que le bout, quelle que soit celle du rival
g=np.linspace(0,.49,15); c('th1',[sum(rue(x,1-b,20)[2]>rue(0,1-b,20)[2]+1e-6 for x in g[1:] for b in (0,.2,.4) if x<1-b)],[0])
X=np.linspace(0,1,200001); T=lambda P,t=20:N*t*np.mean(np.min([(X-x)**2 for x in P],0))
c('trajets',[T([0,1]),T([.25,.75]),T([.5])],[166.7,41.7,166.7])
# trajet proportionnel, t=10, places a et 1-a : brader ou non
def brade(a,t=10):
    d=1-2*a; q=k+t
    def D(p): return 1. if p<q-t*d else 0. if p>q+t*d else .5+(q-p)/(2*t)
    P=np.linspace(k,k+30,300001); return max((p-k)*N*D(p) for p in P[::10])
c('stable',[brade(.2),brade(.25)],[500,500],.5); c('instable',[brade(.4)],[800],1.1)
# rue en rond : N=100, t=40, F=40
F,t=40,40
def rond(n):
    p=k+1.
    for _ in range(4000): p=.5*p+.5*mx(lambda z:(z-k)*(1/n+(p-z)/t),k,p+t/n)
    return p,N*(p-k)/n
c('rond',[*rond(10),*rond(5)],[34,40,38,160]); co=lambda n:n*F+N*t/(4*n)
c('cout',[co(10),co(5),1+np.argmin([co(n) for n in range(1,40)])],[500,400,5]); c('client',[34+t/40,38+t/20,5*(160-F)],[35,40,600])
c('paire',[(34*1.05-30)*(10-100*1.7/80),4*10],[44.9,40])
# village isole : valeurs de 0 a 60, cout nul, 100 clients
z=mx(lambda p:p*N*(1-p/60),0,60); c('village',[z,z*N*(1-z/60),N*(60-z)**2/120],[30,1500,750])
# remplir la rue : marge fixe 10, F=40, l'entrant prend la moitie de l'intervalle
c('remplir',[2*F/(N*10),np.ceil(N*10/(2*F)),N*10/F,N*10/13-F],[.08,13,25,36.9])
print(ok,'bons,',ko,'ecarts')
