# Chapitre 4 : chaque nombre du texte, recalcule. Lancer depuis le dossier du volume.
import numpy as np
from math import log,exp
from scipy.optimize import minimize,minimize_scalar,brentq
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(x-y)<=(t or .5*10**-d*1.02+1e-9): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}).x
def ds(K,ep,ea,c0,tax=1.):
    r=minimize(lambda z:-((exp(z[0])-c0)*K*exp(-ep*z[0]+ea*z[1])-tax*exp(z[1])),[log(c0*2),5],method='Nelder-Mead',options={'xatol':1e-11,'fatol':1e-11,'maxiter':20000}).x
    p,A=np.exp(r); Q=K*p**-ep*A**ea; return p,A,Q,A/(p*Q)
c('regle',ds(1e5,2,.1,30),[60,136.2,45.4,.05],.06); D=ds(4e5,2,.1,30); c('fois 4',[D[1],D[0]*D[2],D[3],4**(1/.9)],[636,12712,.05,4.67],.6); c('2724',[60*45.4069],[2724],.6)
c('ex2',[ds(1e6,3,.15,40)[0],ds(1e6,3,.15,40)[3]],[60,.05],1e-3); c('ex3',[.2*.4*2e6,2e6*.002,.4*2e6*.002],[160000,4000,1600]); c('ex4',[.2*.75,.2*.1],[.15,.02]); T=ds(1e5,2,.1,30,1.25); c('ex5',[T[0],T[3]],[60,.04],1e-3)
c('boites',[.9**10,.9**20,exp(-1),exp(-2)],[.349,.122,.368,.135]); f=lambda g,b:1-exp(-mx(lambda l:g*(1-exp(-l))-b*l,0,12))
q=mx(lambda p:p*(60-p)/60,0,60); c('theatre',[q,q*(60-q)/60,(60-q)**2/120,f(15,5),f(22.5,5),log(3),log(4.5)],[30,15,7.5,.667,.778,1.10,1.50],.006)
# Butters : simulation exacte des moyennes par integration
def but(V,k,b):
    L=mx(lambda l:(V-k)*(1-exp(-l))-b*l,0,14); x=(np.arange(400000)+.5)/400000; pr=k+b*np.exp(L*x)       # G(p)=L x
    paye=np.sum(pr*np.exp(-L*x)*L)/400000/(1-exp(-L)); return L,1-exp(-L),pr.mean(),paye,(V-k)*(1-exp(-L))-b*L,b*L
c('butters',but(100,20,10),[2.08,.875,53.7,43.8,49.2,20.8]); c('vendre',[10/10,10/40,10/80],[1,.25,.125]); c('ex10',but(60,20,5)[1:4],[.875,36.8,31.9]); B=but(100,20,1); c('ex11',[B[0],B[1],B[3],B[4],B[5]],[4.38,.9875,24.4,74.6,4.38]); c('ex27',[but(90,10,20)[1]],[.75],1e-5)
rg=np.random.default_rng(1); n=300000; m=int(n*log(8)); pr=20+10*8**rg.random(m); best=np.full(n,np.inf); np.minimum.at(best,rg.integers(0,n,m),pr); c('profit nul',[(p-20)*np.mean(best>p) for p in(30,45,70,99.99)],[10]*4,.12)
c('ex6',[1000*exp(-2),1000*2*exp(-2),1000*(1-3*exp(-2))],[135,271,594]); c('ex7',[log(10),log(100)],[2.3,4.6]); c('ex8',[f(20,4),f(30,4),log(5),log(7.5)],[.8,.867,1.61,2.01],.006); c('ex9',[brentq(lambda b:f(20,b)-f(30,4),1,5)],[2.67]); c('ex12',[log(2)/log(8),.5],[1/3,.5],1e-6)
c('ex13',[80*(1-exp(-l))-10*l for l in[brentq(lambda l:80*(1-exp(-l))-10*l,1,9)]],[0],1e-6)
# rue : demande calculee client par client, desistement compris
X=(np.arange(2000)+.5)/2000
def dem(m1,m2,ph1,ph2,t,W):                     # marges, W = V - c
    u1=W-m1-t*X; u2=W-m2-t*(1-X); return ph1*((1-ph2)*np.mean(u1>=0)+ph2*np.mean((u1>=0)&(u1>u2)))
def dex(m1,m2,ph,t,W):                           # meme demande, longueurs exactes
    k=min(1,max(0,(W-m1)/t)); return (1-ph)*k+ph*min(k,min(1,max(0,.5+(m2-m1)/(2*t))))
