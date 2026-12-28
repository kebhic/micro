# Chapitre 9 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np
from math import exp
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
def c(n,x,y,t=.0051): v((n,x,y),np.shape(x)==np.shape(y) and bool(np.all(abs(np.asarray(x,float)-np.asarray(y,float))<=t)))
A=np.array; rng=np.random.default_rng(1)
def part(p,z,th): p=A(p,float); p/=np.linalg.norm(p); b=A(z,float)+th*p; return A([b[i]*(np.eye(len(p))[i]-p[i]*p) for i in range(len(p))])
p,q=A([.6,.8]),A([.8,.6])
# 9.1, 9.2
c('tache',[p@[3,-4],q@[-4,3]],[-1.4,-1.4],1e-9); c('p',part(p,[-4,3],10),[[1.28,-.96],[-5.28,3.96]],1e-9); c("p'",part(q,[3,-4],10),[[3.96,-5.28],[-.96,1.28]],1e-9)
c('valeurs',[p@[3.96,-5.28],q@[1.28,-.96]],[-1.85,.45]); 
P=[A([1,2,2.])/3,A([2,1,2.])/3,A([2,2,1.])/3]; Z=[[-4,1,1],[1,-4,1],[1,1,-4]]; X=[part(P[t],Z[t],15) for t in range(3)]
c('trois',X[0],A([[8,-2,-2],[-22,55,-44],[-22,-44,55]])/9,1e-9); c('trois2',X[1],A([[55,-22,-44],[-2,8,-2],[-44,-22,55]])/9,1e-9); c('trois3',X[2],A([[55,-44,-22],[-44,55,-22],[-2,-2,8]])/9,1e-9)
c('.89',[X[0][0][0],X[1][0][0]],[.89,6.11]); c('10/27',P[1]@X[0][0],10/27,1e-9); v('possible',P[0]@X[1][0]<0)
for _ in range(300):
    n=rng.integers(2,6);T=rng.integers(2,7);Q=rng.uniform(.1,3,(T,n));Q/=np.linalg.norm(Q,axis=1)[:,None];Zz=3*rng.normal(size=(T,n));Zz-=(Zz*Q).sum(1)[:,None]*Q;th=max(0,(-Zz/Q).max())+.1
    Y=[part(Q[t],Zz[t],th) for t in range(T)]; v('somme',all(np.allclose(Y[t].sum(0),Zz[t]) for t in range(T))); v('ordre',all(Q[t]@Y[s][i]>1e-12 or Q[t][i]<Q[s][i] for i in range(n) for s in range(T) for t in range(T) if s!=t))
# 9.3 : l'inegalite de la preuve, avec ses propres constantes
def z_(p,al): x=A([np.sin(al[0]*p[0]),np.cos(al[1]*p[1]),np.sin(al[2]*p[0]*p[2])]); return x-(x@p)*p
for e in(.1,.2,.3):
  for _ in range(4):
    al=rng.uniform(1,9,3); R=rng.uniform(.01,1,(20000,3)); R/=np.linalg.norm(R,axis=1)[:,None]; R=R[(R>=e).all(1)][:300]; R=np.r_[R,R[:60]*(1+1e-3*rng.normal(size=(60,3)))]; R/=np.linalg.norm(R,axis=1)[:,None]; R=R[(R>=e).all(1)]
    ZZ=A([z_(p,al) for p in R]); D=np.linalg.norm(R[:,None]-R[None],axis=2); I=D>1e-9; M=abs(ZZ).max()*1.05; L=1.3*max((abs(ZZ[:,None,i]-ZZ[None,:,i])[I]/D[I]).max() for i in range(3)); K=64/e**2; th=max(2*M/e,32*L/e**3)
    for i in range(3):
        b=ZZ[:,i]+th*R[:,i]; h=R[:,i][:,None]-R[:,i][None]; rho=b[None]/b[:,None]; w=np.exp(np.minimum(-K*h,600))-1+K*rho*(h+R[:,i][None]*D**2/2); v(('w>0',e),(w[I]>0).all()); s=abs(h)<=e/8; v('marge',(w[I&s]/K>=e**2/16*D[I&s]**2*(1-1e-6)-1e-12).all()); v('rho',rho.min()>=e/4 and rho.max()<=4/e)
