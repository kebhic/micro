# Nombres du plan du chapitre 4, recalcules sans les formules du texte
import numpy as np
from scipy.optimize import minimize, minimize_scalar
ok=ko=0
def c(n,v,a,t=.006):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(x-y)<=t*max(1,abs(y)): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}).x
# regle de Dorfman et Steiner : Q = K p^-2 A^0.1, cout 30
for K in(1e5,4e5):
    r=minimize(lambda z:-((np.exp(z[0])-30)*K*np.exp(-2*z[0]+.1*z[1])-np.exp(z[1])),[4,5],method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-10,'maxiter':9000}).x
    p,A=np.exp(r); print('DS',K,p,A,A/(p*K*p**-2*A**.1),K*p**-2*A**.1); c('5%',[p,A/(p*K*p**-2*A**.1)],[60,.05])
# Butters : prospectus au hasard, V=100, c=20, b=10
l=mx(lambda l:80*(1-np.exp(-l))-10*l,0,9); c('optimum',[l,np.exp(-l),80*(1-np.exp(-l))-10*l],[2.08,.125,49.2])
# simulation de l'equilibre : prix tires avec lambda F(p)=ln((p-20)/10)
rg=np.random.default_rng(0); n=400000; k=rg.poisson(np.log(8),n); m=int(k.sum()); pr=20+10*8**rg.random(m); idx=np.repeat(np.arange(n),k)
best=np.full(n,np.inf); np.minimum.at(best,idx,pr); inf=np.isfinite(best); print('informes',inf.mean(),'prix moyen affiche',pr.mean(),'prix moyen paye',best[inf].mean(),'gain par client',(100-best[inf]).sum()/n)
pp=np.array([30,40,60,99.9]); c('profit nul',[(x-20)*np.mean(np.minimum(best,1e9)>x) for x in pp],[10]*4,.015)
# deux vendeurs, part phi informee, cout a phi^2/2 par client
def duo(a,t=20,N=100):
    ph,m=.5,30.
    for _ in range(400):
        r=minimize(lambda z:-(z[0]*z[1]*((1-ph)+ph*np.clip((m-z[1]+t)/(2*t),0,1))-a*z[0]**2/2),[ph,m],bounds=[(0,1),(0,200)],method='L-BFGS-B').x; ph,m=.5*ph+.5*r[0],.5*m+.5*r[1]
    return ph,m,N*(ph*m*((1-ph)+ph/2)-a*ph**2/2)
c('GS',duo(22.5),[.8,30,720],.01); c('GS cher',duo(40),[2/3,40,888.9],.01); c('GS limite',duo(10),[1,20,500],.02)
# course : part a_i / somme
def course(n,M=1000):
    a=np.ones(n)
    for _ in range(3000):
        for i in range(n): S=a.sum()-a[i]; a[i]=.7*a[i]+.3*max(0,mx(lambda x:M*x/(x+S)-x,0,M))
    return a[0],a.sum()
c('course',course(2)+course(5),[250,500,160,800],.01)
# monopole face a des valeurs de 0 a 60 : prix 30, message a 5
q=mx(lambda p:p*(60-p)/60,0,60); g=q*(60-q)/60; s_=(60-q)**2/120
m=mx(lambda l:g*(1-np.exp(-l))-5*l,0,9); w=mx(lambda l:(g+s_)*(1-np.exp(-l))-5*l,0,9); c('monopole',[g,s_,1-np.exp(-m),1-np.exp(-w)],[15,7.5,2/3,7/9])
c('butters',[inf.mean(),pr.mean(),best[inf].mean()],[.875,53.7,43.8],.01)
print(ok,'bons,',ko,'ecarts')
