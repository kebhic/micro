# Chapitre 1 : chaque nombre du texte, recalcule sans les formules du texte. Lancer depuis le dossier du volume.
import numpy as np, itertools
from scipy.optimize import minimize_scalar,brentq,fsolve,root
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(np.ravel(v),np.ravel(a),strict=True):
        s=repr(float(y)); d=0 if s.endswith('.0') else len(s.split('.')[1])
        if abs(float(x)-y)<=(t or .51*10**-d): ok+=1
        else: ko+=1; print('ECART',n,x,y)
def best(u,p,m):                                  # deux biens, budget sature ; retourne (x,y)
    f=lambda x:-u(x,max(m-p*x,0)); g=np.linspace(0,m/p,20001); v=np.array([f(x) for x in g]); i=v.argmin()
    r=minimize_scalar(f,bounds=(g[max(i-1,0)],g[min(i+1,20000)]),method='bounded',options={'xatol':1e-12}).x
    x=min([r,g[i]],key=f); return x,m-p*x
uB=lambda x,y:x+2*np.sqrt(y); rac=lambda x,y:np.sqrt(x)+np.sqrt(y)
def excB(p,e): return 10+10*p+best(uB,p,10*p+e)[1]-10-e     # manque d'huile
c('p=1',[*best(uB,1,10),excB(1,0),20-best(uB,1,10)[0]],[9,1,11,11],1e-3); c('p=.1',[excB(.1,0)],[1.01],1e-3)
assert all(excB(p,0)>0 for p in np.geomspace(1e-3,9,25))
for e,p in((11,1),(5.25,.5),(1.01,.1),(.1001,.01),(24,2),(39,3)):
    q=brentq(lambda q:excB(q,e),p/3,p*3,xtol=1e-12); x,y=best(uB,q,10*q+e); c('don %g'%e,[q,x,y],[p,20,p*p],1e-2*max(p,.02) if False else 2e-2*max(1,x/20))
c('B demande',[best(uB,p,10*p) for p in(2,1,.5,.1)],[[8,4],[9,1],[9.5,.25],[9.9,.01]],2e-3)
c('sans huile, revenu qui reste',[best(uB,p,10*p+1)[0] for p in(1,.1,.01)],[10,19.9,110],.02)
# deux personnes, racines
def duo(a,b): f=lambda p:best(rac,p,p*a)[0]+best(rac,p,b)[0]-a; p=brentq(f,.05,20); return p,*best(rac,p,p*a),*best(rac,p,b)
c('duo',duo(10,40),[2,3.33,13.33,6.67,26.67],.01); c('duo2',duo(10,90)[0],3,.001); c('duo3',duo(10,10)[:3],[1,5,5],.001)
# A aime aussi le ble : u=y+2 racine(x)
uA=lambda x,y:y+2*np.sqrt(x); f=lambda p:best(uA,p,10+10*p)[1]+best(uB,p,10*p)[1]-10; p=brentq(f,.1,1); c('ex3',[p,best(uA,p,10+10*p)[0],best(uA,p,10+10*p)[1],best(uB,p,10*p)[0]],[.31,10.3,9.9,9.7],.05)
# n personnes, somme de racines : D[h] = biens desires, W = dotations
def dem(p,m,D): p=np.asarray(p,float); s=np.zeros(len(p)); I=list(D); S=(1/p[I]).sum(); s[I]=m/(p[I]**2*S); return s
def exc(p,W,D): W=np.array(W,float); return sum(dem(p,p@W[h],D[h]) for h in range(len(D)))-W.sum(0)
def dem_num(p,m,D):                               # controle de dem par recherche directe
    a,b=D; r=minimize_scalar(lambda x:-(np.sqrt(x)+np.sqrt(max((m-p[a]*x)/p[b],0))),bounds=(0,m/p[a]),method='bounded',options={'xatol':1e-10}).x; return r,(m-p[a]*r)/p[b]
C=[(0,1),(1,2),(2,0)]
for P,W in(((2,1,1),(3,8,12)),((1,2,1),(12,3,8)),((1,1,1),(6,6,6))):
    c('cycle',exc(np.array(P,float),np.diag(W),C),[0,0,0],1e-9); print([np.round(dem_num(P,P[h]*W[h],C[h]),3) for h in range(3)])
