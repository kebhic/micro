# Chapitre 8 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np
from math import log,exp,sqrt
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
def c(n,x,y,t=.0051): v((n,x,y),np.shape(x)==np.shape(y) and bool(np.all(abs(np.asarray(x,float)-np.asarray(y,float))<=t)))
def der(f,y,h=1e-6): y=np.asarray(y,float); return np.array([(f(y+h*e)-f(y-h*e))/2/h for e in np.eye(len(y))]).T
s=2/7; Z=lambda t,r=s:s*t**3-t*t+t-r
z1=lambda P,r=s:-Z(np.cbrt(P),r)/P
tr=lambda P0,T,r=s:solve_ivp(lambda u,P:[z1(P[0],r)],(0,max(T)),[P0],t_eval=T,rtol=1e-10,atol=1e-12,method='LSODA').y[0]
# 8.1
for t in(.3,.8,1.4,3.): c('facteurs',z1(t**3),-(2/7)*(t-.5)*(t-1)*(t-2)/t**3,1e-9); c('forme',z1(t**3),s/t**3-1/t**2+1/t-s,1e-9)
for P0,L,f in((.02,(.125,.125,.125),.125),(.9,(.827,.125,.125),.125),(1.1,(1.15,2.66,7.17),8),(20,(19.6,16.6,9.77),8)): c(('bassin',P0),tr(P0,[10,100,500]),L,.05 if P0>5 else .0051); c('fin',tr(P0,[9000])[0],f,.01)
c('saut',tr(.38,[10,20,50,100,300,1000],.31),[.43,.48,.82,2.29,6.41,8.56]); R=np.roots([s,-1,1,-.31]); R=R[abs(R.imag)<1e-9].real; v('un equilibre',len(R)==1); c('8.64',R[0]**3,8.64); c('z .38',z1(.38,.31),.005,.0005)
rng=np.random.default_rng(1); n=0
for _ in range(2000):
    d=rng.integers(1,6); J=rng.normal(size=(d,d)); L=np.diag(rng.uniform(.1,5,d))
    if np.linalg.det(-J)<0: n+=1; ev=np.linalg.eigvals(L@J); v('indice -1',(ev[abs(ev.imag)<1e-12].real>0).any())
# 8.2
w=np.array([6,3,2.]); ps=np.array([1,2,3.]); zc=lambda p:p@w/(3*p)-w
S=solve_ivp(lambda u,p:zc(p),(0,3),np.ones(3)*sqrt(14/3),t_eval=[0,.25,.5,1,3],rtol=1e-11,atol=1e-12).y.T
c('coherent',S,[[2.160,2.160,2.160],[1.662,2.263,2.474],[1.336,2.277,2.651],[1.078,2.208,2.822],[1.005,2.028,2.980]],.0006); c('dist',np.linalg.norm(S-ps,axis=1),[1.441,.885,.558,.285,.035],.0006)
for _ in range(300): p=rng.uniform(.05,5,3); v('foule coherente',ps@zc(p)>0)
for _ in range(200): # personne n'echange -> coherente (parts constantes differentes)
    a=rng.dirichlet(np.ones(3),4); m=rng.uniform(1,5,4); pe=rng.uniform(.3,3,3); W=a*m[:,None]/pe; p=rng.uniform(.1,5,3); v('sans echange',pe@((a*(W@p)[:,None]/p)-W).sum(0)>0)
def zs(p): a,b,d=p; return np.array([d/(a+d)-b/(a+b),a/(a+b)-d/(b+d),b/(b+d)-a/(a+d)])
c('scarf',zs([1.3,.7,1]),[.0848,.0618,-.1535],6e-5); c('S',[zs([1.3,.7,1]).sum(),zs([.7,1.3,1]).sum()],[-.0069,.0069],6e-5)
for _ in range(50):
    a,b,d=p=rng.uniform(.1,3,3); c('S forme',zs(p).sum(),(d-a)/(a+d)+(a-b)/(a+b)+(b-d)/(b+d),1e-9); c('antisym',zs([b,a,d]).sum(),-zs(p).sum(),1e-9)
