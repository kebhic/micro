"""Contrôles des nombres et des énoncés du chapitre 11 « Quand il manque des titres »."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
bons=ecarts=0
def v(nom,a,b,d=2):
    """a calculé, b imprimé avec d décimales"""
    global bons,ecarts
    if abs(a-b)<=.5*10**-d*1.001: bons+=1
    else: ecarts+=1; print("ÉCART",nom,a,b)
def vrai(nom,c):
    global bons,ecarts
    if c: bons+=1
    else: ecarts+=1; print("FAUX",nom)
sg=lambda w,a=.75,b=.25:a*w+b*(1-w)
pr=lambda w,a=.75,b=.25:sg(w,a,b)/(1-sg(w,a,b))
def V(w,a,b,pi=(.5,.5)):
    w=np.asarray(w,float);pi=np.asarray(pi);s=sg(w,a,b)
    return pi@(np.log(w)-a*np.log(s)-(1-a)*np.log(1-s)),pi@(np.log(1-w)-b*np.log(s)-(1-b)*np.log(1-s))
rng=np.random.default_rng(1)
# prix d'un partage : marchés vérifiés, utilité à constante près
for _ in range(100):
    a,b,w=rng.uniform(.05,.95,3);X,Y=rng.uniform(1,9,2);s=sg(w,a,b);p=s/(1-s)*Y/X;M=p*X+Y
    xA,yA=a*w*M/p,(1-a)*w*M; vrai("marché",abs(xA+b*(1-w)*M/p-X)<1e-9 and abs(yA+(1-b)*(1-w)*M-Y)<1e-9)
    vrai("parts",abs(xA/X-a*w/s)<1e-12 and abs(yA/Y-(1-a)*w/(1-s))<1e-12)
v("p1",pr(.75),1.67);v("p2",pr(.25),.6,1);v("k 1,1",2.1/.1,21,0);v("k 1,01",2.01/.01,201,0);v("gain",21*(1-1/1.1),1.909,3);v("bien assuré",pr(.5),1,9)
v("A blé assuré",.75*.5/.5*4,3,9)
for K,p,w1,w2 in((0,1.667,75,25),(10,1.154,57.1,42.9),(100,1.019,51,49)):
    v("pK",(5+K)/(3+K),p,3);v("w1",100*(.5+1/(4+K)),w1,1);v("w2",100*(.5-1/(4+K)),w2,1)
for K in rng.uniform(0,500,60):
    w=.5+1/(4+K);p=(5+K)/(3+K);u=(p-1)/(p+1)
    vrai("équilibre K",abs(pr(w)-p)<1e-10 and abs(pr(1-w)-1/p)<1e-10 and abs(.75-K*u/4-w)<1e-10)
    q=1/p; vrai("état 2",abs(.25+K*(1-q)/(1+q)/4-(1-w))<1e-10)
    k=np.linspace(-K,K,801);vrai("à la limite",np.argmax(np.log(3-k*u)+np.log(1+k*u))==800)
def proche(eps):
    e=np.array([[[3,3],[1,1+eps]],[[1,1],[3,3]]],float);T=e.sum(0);s=np.array([[.75,.25],[.25,.75]])
    P=lambda al:.5*(al*s[0]+(1-al)*s[1])/T
    al=brentq(lambda al:(P(al)*e[0]).sum()-al,.05,.95,xtol=1e-15);Q=P(al)
    th=np.linalg.solve(Q,al*.5-(Q*e[0]).sum(1));return Q[:,0]/Q[:,1],th
for eps,p1,p2,t,d in((.4,1.034,1.138,38.5,1),(.1,1.009,1.034,158,0),(.01,1.001,1.003,1598,0)):
    p,th=proche(eps);v("eps p1",p[0],p1,3);v("eps p2",p[1],p2,3);v("eps titres",th[0],t,d)
v("litres promis",-proche(.01)[1][1],1602,0)
# exemple central de 11.6
W=np.array([.9,.3]);a,b=.9,.1
for x,y in((.5*100/90,.56),(.5*100/30,1.67),(.5*(700/18)/10,1.94),(.5*(700/18)/70,.28),(50/90+50/30,2.22),((700/18)*.5*(1/10+1/70),2.22)): v("valeurs",x,y)
v("cB",50*(1/90+1/30)/(.5*(1/10+1/70)),38.9,1)
A0,B0=V(W,a,b);cB=700/18
rA=lambda t:100*(1-np.exp(A0-V(W+t,a,b)[0]));rB=lambda t:cB*(1-np.exp(B0-V(W+t,a,b)[1]))
m=minimize_scalar(lambda t:-rA(t)-rB(t),bounds=(-.1,.05),method="bounded",options=dict(xatol=1e-12)).x
v("t",100*m,-1.4,1);v("A demande",-rA(m),1.45);v("B donne",rB(m),1.64);v("libéré",rA(m)+rB(m),.19);v("en %",100*(rA(m)+rB(m))/(100+cB),.14);v("au marché",-m*100*20/9,3.1,1)
for w,p,z in((.9,4.56,8.8),(.9+m,4.23,10.0)): v("p",pr(w,a,b),p);v("z",100*(a*w/sg(w,a,b)-w),z,1)
for w,p,z in((.3,.515,49.4),(.3+m,.490,49.7)): v("p",pr(w,a,b),p,3);v("z",100*(a*w/sg(w,a,b)-w),z,1)
comp=lambda x:100*(1-np.exp(A0-V([x,x],a,b)[0]))+cB*(1-np.exp(B0-V([x,x],a,b)[1]))
x=minimize_scalar(lambda x:-comp(x),bounds=(.1,.95),method="bounded").x
v("part",100*x,72,0);v("complet",comp(x),13.7,1);v("%",100*comp(x)/(100+cB),9.8,1);v("rapport",comp(x)/(rA(m)+rB(m)),70,-1);v("total",100+cB,138.9,1)
# théorème et proposition : dérivées numériques, signe, exceptions
k=lambda w,a,b:w*(1-w)/sg(w,a,b)/(1-sg(w,a,b))
for _ in range(400):
    a_,b_=rng.uniform(.05,.95,2);w=rng.uniform(.05,.95,2);q=rng.uniform(.1,.9);pi=np.array([q,1-q])
    al,be=(pi/w).sum(),(pi/(1-w)).sum();muA=al;muB=be
    h=1e-6;P=V(w+h,a_,b_,pi);N=V(w-h,a_,b_,pi);num=(P[0]-N[0])/2/h/muA+(P[1]-N[1])/2/h/muB
    g=al/(1-w)-be/w;D=(a_-b_)**2/al/be*pi[0]*g[0]*(k(w[0],a_,b_)-k(w[1],a_,b_))
    vrai("D",abs(num-D)<1e-6*(1+abs(D)))
    c=k(w[0],a_,b_);d=a_-b_   # racines de w(1-w)=c s(1-s)
    r=np.roots([-1+c*d*d,1-c*d*(1-2*b_),-c*b_*(1-b_)]);vrai("racines",len(r)<=2 and min(abs(r-w[0]))<1e-6)
    s_=1-a_;vrai("exceptions",abs(k(w[0],a_,s_)-k(1-w[0],a_,s_))<1e-12)
    i=np.argmax(w);D2=(a_-s_)**2*pi[0]*g[0]*(k(w[0],a_,s_)-k(w[1],a_,s_));vrai("signe",(D2>0)==(abs(w[i]-.5)<abs(w[1-i]-.5)) or abs(D2)<1e-12)
v("k9",k(.9,.9,.1),.61);v("k3",k(.3,.9,.1),.936,3);v("k6",k(.6,.9,.1),.985,3)
# prix et achats : la formule D = - somme m z dp, sur l'exemple
mA=np.array([50/90,50/30]);mB=np.array([.5*cB/10,.5*cB/70]);h=1e-6
def etat(w): s=sg(w,a,b);p=s/(1-s);return p,a*w/s,(1-a)*w/(1-s)
D=0
for i in(0,1):
    p,xa,ya=etat(W[i]);dp=(etat(W[i]+h)[0]-etat(W[i]-h)[0])/2/h;z=(xa-W[i])*100
    D-=(mA[i]-mB[i])*z*dp*.01/(p+1)   # un panier vaut p+1 litres
v("D par les prix",D,-.29);v("terme1",.5/.1476*(.9*cB-10),84.7,1);v("terme2",.5/.2244*(.3*cB-70),-130.0,1);v("D",.64*(.5/.1476*(.9*cB-10)+.5/.2244*(.3*cB-70))*.01,-.29)
v("route",np.sqrt(.75),.866,3);v("perte",100*(1-np.sqrt(.75)),13,0)
# un centième de litre
a,b=.9,.1;G=[0,0]
for i,(x,la,ga,lb,pb) in enumerate(((.088,.10,.009,.35,.031),(.494,1.10,.54,.18,.09))):
    p,xa,_=etat(W[i]);z=(xa-W[i])*100*.01;ua=mA[i]/(p+1);ub=mB[i]/(p+1);G[0]+=z*ua;G[1]+=z*ub
    v("litres",z,x,3);v("lA",ua,la);v("lB",ub,lb);v("gA",z*ua,ga,3 if i==0 else 2);v("pB",z*ub,pb,3 if i==0 else 2)
v("A gagne",G[0],.55);v("B perd",G[1],.12);v("net",G[0]-G[1],.43)
v("fabriquer",np.linalg.solve([[2,1],[.5,1]],[1,0])[0],2/3,9)
# exercices
v("1a",16/3,5.33);v("3",np.linalg.solve([[2,1],[1,1]],[-1,1])[1],3,9);v("6x",.6*.5/.4,.75);v("6y",.4*.5/.6,.333,3);v("8",pr(.75),1.67);v("10a",pr(.75,.6,.4),1.22);v("10b",pr(.25,.6,.4),.82)
v("12a",9/7,1.29);v("12b",7/9,.78);v("13",(1.1*3-5)/(1-1.1),17,6);v("15a",2.75/1.5,1.83);v("15b",1.75/2.5,.7,9);v("22",np.sqrt(.96),.98);v("22r",(1-np.sqrt(.75))/(1-np.sqrt(.96)),6.63)
p1=2.75/1.5;v("15 marché",.75*(3*p1+3)+.25*(p1+2)-4*p1,0,9)
P=np.array([.2,.05,.05,.7]);y=np.array([4,4,10,10.]);d=np.array([1,0,1,0]);eu=lambda t,q:P@np.log(y+t*(d-q))
v("24.1",10**.75*4**.25,7.95);v("24.2",8.5-10**.75*4**.25,.55);t=minimize_scalar(lambda t:-eu(t,.25),bounds=(0,12),method="bounded",options=dict(xatol=1e-12)).x
v("24.3",t,4.21);v("24.3b",np.exp(eu(t,.25)),8.25);v("24.3c",np.exp(eu(t,.25))-np.exp(eu(0,0)),.30);t=4.21
v("g",.15/(4+.75*t)+.0375/(10+.75*t),.0238,4);v("d",.0125/(4-.25*t)+.175/(10-.25*t),.0238,4);v("24.4",4-.25*t,2.95);v("24.5",.055/.1375,.4,9);v("24.6",.25/.46,.54);vrai("aucun achat",eu(1e-3,.25/.46)<eu(0,0))
for q,n in zip(np.arange(.2,.401,.02),(6.599,5.532,4.621,3.83,3.13,2.502,1.93,1.403,.91,.445,0)): v("fig",minimize_scalar(lambda t:-eu(t,q),bounds=(-3,12),method="bounded",options=dict(xatol=1e-12)).x,n,2)
v("25",pr(.25,.8,.2),.54);v("26",2.25/.25,9,9);v("27",55/53,1.04);v("30",1.2**.75*.4**.25,.91);v("31",.0625/.1375,.45)
print(bons,"bons",ecarts,"écarts")