for y in np.r_[np.linspace(-20,50,1401)]: v('ineg',np.exp(-y)-1+y>=y*y/2/(1+abs(y))-1e-12)
c('K',64/.15**2,2844,.6); v('mille chiffres',2844/np.log(10)>1000)
# 9.4
g=lambda P:(2*P-1)*(2-P); v('deux eq',g(.3)<0<g(1) and g(3)<0 and g(.5)==0==g(2))
f=lambda x,y:(y-(y*y/2-x*x/2+x**4/4)/5*(x**3-x),x-x**3-(y*y/2-x*x/2+x**4/4)/5*y)
for x in(-1,0,1): c('huit',f(x,0),(0,0),1e-12)
for x,y in rng.normal(size=(50,2)): H=y*y/2-x*x/2+x**4/4;a,b=f(x,y);c('Hprime',(x**3-x)*a+y*b,-H/5*((x**3-x)**2+y*y),1e-9)
c('representant',[60+45,52.5,2.5,60-45+0,5+5],[105,52.5,2.5,15,10],0)
# 9.5
F=lambda m:np.where(m<=.5,m,1-m); m=(np.arange(200000)+.5)/200000; d=np.where(m<=.5,1,-1.)
c('patates',[-(F(m)*d).mean(),-(F(m)*d)[m>.5].mean(),-(F(m)*d*2*(1-m)).mean(),-(F(m)*d*2*m).mean()],[0,.25,-1/12,1/12],1e-4); c('.3 .8',[-.3,.2],[-F(.3)*1,F(.8)],1e-9); c('ex15',2*.5**3/3,1/12,1e-9); c('partage',[3/.5-6],[0],0)
for _ in range(20):
    # prop. Hildenbrand, demandes a parts qui changent avec le revenu (goûts identiques, u=(x+a)^k (y+b)^(1-k)) densite decroissante
    k,a_,b_=rng.uniform(.2,.8),rng.uniform(0,.0),0; r=2*(1-m); r/=r.mean()
    X=lambda p:A([(k*m/p[0]*r).mean(),((1-k)*m/p[1]*r).mean()]); p0=rng.uniform(.5,2,2); J=A([(X(p0+1e-5*u)-X(p0-1e-5*u))/2e-5 for u in np.eye(2)]).T; v('loi',np.linalg.eigvalsh((J+J.T)/2).max()<=1e-6)
# 9.6
def seg(p,W,m,n=801):
    x=np.linspace(max(0,(m-p[1]*W[1])/p[0]),min(W[0],m/p[0]),n); return np.c_[x,(m-p[0]*x)/p[1]]
def crit(p1,p2,W1,W2,m1,m2): return (seg(p1,W1,m1)@p2).max(),(seg(p2,W2,m2)@p1).max()
def contre(X,Y,p1,p2,m1,m2,e=1e-9): a,b=X@p2,Y@p1; return (a[:,None]<=m2+e)&(b[None]<=m1+e)&((a[:,None]<m2-e)|(b[None]<m1-e))
def expl(p1,p2,W1,W2,b1,b2,n=801):
    p1,p2,W1,W2=map(lambda t:A(t,float),(p1,p2,W1,W2)); X,Y=seg(p1,W1,b1,n),seg(p2,W2,b2,n); return bool((~contre(X,Y,p1,p2,b1,b2)&~contre(W1-X,W2-Y,p1,p2,p1@W1-b1,p2@W2-b2)).any())