# 8.3
def an(l,n,P=1.1,z=lambda P:5/P-5):
    o=[P]
    for _ in range(n): P=P+l*z(P); o.append(P)
    return np.array(o)
c('.3',an(.3,4),[1.1,.96,1.02,.99,1.005]); c('.45',an(.45,6),[1.1,.90,1.16,.85,1.25,.80,1.36]); c('cycle',an(.45,2,.75),[.75,1.5,.75],1e-9)
c('.52',sorted(set(np.round(an(.52,4000)[-8:],4))),sorted([.63,2.17,.77,1.55])); c('.58',an(.58,10),[1.1,.84,1.40,.57,2.76,.91,1.19,.72,1.84,.51,3.24],.0055)
for q in(2.05,2.1,2.25,2.4,2.49):
    a,b=sorted(np.roots([1,-q,q/2]).real); l=q/5; c('racines',an(l,2,a),[a,b,a],1e-9); c('mult',(1-q/a**2)*(1-q/b**2),9-4*q,1e-9); v('attire',abs(an(l,6000,a+.01)[-1]-a)<1e-6 or abs(an(l,6000,a+.01)[-1]-b)<1e-6)
c('c=2.4',sorted(np.roots([1,-2.4,1.2]).real),[.710,1.690],6e-4); c('c=2.1',sorted(np.roots([1,-2.1,1.05]).real),[.82,1.28])
# 8.4
zS=lambda q:zs(np.r_[q,1])[:2]
N=solve_ivp(lambda u,q:-np.linalg.solve(der(zS,q),zS(q)),(0,4),[1.3,.7],rtol=1e-10,t_eval=[0,1,2,4]).y.T; c('newton',N,[[1.3,.7],[1.096,.882],[1.034,.955],[1.005,.994]],6e-4); c('parts',[zS(q)[0]/zS(N[0])[0] for q in N],[1,.368,.135,.018],6e-4)
c('blocages',[(1-sqrt(1/7))**3,(1+sqrt(1/7))**3],[.24,2.62]); dz=lambda P:(z1(P*1.00001)-z1(P*.99999))/P/2e-5
for P0,f in((.2,.125),(.9,1),(2.5,1),(20,8),(.5,1)): c(('newton',P0),solve_ivp(lambda u,P:[-z1(P[0])/dz(P[0])],(0,16),[P0],rtol=1e-9,method='LSODA').y[0,-1],f,.001)
# 8.5
def suivre(z,q0,k,pas=.01,arrets=()):
    q0=np.asarray(q0,float); a=k/np.r_[q0,1]; zi=lambda q:np.r_[q,1]@a/(len(a)*q)-a[:-1]; H=lambda y:(1-y[0])*zi(y[1:])+y[0]*z(y[1:]); y=np.r_[0,q0]; d=np.r_[1,0*q0]; C=[y]
    while y[0]<1:
        x=np.linalg.svd(der(H,y))[2][-1]; d=x if x@d>0 else -x; y=y+pas*min(1,y[1:].min())*d
        for _ in range(4): y=y-np.linalg.pinv(der(H,y))@H(y)
        C.append(y)
    q=y[1:]
    for _ in range(25): q=q-np.linalg.solve(der(z,q),z(q))
    return q,np.array(C)
zz=lambda r:(lambda q:np.array([z1(q[0],r)]))
for t0,f in((.3,.125),(.95,.125),(1.05,8),(1.3,8),(2.5,8)): c(('arc',t0),suivre(zz(s),[t0**3],.05*t0**3)[0],[f],1e-4)
for _ in range(12): # corollaire : comme le crieur
    r=rng.uniform(.2,.4); P0=exp(rng.uniform(-3,2.5)); k=rng.uniform(.01,1); q=suivre(zz(r),[P0],k)[0][0]; c('comme le crieur',np.cbrt(q),np.cbrt(solve_ivp(lambda u,l:[z1(exp(l[0]),r)*exp(-l[0])],(0,1e5),[log(P0)],method='LSODA',rtol=1e-9).y[0,-1]*0+np.exp(solve_ivp(lambda u,l:[z1(exp(l[0]),r)*exp(-l[0])],(0,1e5),[log(P0)],method='LSODA',rtol=1e-9).y[0,-1])),.01)
