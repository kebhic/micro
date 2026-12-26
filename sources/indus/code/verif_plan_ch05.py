# Nombres du plan du chapitre 5, recalcules sans les formules du texte
import numpy as np
from scipy.optimize import minimize_scalar
ok=ko=0
def c(n,v,a,t=.006):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(x-y)<=t*max(1,abs(y)): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}).x
# deux dates, d=0,8 : on choisit le dernier client servi w ; il hesite entre aujourd'hui et demain
d=.8
def demain(w): p=mx(lambda p:p*(w-p),0,w); return p,p*(w-p)
def prof(w): p2,g=demain(w); p1=w-d*(w-p2); return p1*(100-w)+d*g
w=mx(prof,30,99.9); p2,g=demain(w); c('deux dates',[w,w-d*(w-p2),p2,prof(w),max(p*(100-p) for p in range(100))],[75,45,37.5,2250,2500])
# T dates : meme calcul, par recurrence arriere sur une forme lineaire obtenue numeriquement
def T_dates(T,d):
    b,A=1.,.0                                   # prix de reserve du dernier servi = b w' ; valeur future = A w'^2
    out=None
    for k in range(T):
        f=lambda x:(1-x)*b*x+d*A*x*x; x=mx(f,0,1); A,pr=f(x),b*x; b=1-d+d*pr   # reserve : w'-p=d(w'-p_suivant)
        out=(100*pr,1e4*A,x)
    return out
c('T=2',T_dates(2,.8)[:2],[45,2250]); inf=T_dates(400,.8); print('infini',inf); c('infini',inf,[30.9,1545,.691])
c('formules',inf,[100*(1-(1-d)**.5)/d*(1-d)**.5,5000*(1-(1-d)**.5)/d*(1-d)**.5,(1-(1-d)**.5)/d],1e-5)
i=T_dates(4000,.99); print('presse',i); c('presse',i[:2],[9.09,454.5],.01)
print('par dates',[tuple(round(x,1) for x in T_dates(T,.8)[:2]) for T in(1,2,3,5,10)])
# location : (1-d) V/2 par date
c('louer',[sum(d**k for k in range(400))*(1-d)*50*50],[2500])
# clients captifs demain : rue, t=20, cout 30, rente 40 demain
def rue(t,k,rent,d):
    p=q=k+5.
    for _ in range(300):
        B=lambda p,q:min(1,max(0,.5+(q-p)/(2*t))); p=.5*p+.5*mx(lambda z:(z-k+d*rent)*B(z,q),k-d*rent,k+3*t); q=.5*q+.5*mx(lambda z:(z-k+d*rent)*B(z,p),k-d*rent,k+3*t)
    return p,100*(p-k+d*rent)*.5
c('attirer',rue(20,30,40,.8),[18,1000]); c('sans',[rue(20,30,0,.8)[0],1000*(1+.8)],[50,1800])
# anciens captifs et nouveaux, un seul prix
def melange(kap,s1,t=20):
    m=n=t
    for _ in range(400):
        f=lambda z,o,s:z*(kap*s+(1-kap)*min(1,max(0,.5+(o-z)/(2*t)))); m=.6*m+.4*mx(lambda z:f(z,n,s1),0,min(n+t,200)-1e-6); n=.6*n+.4*mx(lambda z:f(z,m,1-s1),0,min(m+t,200)-1e-6)
    return m,n,.5+(n-m)/(2*t)
c('melange',melange(.5,.5),[40,40,.5]); c('gros et petit',melange(.5,.7),[42.67,37.33,.367])
print(ok,'bons,',ko,'ecarts')
