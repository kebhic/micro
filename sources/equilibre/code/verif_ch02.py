# Chapitre 2 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np, itertools as it
from math import log,exp,sqrt
from scipy.optimize import brentq,fsolve
rng=np.random.default_rng(2); ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
def c(n,x,y,t=.0051): v((n,x,y),bool(np.all(abs(np.asarray(x,float)-np.asarray(y,float))<=t)))
g=lambda a,z,x:a*log(z[0]/x[0])+(1-a)*log(z[1]/x[1]); L,H=.25,.75
c('10;5.5',[g(L,(10,5.5),(6,6)),g(H,(10,5.5),(6,6))],[.06,.36]); c('9;5',g(L,(9,5),(6,6)),-.04)
v('9;6',g(L,(9,6),(6,6))>0 and g(H,(9,6),(6,6))>0); v('9;5.01',g(L,(9,5.01),(6,6))<0 and g(H,(6,6),(9,5.01))<0)
c('seuil',[9.6**2,1.1*9.6**2],[92.16,101.4],.03); c('reste',2*sqrt(100/1.1),19.07); c('reste2',20-2*sqrt(100/1.1),.93)
def tientC(x,p,m,a1=L,a2=H,n=20001):    # couple : aucun panier du budget ne plait aux deux
    z=np.linspace(1e-6,m/p-1e-6,n); y=m-p*z
    f=lambda a:a*np.log(z/x[0])+(1-a)*np.log(y/x[1]); return not ((f(a1)>1e-9)&(f(a2)>1e-9)).any()
for x,b in((12,1),(6,1),(18,1),(4,0),(19,0),(5.9,0)): v(('parts',x),tientC((x,24-x),1,24)==bool(b))
def bornes(f,lo,hi,n=2000):
    P=np.linspace(lo,hi,n); G=[p for p in P if f(p)]; return G[0],G[-1]
c('prix couple',bornes(lambda p:12-6/p>0 and tientC((12-6/p,6),p,12*p),.51,3),[2/3,2],.003)
c('ex5',[t for t in bornes(lambda x:tientC((x,60-2*x),2,60,1/3,1/2),1,29)],[10,15],.03)
c('ex6',bornes(lambda p:12-12/p>0 and tientC((12-12/p,12),p,12*p),1.01,6),[4/3,4],.006)
c('ex7',bornes(lambda p:tientC((10,10),p,10*p+10),.1,5),[1/3,3],.004)
c('ex18',bornes(lambda p:12-6/p>0 and tientC((12-6/p,6),p,12*p,.2,.6),.51,3),[.625,1.25],.003)
c('ex25',bornes(lambda x:tientC((x,50-x),1,50,.2,.6),1,49),[10,30],.04); c('ex26',bornes(lambda p:12-3/p>0 and tientC((12-3/p,3),p,12*p),.26,2),[1/3,1],.003)
def ex8(p):                              # l'une racines, l'autre le ble seul
    x=10-10/(p*(1+p)); y=10*p-p*x
    if x<=0: return False
    z=np.linspace(0,10,20001); u=np.sqrt(z)+np.sqrt(np.maximum(10*p-p*z,0)); return not ((u>sqrt(x)+sqrt(y)+1e-9)&(z>x+1e-9)).any()
v('ex8',all(ex8(p) for p in(1,1.5,4,20)) and not any(ex8(p) for p in(.7,.9,.98)))
W=np.array([[2,1,1],[1,2,1],[1,1,2]])/4; D=lambda z,x,W=W:W@np.log(np.array(z,float)/np.array(x,float)); voix=lambda z,x:int((D(z,x)>1e-12).sum())
A,B,C=(12,8,4),(8,4,12),(4,12,8)
v('cycle',list(D(A,B)>1e-12)==[1,1,0] and list(D(B,C)>1e-12)==[1,0,1] and list(D(C,A)>1e-12)==[0,1,1])
for _ in range(200):
    a,b,d=sorted(rng.uniform(.1,9,3))[::-1]; X,Y,Z=(a,b,d),(b,d,a),(d,a,b); v('rond',list(D(X,Y)>0)==[1,1,0] and list(D(Y,Z)>0)==[1,0,1] and list(D(Z,X)>0)==[0,1,1])
c('milieu',D((9,9,6),(8,8,8))[:2],[.016,.016],.0006); c('morceaux',[.75*log(9/8),.25*log(6/8)],[.088,-.072],.0006)
c('ex12',D((10,7,7),(9,9,6))[[0,2]],[.028,.041],.0006); c('ex10',D((10,7,7),(12,6,6))[1:],[.07,.07]); v('ex16',voix((1,1,1),(1,1,1))==0)
G=np.array([(i,j,48-i-j) for i in range(1,47) for j in range(1,48-i)])/2.
def nt(G,W,k): U=np.log(G)@W.T; return sum(not ((U-U[i]>1e-12).sum(1)>=k).any() for i in range(len(G)))
v('1081',(len(G),nt(G,W,2),nt(G,W,3))==(1081,0,121) and (G>=6).all(1).sum()==91); G1=G[(G%1==0).all(1)]; v('253',(len(G1),nt(G1,W,3),(G1>=6).all(1).sum())==(253,40,28))
def gagne(W,s,k,n=100000): z=rng.dirichlet([1]*3,n); return ((np.log(z/np.array(s))@np.array(W).T>1e-12).sum(1)>=k).any()
v('ex11',not gagne([[.5,.25,.25],[.25,.25,.5],[.375,.25,.375]],(.375,.25,.375),2)); v('ex28',not gagne([[.6,.2,.2],[.2,.6,.2],[.4,.4,.2]],(.4,.4,.2),2))
v('unanime',not gagne(W,(1/3,)*3,3) and not gagne(W,(.5,.25,.25),3) and gagne(W,(.6,.2,.2),3)); c('ex16b',[1.25*.25/.25,.5/.6],[1.25,.83])
for a in range(20):                      # triangle quelconque : aucun gagnant
    V=rng.dirichlet([2]*3,3)
    if abs(np.linalg.det(V))>.02: s=rng.dirichlet([1]*3); v('triangle',gagne(V,s,2,200000) )