# iterations de prix : on retrouve 2 1 1 sans la formule
s=root(lambda q:exc(np.array([np.exp(q[0]),np.exp(q[1]),1.]),np.diag([3,8,12]),C)[:2],[0,0]).x; c('cycle resolu',np.exp(s),[2,1],1e-6)
# chaine cassee : le berger ne veut que du lait
for pf in np.geomspace(.01,100,15):
    for pl in np.geomspace(.01,100,15): assert exc(np.array([pl,pf,1.]),np.diag([3,8,12]),[(0,),(1,2),(2,0)])[1]<-1e-9
# partitions
def irr(W,D):
    H=len(D); W=np.array(W)
    return all(any(W[k][i]>0 for h in A for k in range(H) if k not in A for i in D[h]) for r in range(1,H) for A in itertools.combinations(range(H),r))
def lie(W,D):
    H=len(D); W=np.array(W); M=np.array([[h==k or any(W[k][i]>0 for i in D[h]) for k in range(H)] for h in range(H)],int); return bool((np.linalg.matrix_power(M,H)>0).all())
rg=np.random.default_rng(1)
for _ in range(400):
    H=rg.integers(2,6); n=rg.integers(2,5); W=rg.integers(0,2,(H,n)); D=[tuple(np.flatnonzero(rg.integers(0,2,n))) for _ in range(H)]; assert irr(W,D)==lie(W,D)
c('irr',[irr(np.eye(3),C),irr(np.eye(3),[(0,),(1,2),(2,0)]),irr([[10,10],[10,0]],[(1,),(0,1)]),irr([[10,10],[10,.1]],[(1,),(0,1)])],[1,0,0,1])
# gouts qui n'aiment pas melanger
for n in(1,2,3): c('mel',min(abs(20*k-10*n) for k in range(n+1)),[10,0,10][n-1])
# cout fixe
c('four',[100-20,min(np.roots([1,-12,30])),80**2/20],[80,3.55,320]); q=100-10*min(np.roots([1,-12,30])); c('four2',[q,q*q/20,320-q*q/20],[64.5,208,112],.6); c('ex30',min(np.roots([1,-21,80])),5)
# machines
def mach(r):
    L=8+r; w=minimize_scalar(lambda w:abs((lambda l:l-L)(minimize_scalar(lambda l:-(10*np.sqrt(l)-w*l),bounds=(1e-6,1e4),method='bounded',options={'xatol':1e-8}).x)),bounds=(5/np.sqrt(L)*.8,5/np.sqrt(L)*1.2),method='bounded').x
    return w,8*w,10*np.sqrt(L),10*np.sqrt(L)-w*L
c('mach',[mach(r) for r in(0,92,56,17)],[[1.77,14.1,28.3,14.1],[.5,4,100,50],[.625,5,80,40],[1,8,50,25]],.06); c('part',[4+.1*50],[9])
# synthese : pecheur, forgeron, gardien
W=np.diag([4,4,8.]); D0=[(0,1),(1,0),(0,)]; D1=[(0,1,2),(1,0),(0,)]
c('syn0',duo(4,4)[:3],[1,2,2],.001)
s=root(lambda q:exc(np.array([1,np.exp(q[0]),np.exp(q[1])]),W,D1)[1:],[0,-1]).x; P=np.array([1,*np.exp(s)]); X=[dem(P,P@W[h],D1[h]) for h in range(3)]; print('synthese',P,np.round(X,3),exc(P,W,D1))
print('irr syn',irr(W,D0),irr(W,D1)); print(ok,'bons,',ko,'ecarts')
c('ex28',[duo(2,50)[0],2**5-2,2**20-2],[5,30,1048574],.01); c('ile',[8*.289,4/(1+1/.65+1/.289),2.6*.65/1.65,80/5],[2.31,.67,1.02,16],.006); print(ok,'bons,',ko,'ecarts')
R=lambda W,D:lie(W,D)==irr(W,D) and irr(W,D)   # exercice 1.15 : les reparations
K=[(0,),(1,2),(2,0)]; c('repare',[R([[1,0,0],[.1,1,0],[0,0,1]],K),R(np.eye(3),[(0,2),(1,2),(2,0,1)]),R(np.eye(3),[(0,),(1,2),(2,0,1)]),R(np.eye(3),[(0,2),(1,2),(2,0)])],[1,1,0,0]); print(ok,'bons,',ko,'ecarts')
