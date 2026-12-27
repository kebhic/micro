# Chapitre 5 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np, itertools as it
from math import sqrt
from scipy.optimize import minimize_scalar,linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
def c(n,x,y,t=.0051): v((n,x,y),bool(np.all(abs(np.asarray(x,float)-np.asarray(y,float))<=t)))
P=lambda a,b,D=10:D*sqrt(a*b)
tr=lambda r,D=10:D*(s:=sqrt((r-1)/r))/(1+s)
rng=np.random.default_rng(5)
# 5.1 ecarts, regrets, borne
p=np.array([.5,.5]); f=np.array([[4.5,4.5]]*2+[[5.5,5.5]]*2); w=np.array([[10,0],[10,0],[0,10],[0,10]])
c('ecarts',abs((f-w)@p).sum(),2); reg=lambda f,w,p:np.maximum(0,w@p-2*np.sqrt(f[:,0]*f[:,1]*p[0]*p[1])); c('regrets',reg(f,w,p),[.5,.5,0,0]); c('mauvais prix',abs((f-w)@[1,0]).sum(),22)
for r,a,b in((2,.86,10),(10,.13,2),(100,.0125,.2)): c('borne',[5-tr(r),20/r],[a,b],.0051 if r<100 else .0001); v('rapport',11<=20/r/(5-tr(r))<=16.05)
c('mille',60/1000,.06); c('muet',2000/101,19.8,.01); c('4 biens',200/1e4,.02); c('gros',[1020/1000,40/1049],[1.02,.038],.0002); c('600',24/600,.04,1e-9)
for x,y in((.301,5-tr(2)),(1,5-tr(10)),(2,5-tr(100)),(3,5-tr(1000))): c('fig borne',np.log10(y),{.301:-.0665,1:-.8805,2:-1.9009,3:-2.9030}[x],.0005)
# th. d'Anderson sur accords du coeur tires au hasard (N=5, utilite racine)
for _ in range(150):
    N=int(rng.integers(2,7)); W=rng.uniform(0,10,(N,2)); G=np.array(list(it.product([0,1],repeat=N)))[1:]; F=np.sqrt((G@W[:,0])*(G@W[:,1]))
    s=linprog(rng.normal(size=N),A_ub=-G[:-1],b_ub=-F[:-1],A_eq=[[1.]*N],b_eq=[F[-1]]); X,Y=W.sum(0); q=np.array([Y,X])/(X+Y); fa=np.outer(s.x/F[-1],[X,Y]); M=np.sort(W,0)[-2:].sum(0).max()
    v('Anderson',abs((fa-W)@q).sum()<=2*M and reg(fa,W,q).sum()<=M)
# 5.2-5.3 masses
c('couper',[.25*6+.25*4+.5*5],[5]); v('couper bloque',4+5<P(1,1))
q=4/6; c('six',[10*q,10*q/2/q,10*q/2,sqrt(5*10/3),5/q,5,sqrt(37.5)],[6.67,5,3.33,4.08,7.5,5,6.12]); c('six F',[5*sqrt(4/6),5*sqrt(6/4),P(.6,.4),.6*4.0825+.4*6.1237],[4.08,6.12,4.90,4.90])
m=np.array([8.75,8,27.5]); c('trois sortes',m/2/sqrt(1.75),[3.31,3.02,10.39]); c('ts total',[.2*5+3,4+3,m@[.2,.5,.3],1.75*4+7],[4,7,14,14])
c('3/2',[24.5,P(3,2)],[24.5,24.495],.0005); v('3/2 non',3*4.5+2*5.5>=P(3,2)); c('4/3',[4*4.5+3*5.5,P(4,3)],[34.5,34.64]); c('seuil',[4.5/5.5,(4.5/5.5)**2],[.818,.669],.0006)
c('travers',[2.5+1.75+.75,sqrt(21)],[5,4.58]); c('12-8',[12/20,.4*20],[.6,8]); c('quart',[5*sqrt(3),5/sqrt(3)],[8.66,2.89]); c('6-14',6/20,.3)
# 5.4 tailles
for a,b,x,y in((.0051,.0049,.04998,.04999),(.26,.25,2.549,2.5495),(.5,.49,4.949,4.9497),(.0505,.0495,.49990,.49997)): c('taille',[4.9*a+5.1*b,P(a,b)],[x,y],.00006); v('bloque',4.9*a+5.1*b<P(a,b))
c('theta',[.2*.25+.75,.5*.2+.8,.2*.25],[.8,.9,.05],1e-9)
# 5.5 geants : enumeration
def geants(g,k,D=10):
    r=g*k; lo=0; hi=D
    for j in range(g+1):
        for b in range(r+1):
            d=b-j*k; s=P(j*k,b,D)-D*j*k
            if d>0: lo=max(lo,s/d)
            if d<0: hi=min(hi,s/d)
    return lo,hi