q=lambda x:1+np.roll(np.array(x,float),-1); P=lambda z,x:q(x)@(np.array(z,float)-np.array(x,float))>1e-12
E=np.eye(3); v('ronde',P(E[1],E[2]) and P(E[0],E[1]) and P(E[2],E[0]) and not P(E[2],E[1]))
def ach(p,m): return fsolve(lambda w:np.append(q(w[:3])-w[3]*p,p@w[:3]-m),[m/9]*3+[m/27],xtol=1e-13)[:3]
p=np.array([2.,3,1]); O=np.diag([27.,57,87]); X=np.array([ach(p,p@o) for o in O]); c('trois',X,[[4.45,9.91,15.36],[15.09,31.18,47.27],[7.45,15.91,24.36]]); c('tot',X.sum(0),[27,57,87],1e-6)
def S(p,m,h=1e-4):
    x=ach(p,m); J=np.array([(ach(p+h*e,m)-ach(p-h*e,m))/(2*h) for e in E]).T; return J+np.outer((ach(p,m+h)-ach(p,m-h))/(2*h),x)
c('slutsky',3*S(np.ones(3),27.),[[-10,-10,20],[20,-10,-10],[-10,20,-10]],1e-3)
Z=rng.dirichlet([.6]*3,60000)*27         # p=1, m=27 : seul (9,9,9) tient, coins compris
def tq(x,p,m): return (q(x)/p).max()*m<=q(x)@x+1e-9
v('9,9,9',tq((9,9,9),np.ones(3),27)); bords=[np.insert([t,27-t],i,0) for t in np.linspace(0,27,271) for i in range(3)]; v('coins',not any(tq(x,np.ones(3),27) for x in bords)); v('interieur',not any(tq(x,np.ones(3),27) for x in Z if abs(x-9).max()>.01))
x,y=(1,40,.5),(.9,41,1.5); c('ex19',[q(x)@x,q(x)@y,q(y)@y,q(y)@x],[102,101.4,143.15,142.95],1e-9); c('ex19q',[q(x),q(y)],[[41,1.5,2],[42,2.5,1.9]],1e-9)
c('ex29',[q((1,1,0))@(1,1,0),q((1,1,0))@(1,0,1),q((1,1,0))@(0,1,1)],[3,4,3],0)
def tL(x,p,m,k,n=40001):                 # pertes comptees k fois
    z=np.linspace(1e-6,m/p-1e-6,n); d=[z/x[0]-1,(m-p*z)/x[1]-1]; return not (sum(np.where(e>0,e,k*e) for e in d)>1e-9).any()
c('attache',bornes(lambda x:tL((x,12-x),1,12,2),.5,11.5),[4,8],.012); c('prix coin',bornes(lambda p:tL((6,6),p,6*p+6,2),.2,3),[.5,2],.003); c('c=1',bornes(lambda x:tL((x,12-x),1,12,1,4001),5.9,6.1,201),[6,6],.01)
v('immobile',tL((4,8),1,12,2) and tL((8,4),1,12,2)); v('ex31',not any(tL((3,9),p,3*p+9,2) and tL((9,3),p,9*p+3,2) for p in np.linspace(.2,4,200)))
c('ex22',bornes(lambda x:tL((x,(30-x)/2),.5,15,2),1,29),[10,20],.03); c('ex22b',bornes(lambda x:tL((x,(30-x)/2),.5,15,1.5),1,29),[12,18],.03); c('ex30',bornes(lambda x:tL((x,1-x),1,1,3),.05,.95),[.25,.75],.001)
c('fumee',[4*6.3,log(6*3.7/25),log(6*3.7/25)+.2],[25.2,-.12,.08]); c('ex23',[25/4-5,25/(6*exp(.2)),5-25/(6*exp(.2))],[1.25,3.41,1.59])
c('ex14',[min(1.5+.25,2),min(1.9+.25,2)],[1.75,2],0); v('ex21',np.dot((6,6),(11,0))==66 and 12*1==12)
M=lambda a,b:brentq(lambda p:12*a+b*(4+8/p)+6/p-16,.1,50)
c('ex24',[M(.25,1/3),M(.75,2/3),M(.5,1/3),M(.5,2/3),M(.5,.5),M(1/3,.5)],[26/35,34/13,1,17/11,1.25,1],1e-9); c('arr',[26/35,34/13,17/11],[.74,2.62,1.55])
v('ex24 paniers',tL((4,8),1,12,2) and tL((6,6),1,12,2) and tientC((6,6),1,12) and tientC((4,8),1,12))
print(ok,'bons',ko,'ecarts')
