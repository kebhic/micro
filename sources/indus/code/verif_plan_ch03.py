# Nombres du plan du chapitre 3, recalcules sans les formules du texte
import numpy as np
from scipy.optimize import minimize_scalar
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}).x
ok=ko=0
def c(n,v,a,t=.006):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(x-y)<=t*max(1,abs(y)): ok+=1
        else: ko+=1; print('ECART',n,x,y)
def parts(s1,s2,p1,p2,lo=0,hi=100,n=100):   # basse, haute ; gouts repartis egalement
    d=(p2-p1)/(s2-s1); e=p1/s1
    if e>=d: return 0.,n*np.clip(hi-max(p2/s2,lo),0,hi-lo)/(hi-lo)
    return n*max(0,min(d,hi)-max(e,lo))/(hi-lo), n*np.clip(hi-max(d,lo),0,hi-lo)/(hi-lo)
def duo(s1,s2,lo=0,hi=100):
    p1,p2=5.,50.
    for _ in range(400):
        p2=mx(lambda z:z*parts(s1,s2,p1,z,lo,hi)[1],p1*s2/s1*0+p1,p1+hi*(s2-s1)); p1=mx(lambda z:z*parts(s1,s2,z,p2,lo,hi)[0],0,p2*s1/s2)
    a,b=parts(s1,s2,p1,p2,lo,hi); return p1,p2,a,b,p1*a,p2*b
D=duo(1,2); c('duo',D,[14.29,57.14,28.57,57.14,408.2,3265.3]); c('rapport',[D[5]/D[4]],[8])
g=np.linspace(.2,1.95,71); v=[duo(x,2)[4] for x in g]; c('meilleure basse',[g[int(np.argmax(v))]],[8/7],.03)
B=duo(8/7,2); c('basse 4/7',[B[4],B[5]],[416.7,2916.7]); c('copie',[duo(1.8,2)[4],duo(1.8,2)[5]],[187.3,832.5],.01)
c('haute monte',[sum(np.diff([duo(1,x)[5] for x in np.linspace(1.1,4,25)])<=0)],[0])
# monopole : une ou deux qualites
best=(0,)
for p2 in np.arange(80,121,2.):
    for p1 in np.arange(2,80,1.): 
        a,b=parts(1,2,p1,p2); best=max(best,(p1*a+p2*b,p2,a))
c('monopole seul',[best[0],best[1]],[5000,100])
# gouts serres
M=duo(1,2,40,100); c('40-100',M,[6.667,53.33,11.11,88.89,74.07,4740.7]); M=duo(1,2,60,100); c('60-100',[M[2],M[3]],[0,100],.01)
# au plus n vendeurs si b<=2^n a : essais, qualites tirees au sort
rg=np.random.default_rng(1); worst=0
def oligo(s,lo,hi=100.,it=1500):
    s=np.sort(s)[::-1]; k=len(s); p=np.linspace(.3,.01,k)*hi*s[0]
    G=np.linspace(lo,hi,4001)
    def q(P):
        U=np.outer(G,s)-P; j=U.argmax(1); return np.bincount(j,minlength=k)/len(G)
    # conditions du premier ordre par relaxation, prix positifs
    for _ in range(it):
        for i in range(k):
            up=lambda z:(p[i-1]-z)/(s[i-1]-s[i]) if i else hi
            dn=lambda z:max(lo,(z-p[i+1])/(s[i]-s[i+1])) if i<k-1 else lo
            z=mx(lambda z:z*max(0,min(up(z),hi)-dn(z)),0,(p[i-1] if i else p[1]+hi*(s[0]-s[1])))
            if z*max(0,min(up(z),hi)-dn(z))<1e-7: z=0.    # sans client : prix au cout
            p[i]=.5*p[i]+.5*z
    return (q(p+1e-9*0)>2e-3).sum()
bad=0
for _ in range(12):
    s=np.cumsum(rg.uniform(.2,1,4))+.5
    for lo,m in((60,1),(30,2),(14,3)):
        w=oligo(s,lo,it=120); bad+=w>m
c('nombre borne',[bad],[0])
# Sutton : cout F u^beta, recettes de Cournot a depense S
def pi(ui,u,n,S):                       # equilibre en quantites resolu par iteration, cout unitaire 1
    U=np.array([ui]+[u]*(n-1)); x=np.ones(n)*S/n
    lam=np.sum(1/U)/(U.size-1); r=np.maximum(0,1-1/(lam*U)); return S*r[0]**2
def cour(ui,u,n,S):                     # controle direct : meilleures quantites
    x=np.ones(n)*S*.2; U=np.array([ui]+[u]*(n-1))
    for _ in range(300):
        for i in range(n):
            R=U@x-U[i]*x[i]; x[i]=.5*x[i]+.5*max(0,(np.sqrt(S*U[i]*R)-R)/U[i])
    lam=S/(U@x); return (lam*U[0]-1)*x[0]
c('recette',[cour(1.3,1,4,1000)],[pi(1.3,1,4,1000)])
for S in(1600,6400,16000):
    F=100; be=4.5; u=(S/16/F)**(1/be); c('zero',[cour(u,u,4,S)-F*u**be],[0],.01)
    c('pas d ecart',[max(pi(v*u,u,4,S)-F*(v*u)**be for v in np.linspace(max(1/u,.5),2,200))<=1e-6],[1])
c('n',[2*(n-1)**2/n for n in(2,3,4,5)],[1,8/3,4.5,6.4]); c('couts fixes',[1600/16,16000/16,(16000/100)**.5],[100,1000,12.65])
c('abime',[100*100,300*30,100*88+200*28,100-88],[10000,9000,14400,12])
# norme minimale : la basse doit etre au moins 1.5
N=duo(1.5,2); print('norme 1.5',np.round(N,2)); cs=lambda s1,D:sum(max(0,x*s1-D[0],2*x-D[1]) for x in np.arange(.5,100)); print('clients',cs(8/7,B),cs(1.5,N))
print(ok,'bons,',ko,'ecarts')