for g,k,x in((1,100,(0,5.01)),(1,10,(0,5.13)),(1,4,(0,5.36)),(2,50,(4.98,5.01)),(2,1,(4.14,5.86)),(2,5,(4.77,5.13)),(2,2,(4.49,5.36)),(3,2,(4.72,5.23)),(100,1,(4.99,5.01))): c(('geants',g,k),geants(g,k),x)
c('mille petits',geants(2,500),(4.998,5.001),.0006)
for k in(1,3,7,20): c('formule deux',geants(2,k),(10/(1+sqrt(1+1/k)),10/(1+sqrt(1-.5/k))),1e-9); c('formule un',geants(1,k)[1],10/(1+sqrt(1-1/k)),1e-9)
# moyenne des petits, sans egalite de traitement (k=1 et 2) : bornes par programmation lineaire
for k in(1,2,3):
    r=2*k; G=np.array(list(it.product([0,1],repeat=2+r)))[1:]; F=10*np.sqrt(k*G[:,:2].sum(1)*G[:,2:].sum(1)); cc=np.r_[0,0,np.ones(r)/r]
    B=[linprog(s*cc,A_ub=-G[:-1],b_ub=-F[:-1],A_eq=[[1.]*(2+r)],b_eq=[F[-1]]).fun*s for s in(1,-1)]; c('moyenne',B,(10/(1+sqrt(1+1/k)),10/(1+sqrt(1-.5/k))),1e-6)
for r in(3,6): c('un petit',10*r-P(r,r-1),10/(1+sqrt(1-1/r)),1e-9)
c('genereux',[100-52,P(10,9),48+9*5.2],[48,94.87,94.8]); c('entente',[50*(10-geants(2,50)[1]),50*(10-geants(2,50)[0])],[249.4,251.2],.06)
# 5.6 mentir
vv=lambda h,r:(100-h*h)/4*10*r/(10*r-h)
c('cacher 2',[20/18,8*20/18,4*10/9,sqrt(6*40/9),1000/998],[1.11,8.89,4.44,5.16,1.002]); c('3%',(sqrt(6*40/9)/5-1)*100,3.3,.05)
for r,h,u,g in((2,2.68,5.18,3.5),(3,1.72,5.07,1.5),(10,.50,5.0063,.13),(100,.05,5.00006,.00125)):
    o=minimize_scalar(lambda h:-vv(h,r),bounds=(0,9.99),method='bounded',options=dict(xatol=1e-10)); U=sqrt(-o.fun); c(('mentir',r),[o.x,U],[h,u]); c('gain',100*(U/5-1),g,.05 if r<10 else .005 if r==10 else 1e-5)
    s=sqrt(r*r-1); c('formules',[o.x,-o.fun,-o.fun-25],[10/(r+s),50*r/(r+s),25/(r+s)**2],1e-5); v('borne',U-5<=2.5/r**2)
h=10/(2+sqrt(3)); q=20/(20-h); c('voisin',[20-h,q,10*q,5*q,sqrt(25*q),5/q,sqrt(25/q)],[17.32,1.155,11.55,5.77,5.37,4.33,4.65])
# synthese
D=12; c('palm',[tr(100,D),D-tr(100,D),geants(1,100,D)[1],*geants(2,50,D)],[5.98,6.02,6.02,5.97,6.02]); c('palm5',[1200-700,12*sqrt(9900),693,12*sqrt(9900)-693],[500,1193.98,693,500.98])
# recensement
R=[88914,78266,128864,239844,181267,142980,88130,14294,4063,1242,55935]; T=1023799; v('total',sum(R)==T); c('RGA',100*np.array([R[0]+R[1],R[2],R[3],R[4],R[5],R[6],R[7],R[8]+R[9],R[10]])/T,[16.3,12.6,23.4,17.7,14.0,8.6,1.4,.5,5.5],.051); v('moitie',sum(R[:4])/T>.5); c('cereales',588621/T*100,57.49)
U3=sqrt(120); w3=[(8,0),(0,8),(4,2)]; c('trois diff',[U3,sqrt(8),U3-8,(10*4+12*2)/2/U3],[10.95,2.83,2.95,2.92])
G=np.array(list(it.product([0,1],repeat=3)))[1:]; W=np.array(w3); F=np.sqrt((G@W[:,0])*(G@W[:,1])); B=[linprog(s*np.array([0,0,1.]),A_ub=-G[:-1],b_ub=-F[:-1],A_eq=[[1.]*3],b_eq=[F[-1]]).fun*s for s in(1,-1)]; c('Celia',B,[2.83,2.95])
c('melee',[.5*15+.5*20*.25,.5*15+.5*20*.75],[10,15])
print(ok,'bons',ko,'ecarts')
