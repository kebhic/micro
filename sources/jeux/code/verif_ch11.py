"""Vérification des nombres du chapitre 11. Lancer : python3 code/verif_ch11.py"""
import numpy as np
from math import comb, log, exp, sqrt
from fractions import Fraction as F
ok=n_=0
def T(c,m=''):
    global ok,n_; n_+=1; ok+=bool(c)
    if not c: print('ECHEC',m)
def pr(a,b,m='',t=6e-4): T(abs(a-b)<=t,f'{m} {a} {b}')
rng=np.random.default_rng(3)
# choix stables : p résiste-t-il à beaucoup d'intrus ?
def stable(A,p,essais=400):
    n=len(p); Q=list(np.eye(n))+list(rng.dirichlet(np.ones(n),essais))
    for q in Q:
        if abs(q-p).max()<1e-6: continue
        a=(p-q)@A@p; b=(p-q)@A@q
        if a<-1e-9 or (abs(a)<=1e-9 and b<=1e-9): return False
    return True
def hd(V,C): return np.array([[(V-C)/2,V],[0,V/2]])
for V,C in ((4,6),(6,10),(2,8)): p=np.array([V/C,1-V/C]); T(stable(hd(V,C),p)); pr((hd(V,C)@p)[0],(hd(V,C)@p)[1])
pr((hd(4,6)@[2/3,1/3])[0],2/3); pr((hd(6,10)@[.6,.4])[0],1.2); T(stable(hd(6,4),np.array([1.,0])))
R=np.eye(2); T(stable(R,np.array([1.,0])) and stable(R,np.array([0,1.])) and not stable(R,np.array([.5,.5])))
def ppc(g): return np.array([[0,-1,g],[g,0,-1],[-1,g,0.]])
c3=np.ones(3)/3; T(not stable(ppc(1),c3)); T(stable(ppc(2),c3)); T(not stable(ppc(.5),c3))
B=np.array([[-1,4,1.5],[0,2,1],[(-1+0)/2,(4+2)/2,2]]); T(B[2,2]>B[0,2]>B[1,2])
for x in (.5,.9,1.1,2): T(stable(np.array([[2,1],[2,x]]),np.array([1.,0]))==(x<1),x)
for _ in range(200):          # deux choix : il y en a toujours un
    A=rng.uniform(-3,3,(2,2)); a=A[0,0]-A[1,0]; b=A[1,1]-A[0,1]
    c=[np.array([1.,0])]*int(a>0)+[np.array([0,1.])]*int(b>0) or [np.array([b/(a+b),a/(a+b)])]; T(all(stable(A,p,60) for p in c))
# voisinage d'un choix stable
for A,p in ((hd(4,6),np.array([2/3,1/3])),(ppc(2),c3)):
    for _ in range(300): x=p+.05*(rng.dirichlet(np.ones(len(p)))-p); T((p-x)@A@x>0)
# réplication
def rk(f,z,h,n):
    z=np.array(z,float); o=[z]
    for _ in range(n):
        a=f(z);b=f(z+h/2*a);c=f(z+h/2*b);d=f(z+h*c); z=z+h/6*(a+2*b+2*c+d); o.append(z)
    return np.array(o)
rep=lambda A:(lambda x:x*(A@x-x@A@x))
X=rk(rep(hd(4,6)),[.1,.9],.01,800)[:,0]
for t,v in ((1,.31),(2,.49),(5,.65)): pr(X[100*t],v,t=5.1e-3)
for x in (.1,.5,.9): pr(rep(hd(4,6))(np.array([x,1-x]))[0],x*(1-x)*(2-3*x))
for x,v in ((.1,.153),(.5,.125),(.9,-.063)): pr(x*(1-x)*(2-3*x),v)
S=np.array([[4,0],[3,3.]]); T(rk(rep(S),[.76,.24],.01,6000)[-1,0]>.99 and rk(rep(S),[.74,.26],.01,6000)[-1,0]<.01)
D=np.array([[3,0],[5,1.]]); Y=rk(rep(D),[.9,.1],.01,500); T(Y[-1,0]<9*exp(-5)<.0607)
g=[y@D@y for y in Y]; T(all(np.diff(g)<0)); pr(g[0],2.89)
W=np.array([[-1,4,4],[0,2,4],[0,0,0.]]); Z=rk(rep(W),[.2,.2,.6],.01,4000)[-1]; pr(Z[0],2/3,t=5e-3); T(Z[2]<1e-6)
for f,c0,c1 in ((1.2,.1,.2),(1.95,.9,.95),(1.8,.9,.8),(2.1,.9,1)): A=np.array([[3,0],[5-f,1-f]]); pr(rk(rep(A),[c0,1-c0],.01,30000)[-1,0],c1,f,5e-3)
for g_,s in ((2,1),(1,0),(.5,-1)):
    P=rk(rep(ppc(g_)),[.5,.3,.2],.005,4000).prod(1); T(np.all(s*np.diff(P)>-1e-15) if s else abs(P-P[0]).max()<1e-9); 