p1,p2,W1,W2=A([1,2.]),A([2,1.]),A([2,4.]),A([8,2.])
c('revenus',[p1@W1,p2@W2,p1@W2],[10,18,12],0); c('crit B',crit(p1,p2,W1,W2,9,10),(7.5,8),1e-9); v('refute',not expl(p1,p2,W1,W2,9,10)); c('B x',[seg(p1,W1,9)[0,0],seg(p1,W1,9)[-1,0],seg(p2,W2,10)[0,0],seg(p2,W2,10)[-1,0]],[1,2,4,5],1e-9)
for b,r in((9.9,0),(9,0),(8.5,0),(8.1,0),(8,0),(7.8,1),(5,1)): v(('b',b),expl(p1,p2,W1,W2,b,10)==bool(r))
for s,t in(((1.8,3.6),(.8,.2)),((.2,.4),(7.2,1.8))): pass
c('cacher',[np.dot((1.8,3.6),p1),np.dot((.8,.2),p2),np.dot((1.8,3.6),p2),np.dot((.2,.4),p1),np.dot((7.2,1.8),p2),np.dot((7.2,1.8),p1)],[9,1.8,7.2,1,16.2,10.8],1e-9)
c('erreur',[np.dot((4,2),p1),np.dot((4,2),p2),np.dot((4,0),p1),np.dot((4,0),p2),np.dot((1,3.4),p1),np.dot((1,.6),p1)],[8,10,4,8,7.8,2.2],1e-9)
for _ in range(40): # prop sans revenus
    T,n=rng.integers(2,6),rng.integers(2,5);Pt=rng.uniform(.2,3,(T,n));Wt=rng.uniform(.5,9,(T,n));C=1.01*max(Pt[t]@Wt[t]/(Pt[t]@Wt[s]) for t in range(T) for s in range(T)); d=min(.99/(2*C),.5/(T-1),.49)
    S=A([[d**(t+1) for t in range(T)] for h in range(T)]); 
    for h in range(T): S[h,h]=1-(T-1)*d**(h+1)
    v('ordre',all(not(Pt[t]@Wt[s]*S[h,s]<=Pt[t]@Wt[t]*S[h,t]) or S[h,s]<S[h,t] for h in range(T) for t in range(T) for s in range(T) if s!=t)); c('parts',S.sum(0),np.ones(T),1e-9)
# exercices
c('ex2',[A([1,2])@[1,-2],A([2,1])@[4,-2],A([1,2])@[-1,2],A([1,2])@[4,-2],A([2,1])@[1,-2] ,A([2,1])@[-1,2]],[-3,6,3,0,0,0],0); c('ex3',part(q,[-3,4],10),[[1.8,-2.4],[-4.8,6.4]],1e-9)
c('ex18',crit(p1,p2,A([1,5.]),A([5,1.]),6,6),(4.5,4.5),1e-9); 
for b in(8,8.5,9.9): a,bb=crit(p1,p2,W1,W2,b,10); v('ex19',a<10 and bb<=b and a<=(b+6)/2+1e-9)
c('ex20',[p1@[1,3],p2@[3,1],p2@[1,3],p1@[3,1]],[7,7,5,5],0); c('ex21',[p1@[.9,2.7],p2@[.3,.1],p2@[.9,2.7]],[6.3,.7,4.5],1e-9); c('ex22',[401**2],[160801],0); v('64M',64e6<401**3<65e6); c('ex31',[p1@[4,1]],[6],0); v('ex31',expl(p1,p2,W1,W2,5,9))
Aseg=seg(p2,W2,8); v('ex17',(Aseg@p1).min()>=4-1e-9)
r1,r2,R1,R2=A([2,4.]),A([3,3.]),A([10,20.]),A([40,10.]); c('24',[r1@R1,r2@R2,r1@R2],[100,150,120],0); X=seg(r1,R1,88);Y=seg(r2,R2,90); c('24b',[X[0,0],X[-1,0],(X@r2).min(),(X@r2).max(),(Y@r1).max()],[4,10,72,81,80],1e-9); v('24 refute',not expl(r1,r2,R1,R2,88,90)); v('24 corrige',expl(r1,r2,R1,R2,78,90)); c('24d',[r1@[20,10],r1@[20,0],r2@[20,0]],[80,40,60],0); c('11 %',10/88,.114)
c('c26',[4+2-3*2],[0],0); c('c28',part(p,[0,0],10),[[3.84,-2.88],[-3.84,2.88]],1e-9); c('c25',[np.hypot(3,4),(4+9+36)**.5],[5,7],0)
print(ok,'bons',ko,'ecarts')
# un seul meilleur choix (theoreme 9.2)
e,K,th=.15,20,20; al=(9,7,5)
for _ in range(60):
    q_=rng.uniform(.3,1,3); q_/=np.linalg.norm(q_); i=rng.integers(3); X=part(q_,z_(q_,al),th)[i]; d=rng.normal(size=3); d-=(d@q_)*q_; d*=.3/np.linalg.norm(d); best=9e9
    for s in 10.**-np.arange(1,7,.5):
        r_=q_-s*d; r_/=np.linalg.norm(r_)
        if r_.min()<e: continue
        b=z_(r_,al)[i]+th*r_[i]; best=min(best,(-np.exp(K*r_[i])+K*np.exp(K*r_[i])/b*(r_@(X+d)))/np.exp(K*q_[i]))
    v('unique',best<-1)
print(ok,'bons',ko,'ecarts (total)')
