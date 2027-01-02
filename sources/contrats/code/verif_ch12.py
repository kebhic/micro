# Chapitre 12 : nombres du texte ; enonces testes par recherche directe sur des cas tires au hasard.
import numpy as np
from scipy.optimize import linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.06:np.allclose(a,b,atol=d); rng=np.random.default_rng(12)
def laisser(p,q,B,n=1,commun=False):
    """moindre paiement moyen W_0..W_n>=0 (selon le nombre de reussites) qui evite toute paresse"""
    def loi(m):
        if commun:                                  # un seul tirage u : reussit si u<p (tenu) ou u<q (neglige)
            L=np.zeros(n+1); L[n]=q if m else p; L[n-m]+=(p-q) if m else 0; L[0]+=1-p; return L
        L=np.array([1.])
        for i in range(n): r=q if i<m else p; L=np.convolve(L,[1-r,r])
        return L
    c=loi(0); A=[loi(m)-c for m in range(1,n+1)]; b=[-m*B for m in range(1,n+1)]
    s=linprog(c,A_ub=A,b_ub=b,bounds=[(0,None)]*(n+1)); return s.fun,s.x
b=True
for _ in range(150):
    q,p=np.sort(rng.uniform(.05,.97,2)); B=rng.uniform(1,30)
    if p-q<.03: continue
    b&=pr(laisser(p,q,B)[0],p*B/(p-q),1e-5) and pr(laisser(p,q,B,2)[0],2*p*B/(p-q)*p/(p+q),1e-5) and pr(laisser(p,q,B,2,True)[0],2*p*B/(p-q),1e-5)
    n=int(rng.integers(3,6)); b&=pr(laisser(p,q,B,n)[0],n*B/(1-(q/p)**n),1e-4)
v('recompenses, 150 tirages',b)
P=lambda X,p,q,B:p*X-laisser(p,q,B)[0]
v('promettre',pr(P(150,.8,.5,15),80) and pr(P(150,.8,.5,12),88) and pr(P(150,.8,.4,15),90) and pr(P(150,.8,.5,7.5),100) and pr(P(150,.8,.5,9),96) and pr(laisser(.9,.6,12)[0],36))
v('indifferent',(60+120+120)/3==100 and 60/3==20 and (30+75+75)/3==60 and (15+75)/3==30)
v('deux',pr(laisser(.8,.5,15,2)[1][2],76.92) and pr(200-240+laisser(.8,.5,15,2)[0],9.23) and pr(laisser(.8,.4,15,2)[0],40) and pr(360-laisser(.8,.5,15,3)[0],300.47) and pr(laisser(.8,.5,9,2)[1][2],46.15))
su=lambda I,X,p,q,b_,c:(I+c-P(X,p,q,b_),p*c/(p-q)-c)
v('surveillant',pr(su(100,150,.8,.5,9,3),(7,5)) and su(100,150,.8,.5,6,3)[0]<0 and pr(su(100,150,.8,.5,9,12)[0],16) and pr(.8*6/.3,16) and 24-12==12)
v('coup dur',60+25-80==5 and 120-85==35 and 90-60==30 and 60+17.5==77.5 and 50+50-80==20 and 50-40==10)
b=True
for _ in range(400):
    g1,g2=rng.uniform(0,100,2); h=rng.uniform(1,50); v1=g1+rng.uniform(.01,.99)*h; v2=g2+h+rng.uniform(.1,40); pi=rng.uniform(0,1)
    def issue(g,w,m):
        if m=='B': return (w,w) if w>g else (g,g+h)
        return (w-h,w) if w-h>g else (g,g+h)
    R=lambda a,c:tuple(pi*np.array(issue(g1,v1,a))+(1-pi)*np.array(issue(g2,v2,c))); best=pi*max(g1+h,v1)+(1-pi)*max(g2+h,v2)
    b&=pr(R('B','B')[0],pi*v1+(1-pi)*v2,1e-9) and pr(R('S','S'),(pi*g1+(1-pi)*(v2-h),best),1e-9) and pr(R('S','B'),(pi*g1+(1-pi)*v2,best),1e-9) and R('B','B')[1]<best
v('decider, 400 tirages',b)
v('decider nombres',50+15==65 and 55+35==90 and 50+35==85 and 70+35-85==20 and 50+25==75)
sa=lambda Y,pi,D,i,j,f:pi*max(Y+j*f-D,0)+(1-pi)*max(j*f-D,0)-i*f; cr=lambda Y,pi,D,j,f:pi*min(Y+j*f,D)+(1-pi)*min(j*f,D)
b=True
for _ in range(400):
    pi=rng.uniform(.05,.95); i=rng.uniform(1,30); j=i*rng.uniform(1.01,2); D=j*rng.uniform(1,3); Y=D*rng.uniform(1,2)
    b&=(sa(Y,pi,D,i,j,1)<sa(Y,pi,D,i,j,0))==(pi*j<i)
    if pi*j<i and pi*D>=i:
        lo,hi=max(j,D-(1-pi)*j/pi),D-(i-pi*j)/pi; b&=lo<=hi+1e-9
        for d in np.linspace(j,D,23):
            dans=D-(1-pi)*j/pi<=d<=hi; gg=cr(Y,pi,d,j,1)>=pi*D-1e-12 and sa(Y,pi,d,i,j,1)>=sa(Y,pi,D,i,j,0)-1e-12
            if min(abs(d-hi),abs(d-(D-(1-pi)*j/pi)))>1e-6: b&=dans==gg
            b&=sa(Y,pi,d,i,j,1)<sa(Y,pi,d,i,j,0)
v('dettes, 400 tirages',b)
v('dettes nombres',(cr(100,.5,50,40,1),sa(100,.5,50,30,40,1),sa(100,.5,50,30,40,0),sa(100,.5,80,30,40,0))==(45,15,25,10) and sa(100,.5,80,18,40,1)-10==2 and cr(100,.5,35,40,1)==35 and sa(100,.5,35,30,40,1)==25 and sa(100,.5,60,30,40,0)==20)
v('serre',pr(P(200,.75,.5,20),90) and pr(su(130,200,.75,.5,10,5),(15,10)) and pr(260-300+laisser(.75,.5,20,2)[0],32) and .8*90==72 and 111-72==39 and 130-19==111 and .2*95==19)
print(ok,'bons,',ko,'ecart')