T=np.linspace(.3,2.052,20001)[1:-1]; A=.025*(.027-T**3); sg=A/(A+Z(T,.31)); i=np.where(np.diff(sg)<0)[0]; c('semblant',[sg[i[0]],T[i[0]]**3,sg[i[-1]+1],T[i[-1]+1]**3],[.84,.40,.43,2.00])
q,C=suivre(zS,[1.3,.7],.05); c('scarf arc',q,[1,1],1e-6)
for sg_,pt in((.05,(1.56,.875)),(.2,(1.33,1.12)),(.53,(1.07,1.05))): i=np.argmin(abs(C[:,0]-sg_)); c(('scarf',sg_),C[i,1:],pt,.012)
# 8.6
def eco(J,X=12.,m=20.):
    J=np.asarray(J,float); n=len(J)+1; K=np.zeros((n,n)); K[:-1,:-1]=J; K[:-1,-1]=-J.sum(1); K[-1]=-K[:-1].sum(0); W=X-2+K; np.fill_diagonal(W,m)
    def cons(q):
        p=np.r_[q,1.]; o=[]
        for h in range(n): x=X-np.log(p/p[h]); x[h]=0; x[h]=(p@W[h]-p@x)/p[h]; o.append(x)
        return np.array(o)
    return K,W,cons,(lambda q:(cons(q).sum(0)-W.sum(0))[:-1])
for _ in range(60):
    d=rng.integers(1,6); J=rng.normal(size=(d,d)); K,W,co,z=eco(J,40.,60.); c('lemme zero',z(np.ones(d)),np.zeros(d),1e-9); c('lemme J',der(z,np.ones(d)),J,1e-6); v('positif',(W>0).all() and (co(np.ones(d))>0).all())
K,W,co,z=eco(np.eye(2)); c('K',K,[[1,0,-1],[0,1,-1],[-1,-1,2]],0); c('W',W,[[20,10,9],[10,20,9],[9,9,20]],0); c('conso',co(np.ones(2)),[[15,12,12],[12,15,12],[12,12,14]],1e-9)
S=solve_ivp(lambda u,q:z(q),(0,400),[1.05,1],rtol=1e-10,atol=1e-12,t_eval=[1,2,5,20,400]); c('trompe',S.y.T,[[1.13,1.00],[1.29,1.00],[2.41,1.30],[8.47,7.81],[13.14,13.14]])
S=solve_ivp(lambda u,q:z(q),(0,400),[1.05,1],rtol=1e-9); v('conso>0',min(co(q).min() for q in S.y.T)>0)
E={}
for l in rng.uniform(-3.2,3.2,(3000,2)):
    q,_,o,_=fsolve(lambda x:z(np.exp(x)),l,full_output=1)
    if o==1 and abs(z(np.exp(q))).max()<1e-9: E[tuple(np.round(np.exp(q),2))]=int(np.sign(np.linalg.det(-der(z,np.exp(q)))))
v(('cinq',E),len(E)==5 and sum(E.values())==1 and sorted(E.values())==[-1,-1,1,1,1]); v('.08',(.08,.08) in E); c('J loin',der(z,[13.1402]*2),-.05*np.eye(2),.001)
for _ in range(200): # theoreme : toute regle M non nulle est trompee
    d=rng.integers(2,6); M=rng.normal(size=(d,d))*(rng.uniform(size=(d,d))<.4)
    if not M.any(): continue
    k,l=np.argwhere(M)[0]; m=M[k,l]; J0=rng.normal(size=(d,d)); f=lambda t:J0+t*m*(np.arange(d)[:,None]==l)*(np.arange(d)==k)
    if np.linalg.det(-f(1e6))<0: J0[(l+1)%d]*=-1
    J=f(1e6); v('trompee',np.linalg.det(-J)>0 and np.trace(M@J)>0 and np.linalg.eigvals(M@J).real.max()>0)