T(abs(rk(rep(ppc(2)),[.5,.3,.2],.005,20000)[-1]-1/3).max()<1e-3)
x=np.array([.5,.3,.2]); u=ppc(2)@x; T(np.allclose(u,[.1,.8,.1])); pr(x@u,.31); pr(u.sum()-3*x@u,.07)
# pénalty
f=lambda z:np.array([z[0]*(1-z[0])*(3-6*z[1]),z[1]*(1-z[1])*(6*z[0]-2)])
Z=rk(f,(.5,.5),.01,4*4590); K=Z[:,0]**2*(1-Z[:,0])**4*Z[:,1]**3*(1-Z[:,1])**3; T(abs(K-K[0]).max()<1e-10)
pr(Z[:,0].min(),(3-sqrt(5))/4); pr(Z[:,0].max(),.5); pr(Z[:,0].mean(),1/3,t=4e-3); pr(Z[:,1].mean(),.5,t=4e-3)
# jeu fictif
def fic(U,V,N):
    P=np.zeros(U.shape[0]);Q=np.zeros(U.shape[1]);P[0]=Q[0]=1;o={1:(P.copy(),Q.copy())};c=[(0,0)]
    for t in range(2,N+1):
        i,j=int(np.argmax(U@Q)),int(np.argmax(P@V)); P[i]+=1;Q[j]+=1;c.append((i,j))
        if t in(10,1000,10000,50000):o[t]=(P/t,Q/t)
    return o,c
U=np.array([[50,90],[80,60.]]); o,c=fic(U,-U,1000); T(c[:5]==[(0,0),(1,0),(1,0),(1,0),(1,1)],c[:5]); pr(o[10][0][0],.3); pr(o[1000][0][0],.34,t=5e-3)
o,c=fic(np.eye(3),np.array([[0,1,0],[0,0,1],[1,0,0.]]),50000); T(np.allclose(o[10000][0],[.49,.16,.35],atol=6e-3)); T(np.allclose(o[50000][0],[.15,.32,.53],atol=6e-3))
# regrets : tableau, majoration contre un adversaire quelconque, somme nulle
def part(G): r=np.maximum(G,0); return r/r.sum() if r.sum()>0 else np.eye(len(G))[0]
G=np.zeros(2);H=np.zeros(2);tab=[]
for t in range(5):
    x,y=part(G),part(H);G+=U@y-x@U@y;H+=x@U@y-x@U;tab.append((x@U@y,*G,*H))
T(np.allclose(tab,[(50,0,30,0,-40),(80,-30,30,0,-20),(80,-60,30,0,0),(80,-90,30,0,20),(60,-60,30,-20,20)]),tab)
for _ in range(60):
    n,m=rng.integers(2,6,2); A=rng.uniform(-1,1,(n,m)); L=A.max()-A.min(); G=np.zeros(n); good=True
    for t in range(1,400):
        x=part(G); y=np.eye(m)[np.argmin(x@A)] if rng.random()<.7 else rng.dirichlet(np.ones(m)); G+=A@y-x@A@y; good&=G.max()/t<=L*sqrt(n/t)+1e-9
    T(good)
T(40*sqrt(2/3200)<=1+1e-12<40*sqrt(2/3190)); T(2*sqrt(3/1200)<=.1+1e-12); pr(10*sqrt(4/400),1)
# longue durée
def E(N,k,e): return sum(comb(N,j)*e**j*(1-e)**(N-j) for j in range(k,N+1))
def seuils(N,s): s=F(s); a=N*(1-s); b=N*s; return int(a)+1,-int(-b//1)
for N,s,k in ((8,'3/4',(3,6)),(4,'3/4',(2,3)),(12,'3/4',(4,9)),(10,'2/5',(7,4)),(10,'3/5',(5,6)),(20,'7/10',(7,14))): T(seuils(N,s)==k,(N,s,seuils(N,s)))
for N,k,j,t in ((8,3,173,1),(4,2,71,1),(4,3,2078,1),(12,4,447,1),(10,4,972,1),(8,4,2690,1),(5,2,44,1)): pr(1/E(N,k,.05),j,(N,k),t)
pr(E(8,3,.05),.0058,t=5e-5); pr(E(8,6,.05)*1e7,4.0,t=.05); pr(1/E(12,9,.05)/1e9,2.7,t=.05); pr(1/E(10,7,.05)/1e6,12.2,t=.05)
T(E(8,3,.05)/(E(8,3,.05)+E(8,6,.05))>.9999); pr(2494884/365,6835,t=1)
k=0;N=8;pos=0;jours=20000          # simulation : durée avant de quitter le cerf
D=rng.binomial(8,.05,(jours,900))>=3; pr(np.mean(np.argmax(D,0)+1),172.8,t=20)
A=1.
for d in range(100): A=A*.99+(1-A)*.002
pr(A,.42,t=5e-3)
c=np.zeros(100,int); c[[10,11]]=1       # le lac
for d in range(49): c=((np.roll(c,1)+np.roll(c,-1))>0).astype(int); T(c.sum()==min(100,2+2*(d+1)))
pr(log(99)/.1,46,t=.1); pr(2*log(9)/.5,8.8,t=.02)
print(ok,'/',n_)
