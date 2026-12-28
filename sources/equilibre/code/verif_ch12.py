"""Contrôles des nombres et des énoncés du chapitre 12 « Des générations »."""
import numpy as np
from math import sqrt,log,pi
bons=ecarts=0
def v(nom,a,b,d=2):
    global bons,ecarts
    if abs(a-b)<=.5*10**-d*1.001: bons+=1
    else: ecarts+=1; print("ÉCART",nom,a,b)
def vrai(nom,c):
    global bons,ecarts
    if c: bons+=1
    else: ecarts+=1; print("FAUX",nom)
rng=np.random.default_rng(12)
v("r",100*(1/3-1),-67,0);v("miroir",4*1.5,6,9);v("don",log(3),1.10);v("don2",2*log(2),1.39);v("sqrt3",sqrt(3),1.73);v("15%",100*(2/sqrt(3)-1),15,0)
for t in range(5): v("note",8*3**t-6*3**t,2*3**t,9)
# critère : simulation contre formule, récoltes au hasard ; et plus grand don
def survie(ys,os,e,T):
    for t in range(T):
        if e>=ys[t]: return t
        e=os[t+1]*e/(ys[t]-e)
    return T
for _ in range(400):
    T=50;ys=rng.uniform(.5,3,T+1);os=rng.uniform(.5,3,T+2);p=np.cumprod(np.r_[1,ys/os[1:]])[:T+1]
    z=1/(e0:=rng.uniform(.01,1.5))-np.cumsum(1/(os[1:T+1]*p[1:T+1]))
    vrai("critère",survie(ys,os,e0,T)==(np.argmax(z<=0) if (z<=0).any() else T) or abs(z).min()<1e-9)
for y,o in ((3,1),(2,1),(4,2),(6,2),(5,1)):
    S=sum(1/(o*(y/o)**t) for t in range(1,400));v("don max",1/S,y-o,9)
    vrai("tient",survie([y]*61,[o]*62,(y-o)*.9999,60)==60);vrai("casse",survie([y]*61,[o]*62,(y-o)*1.01,60)<60)
v("S t2",pi**2/6-1,.645,3);v("S t3",1.2020569-1,.20);v("don t3",1/(1.2020569-1),4.95)
for t,r1,r2 in ((0,-50,-75),(1,-33,-56),(2,-25,-44)): v("taux",100*((t+1)/(t+2)-1),r1,0);v("taux2",100*(((t+1)/(t+2))**2-1),r2,0)
# retour : (2,5;1,5) améliorable, (1,5;2,5) non
v("retour",2.5/1.5,1.67);v("retour2",2.5*1.5,3.75,9)
vrai("vers (2,2)",survie([2.5]*61,[1.5]*62,.5,60)==60);vrai("(1,5;2,5)",all(survie([1.5]*300,[2.5]*301,e,299)<299 for e in (.001,.01,.1)))
# papier
f=lambda v_,y=3,o=1:o*v_/(y-2*v_)
c=[.9]
for x in (.75,.5,.25,.1,.036,.012): c.append(f(c[-1]));v("papier",c[-1],x,3)
for t in range(6): v("formule",c[t],9/(9+3**t),9)
for d,L in ((.99,(.971,.917,.786,.55,.289,.12,.043,.015)),(1.01,(1.031,1.098,1.365))):
    x=d
    for l in L: x=f(x);v("chemins",x,l,3)
v("1,1a",f(1.1),1.375,3);v("1,1b",f(f(1.1)),5.5,1)
for _ in range(200):
    y,o=rng.uniform(.5,5,2)
    vs=(y-o)/2; v0=rng.uniform(.05,.95)*y; x=v0;n=0
    while 0<x<y/2 and n<4000 and x>1e-9: x=f(x,y,o);n+=1
    # meurt vers 0 seulement si y>o et v0<=v*
    vrai("thm papier",(x<=1e-9 and x>0)==(y>o and v0<vs) or abs(v0-vs)<1e-6)
    if y>o and v0<vs:   # prix p_t v_t constant, choix optimal
        v1=f(v0,y,o); vrai("euler",abs((o+v1)/(y-v0)-v1/v0)<1e-9)
# verger
for fr,q,r in ((.1,1.04,9.6),(.01,1.005,1.0),(.5,1.15,43)):
    b=[2,-(2-2*fr),-3*fr];Q=max(np.roots(b));v("verger",Q,q,3 if fr==.01 else 2);v("taux v",100*fr/Q,r,1 if fr<.5 else 0);vrai("foc",abs(Q/(3-Q)-(Q+fr)/(1+fr+Q))<1e-9)
Q=max(np.roots([2,-1.8,-.3]));v("mange",3-Q,1.96);v("mange2",1.1+Q,2.14)
# caisse
v("demi",2.5*1.25,3.13,2) if False else vrai("demi",abs(2.5*1.25-3.125)<1e-12);v("tiers",2*4/3,2.67)
v("piège",sqrt(6),2.45);v("piège2",sqrt(5.25),2.29);v("6%",100*(1-sqrt(5.25/6)),6,0);vrai("r>n",3.5/1.5>1)
for _ in range(100):
    y,o,g=rng.uniform(.5,3,3);h=1e-6;vrai("signe",(log(y-h)+log(o+g*h)>log(y)+log(o))==(g>o/y) or abs(g-o/y)<1e-4)
v("91",5*18.25,91,0);v("40",2.2*18.25,40,0);v("4,4",80/18.25,4.4,1);v("9,6",100/10.43325,9.6,1);v("3,9",100/25.7,3.9,1)
# exercices
v("3",100*(2/3-1),-33,0);v("4a",4*121,484,9);v("4b",4*sum(3.**-t for t in range(5)),5.98);v("5",100*(3/sqrt(5)-1),34,0);v("9",1/9.58,.10)
e=1
for x in (.5,.2,.071,.024): e=e/(3-e);v("11",e,x,3)
v("12",f(1,5,1),.33);v("12b",f(f(1,5,1),5,1),.08)
for t,x in enumerate((-17,-33,-50,-60,-64)): v("15",100*(c[t+1]/c[t]-1),x,0)
m=1.9/2.1;v("17",m,.905,3);v("17b",3-m,2.10);v("17c",1+m,1.90);v("17d",(3-m)*(1+m),3.99);v("20",1.02**30,1.81);v("20b",1.03**30,2.43)
v("21",2*18.25,36.5,9);v("21b",42/18*18.25,42.6,1);v("21c",100*(42/36-1),17,0);v("22",60/2.2,27.3,1);v("30",3*18.25,55,0)
g=lambda t,G:sqrt((10-t)*(2+G*t))
v("24.1",sqrt(20),4.47);v("24.2",g(2,1.5),6.32);v("24.2b",100*(g(2,1.5)/sqrt(20)-1),41,0);v("24.3",g(13/3,1.5),6.94);v("24.4",g(13/3,.5),4.86);v("24.4b",g(3,.5),4.95);v("24.6",14/2/sqrt(1.2),6.39)
for G in (.3,.5,1.2,1.5): v("max",max(g(t,G) for t in np.linspace(0,9.99,20001)),(10*G+2)/2/sqrt(G),5)
u=1+3**10*(1/(1-1.69e-5)-1);vrai("32",1/u>.5);vrai("32b",1/(1+3**10*(1/(1-2e-5)-1))<.5)
print(bons,"bons",ecarts,"écarts")