def eq(ph,t,W=None):                             # prix commun dont personne ne veut s'ecarter, meme beaucoup
    out=[]
    for m in np.arange(.5*t,4*t,t/40):
        w=W or m+t+3
        if max(z*dex(z,m,ph,t,w) for z in np.arange(t/80,w,t/80))<=m*dex(m,m,ph,t,w)+1e-9: out.append(m)
    return np.mean(out) if out and np.ptp(out)<=t/8 else -1
c('marge',[eq(p,20) for p in(.5,.8,1)],[60,30,20],.8)
def test(a,t,W,N=100):                           # equilibre candidat, puis tous les ecarts
    r=(2*a/t)**.5; ph=2/(1+r); m=t*r; g0=m*dem(m,m,ph,ph,t,W)-a*ph**2/2; best=0
    for z in np.arange(1,W,1.): d=dem(z,m,1,ph,t,W)*z; x=min(1,d/a); best=max(best,x*d-a*x*x/2)
    return ph,m,N*g0,best*N
A=test(22.5,20,60); c('cher',A[:3],[.8,30,720],.8); G=test(40,20,60); c('cher2',G[:3],[2/3,40,889],.9); c('aucun ecart',[A[3]<=A[2]+.8,G[3]<=G[2]+.8],[1,1])
c('ex14',[eq(.6,12),2*.6*.4,.16,eq(1,12)],[28,.48,.16,12],.5); c('ex15',[test(20,10,45)[1],test(20,10,45)[2],test(45,10,45)[0],test(45,10,45)[1],test(45,10,45)[2]],[20,444,.5,30,562.5],.9)
c('ex16',[17.5*(2/3)**2/2,2*100*17.5*(2/3)**2/2,888.9-720,.2**2,(1/3)**2],[3.89,778,169,.04,.11],.6)
def course(M,F=None):
    M=np.array(M,float); a=np.ones(len(M))
    for _ in range(4000):
        for i in range(len(M)):
            S=a.sum()-a[i]; z=max(0,mx(lambda x:M[i]*x/(x+S)-x,0,M[i])); a[i]=.8*a[i]+.2*(z if F is None else min(z,F))
    return a
for k,(x,y) in {2:(250,500),5:(160,800),3:(222.2,666.7)}.items(): a=course([1000]*k); c('course',[a[0],a.sum(),1000/k-a[0]],[x,y,1000/k**2],.1)
c('ex17',[course([900]*3)[0]],[200],.1); c('ex18',[1000/25],[40]); a=course([1000,1000],100); c('ex19',[a[0],500-a[0]],[100,400],.1); a=course([1000,500]); c('ex20',[a[0],a[1],a[0]/a.sum()],[222,111,.667],.5); c('ex29',[course([1600]*4)[0]],[300],.1)
c('fideles',[(180+14)/4,(194/400-.05)*100,4/4,190/4-5,47.5],[48.5,43.5,1,42.5,47.5]); p=.228; c('sort',[.2*90+.8*7,.2*90+.8*5,100*(2*p*(1-p)/500)**.5,4*p*(1-p)/.008**2],[23.6,22,2.7,11000],60 if 0 else None) if 0 else c('sort',[.2*90+.8*7,.2*90+.8*5,100*(2*p*(1-p)/500)**.5],[23.6,22,2.7]); c('11000',[4*p*(1-p)/.008**2],[11000],30)
c('ex22',[95/2,210/7,47.5-30,5/2,45-30],[47.5,30,17.5,2.5,15]); c('ex23',[4*50,400*.6,16*50,1000*.6,800*.6],[200,240,800,600,480]); c('ex31',[100*(.11*.89*2/5000)**.5],[.6],.05); c('ex26',[exp(-3),1-exp(-1)],[.05,.63]); c('ex28',[eq(.5,10)],[30],.4)
# les opticiens
W=90; c('opt',[eq(.8,20,W),eq(.5,20,W)],[30,60],.8)
def cl(ph,m):
    b=np.mean(np.maximum(W-m-20*X,W-m-20*(1-X))); k=np.mean(W-m-20*X); return 1000*(ph*ph*b+2*ph*(1-ph)*k)
c('opt2',[1000*dem(30,30,.8,.8,20,W),1000*dem(60,60,.5,.5,20,W),375*60,480*30-7200,cl(.8,30),cl(.5,60)],[480,375,22500,7200,51200,16250],1); c('stable',[max(z*dem(z,60,.5,.5,20,W) for z in np.arange(1,90,.5))<=22.5+1e-2,max(z*dem(z,30,.8,.8,20,W) for z in np.arange(1,90,.5))<=14.4+1e-2],[1,1]); c('bilan',[51200-16250,45000-14400,65600-61250],[34950,30600,4350])
c('lunettes',[33.04/26.34,50+127],[1.25,177]); print(ok,'bons,',ko,'ecarts')