c('compte',[2+4,999**2,999+999**2],[6,998001,999000],0)
# 8.7
def faux(a,b,d,pi):
    A=np.array([10.-d,pi*d]); B=np.array([d,10.-pi*d]); q=(a*A[1]+b*B[1])/(10-a*A[0]-b*B[0]); wA=q*A[0]+A[1]; wB=q*B[0]+B[1]; return q,wA,wB,a*wA/q,(1-a)*wA,b*wB/q,(1-b)*wB
c('faux 2',faux(.5,.5,2,2),(1,12,8,6,6,4,4),1e-9); c('gouts',faux(.8,.2,2,2)[:2]+faux(.8,.2,2,2)[3:5],(1.375,15,8.73,3)); c('sans',faux(.8,.2,0,1)[0],1,1e-9); c('ex22',faux(.5,.5,3,2),(1,13,7,6.5,6.5,3.5,3.5),1e-9); c('ex23',faux(.5,.5,2,.5),(1,9,11,4.5,4.5,5.5,5.5),1e-9); c('ex30',faux(.5,.5,5,2),(1,15,5,7.5,7.5,2.5,2.5),1e-9); c('U',[sqrt(12)],[3.46])
# exercices
g=lambda P:8/P-2*P; c('ex1',solve_ivp(lambda u,P:[g(P[0])],(0,.5),[1.],rtol=1e-10).y[0,-1],1.90); c('ex1b',4-3*exp(-2),3.594,6e-4)
c('ex2',sorted(np.roots([s,-1,1,-.25]).real**3),[.053,1.83,6.87]); c('ex2b',[tr(1,[9000],.25)[0],tr(2,[9000],.25)[0]],[.053,6.87],.01)
c('ex3',sorted(np.linalg.eigvals([[1,2],[2,1]])),[-1,3],1e-9); J=np.array([[1,-3],[3,-2.]]); c('ex4',[np.linalg.det(-J),np.trace(J),np.trace(np.diag([3,1])@J)],[7,-1,1],1e-9); v('ex4',np.linalg.eigvals(J).real.max()<0<np.linalg.eigvals(np.diag([3,1])@J).real.max())
c('ex6',list(zc(np.ones(3)))+[ps@zc(np.ones(3))],[-7/3,2/3,5/3,4],1e-9); c('ex7',[1.441**2,1.441**2/8,.885**2],[2.08,.26,.78])
c('ex11',an(.25,3,1.,g),[1,2.5,2.05,2.0006],1e-4); c('ex13',[5/.75-5,5/1.5-5],[1.67,-1.67]); e=an(.2,2)-1; c('ex14',e,[.1,.0091,.00008],5e-5); c('ex14b',e[1],.01/1.1,1e-9)
c('ex18',.05/np.array([1.3,.7,1]),[.0385,.0714,.05],6e-5); K,W,_,z=eco([[1,2],[-2,1]]); c('ex21',W,[[20,12,7],[8,20,11],[11,7,20]],0); c('ex21b',sorted(np.linalg.eigvals(der(z,np.ones(2))).imag),[-2,2],1e-5); c('ex27',eco([[0,1],[-1,0]])[0],[[0,1,-1],[-1,0,1],[1,-1,0]],0); c('ex29',log(100),4.6,.01)
def pl(th,n,P):
    P=np.array(P,float); o=[P]
    for _ in range(n): P=P*((12/P)/(3*P*(P/P[::-1])**2))**th; o.append(P)
    return np.array(o)
c('ex24 .5',pl(.5,3,[1,4]),[[1,4],[8,.5],[.125,32],[512,1/128]],1e-9); c('ex24 .25',pl(.25,3,[1,4]),[[1,4],[2.83,1.41],[1.68,2.38],[2.18,1.83]]); l=np.log([64,1/64]); c('ex24.6',np.array([1,4])*np.exp(l.mean()/2+(l-l.mean())/6),[2,2],1e-9)
P=1.
for th,f in((.5,2),(1,4)): c('ex24.2',P*((12/P)/(3*P))**th,f,1e-9)
print(ok,'bons',ko,'ecarts')
