# Chapitre 2 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np
from math import sqrt
from scipy.optimize import minimize, linprog, brentq
ok=ko=0; r=round
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
def opt(P,c,k,U,mono=False):                      # directement, sans formule
    P=np.array(P,float); n=P.shape[1]; best=None
    C=[{'type':'ineq','fun':lambda u:P[k]@u-c[k]-U}]+[{'type':'ineq','fun':lambda u,j=j:(P[k]-P[j])@u-c[k]+c[j]} for j in range(len(c)) if j!=k]
    if mono: C+=[{'type':'ineq','fun':lambda u,i=i:u[i+1]-u[i]} for i in range(n-1)]
    for s in range(6):
        z=minimize(lambda u:P[k]@u**2,np.random.default_rng(s).uniform(0,14,n),constraints=C,bounds=[(0,None)]*n,method='SLSQP',options={'ftol':1e-14,'maxiter':900})
        if z.success and min(f['fun'](z.x) for f in C)>-1e-6 and (best is None or z.fun<best.fun): best=z
    return best
def possible(P,c,k,mono):                         # programme lineaire : un contrat existe-t-il ?
    P=np.array(P,float); n=P.shape[1]; A=[-(P[k]-P[j]) for j in range(len(c)) if j!=k]; b=[-(c[k]-c[j]) for j in range(len(c)) if j!=k]
    if mono:
        for i in range(n-1): e=np.zeros(n); e[i]=1; e[i+1]=-1; A.append(e); b.append(0)
    return linprog(np.zeros(n),A_ub=A,b_ub=b,bounds=[(None,None)]*n).status==0
rang=lambda P:all((np.diff(np.array(P[k])/np.array(P[k-1]))>=-1e-9).all() for k in range(1,len(P)))
def utile(P,c): F=np.cumsum(np.array(P),1)[:,:-1]; s=-np.diff(F,axis=0)/np.diff(c)[:,None]; return bool((np.diff(s,axis=0)<=1e-9).all())
A=[[.8,.1,.1],[.6,.2,.2],[.2,.3,.5]]; B=[[.6,.3,.1],[.4,.35,.25],[.3,.35,.35]]; Z=[[.8,.1,.1],[.5,.4,.1],[.2,.4,.4]]
v('tableaux',[rang([[.5,.3,.2],a]) for a in([.3,.3,.4],[.2,.6,.2],[.25,.15,.6])]==[True,False,True])
v('fine',not rang(Z) and not rang(Z[:2]))
z=opt([[.6,.3,.1],[.35,.3,.35]],[0,1],1,4); v('3 5 7',pr(z.x,[3,5,7]) and pr(z.fun,27.8))
v('bosse',rang(A) and not utile(A,[0,1,2])); z=opt(A,[0,1,2],1,4); v('9 169 9',pr(z.x,[3,13,3]) and pr(z.fun,41))
z=opt(A[:2],[0,1],1,4); v('3 8 8',pr(z.x,[3,8,8]) and pr(np.array(A[2])@z.x-2,5))
v('B',rang(B) and utile(B,[0,1,2]))
z=opt(B,[0,1,2],1,4); v('B2',pr(z.x,[2.46,5.72,8.04]) and pr(z.x**2,[6.1,32.8,64.7],.06) and pr(z.fun,30.1,.06) and pr(np.array(B[2])@z.x-2,3.56))
z=opt(B,[0,1,2],2,4); v('B3',pr(z.x,[.62,6,10.62]) and pr(z.x**2,[.4,36,112.7],.06) and pr(z.fun,52.2,.06))
# le theoreme de la voisine, sur des tableaux tires au hasard
rng=np.random.default_rng(1); nb=0
while nb<60:
    G,H=np.sort(rng.dirichlet([2]*4)),np.sort(rng.dirichlet([2]*4))[::-1]; g=np.argsort(G/H); G,H=G[g],H[g]
    t=np.sort(rng.uniform(.05,.95,4)); s=np.sort(rng.uniform(1,6,3)); c=np.r_[0,np.cumsum(np.diff(t)*s)]
    P=[a*G+(1-a)*H for a in t]; 
    if min(np.diff(t))<.08 or not(rang(P) and utile(P,c)): continue
    k=int(rng.integers(1,4)); a=opt(P,c,k,4); b=opt(P[k-1:k+1],c[k-1:k+1],1,4); nb+=1
    if a is None or b is None or abs(a.fun-b.fun)>1e-4 or min(np.diff(a.x))<-1e-4: v('voisine au hasard',False); break
else: v('voisine, 60 tirages',True)
# seau d'eau : theoreme contre programme lineaire
def melange(P,c,k):
    F=np.cumsum(np.array(P),1)[:,:-1]; o=[j for j in range(len(c)) if j!=k]
    z=linprog(np.array(c,float)[o],A_ub=F[o].T,b_ub=F[k],A_eq=[np.ones(len(o))],b_eq=[1]); return z.fun if z.status==0 else np.inf
v('seau',possible(Z,[0,3,4],1,False) and not possible(Z,[0,3,4],1,True) and melange(Z,[0,3,4],1)<3)
v('un tiers',pr(melange(A,[0,1,2],1),2/3,1e-6) and not possible(A,[0,1,2],1,True))
bon=True
for _ in range(400):
    P=rng.dirichlet([1]*4,4); c=np.sort(rng.uniform(0,3,4)); k=int(rng.integers(0,4)); m=melange(P,c,k)
    if abs(m-c[k])>1e-3: bon&=possible(P,c,k,True)==(m>=c[k])
v('theoreme eau, 400 tirages',bon)
# prime
p,q=np.array([.2,.3,.5]),np.array([.5,.3,.2]); s=linprog(p,A_ub=[-(p-q)],b_ub=[-3],bounds=[(0,None)]*3); v('prime',pr(s.x,[0,0,10]) and pr(s.fun,5) and pr(3/((p-q)@[0,50,100])*(p@[0,50,100]),6.5))
# dette
G,H,x=np.array([.1,.3,.6]),np.array([.5,.3,.2]),np.array([20,60,120.])
def bil(D,k=25.): e=float(np.clip((G-H)@(x-D)/(2*k),0,1)); P=e*G+(1-e)*H; return e,P@D,P@x-k*e*e
def tr(f,I,k=25.):
    T=np.linspace(0,120,6001); y=[bil(f(t),k)[1]-I for t in T]; j=next(i for i,a in enumerate(y) if a>=0); t=brentq(lambda t:bil(f(t),k)[1]-I,T[j-1],T[j]); return t,bil(f(t),k)
de=lambda t:np.minimum(x,t); pa=lambda t:x*t/120; mi=lambda t:np.array([20,60,t])
t,b=tr(de,44); v('dette',pr(t,53.7,.06) and pr(b,[.53,44,66.2],.03)); v('formule dette',pr(2.32+.948*t-.0032*t*t,44,1e-6))
t,b=tr(pa,44); v('part',pr(t/120,.72) and pr(b,[.22,44,59.6],.05)); s=t/120; v('formule part',pr(84*s-32*s*s,44,1e-6))
t,b=tr(mi,44); v('milieu',pr(t,47.9,.06) and pr(b,[.58,44,66.8],.05)); v('ideal',pr(bil(0*x),[.8,0,68],1e-9))
bon=True                                           # theoreme de la dette, remboursements sages au hasard
for _ in range(400):
    D=np.sort(rng.uniform(0,1,3)*x); D=np.minimum(D,x); e,I,S=bil(D); T=np.linspace(0,120,1201); 
    if I<1: continue
    _,b=tr(de,I); bon&=b[0]>=e-1e-6 and b[2]>=S-1e-6
v('theoreme dette, 400 tirages',bon)
f=lambda d:20+(100-d)/100*(d-20); g=lambda s:s*(20+64*(1-s)); v('financer',f(60)==36 and pr(f(40),32) and pr(f(80),32) and pr(g(84/128),27.6,.05) and pr(.8*(1-84/128),.275,1e-9))
v('risque',20<.4*60 and 20>40/3 and .4*40==16)
z=lambda a,b,q,c:q*sqrt(a)+(1-q)*sqrt(b)-c; m=sqrt(30-6.25)
v('peur',pr(z(60,0,.5,1.5),2.37) and pr(z(60,0,.2,0),1.55) and pr(sqrt(6),2.45) and pr(m-1.5,3.37) and pr([(m-2.5)**2,(m+2.5)**2],[5.6,54.4],.06))
# exercices
v('4',pr(np.array([.25,.5,.25])/[.64,.32,.04],[.39,1.56,6.25]))
z=opt([[.5,.3,.2],[.2,.3,.5]],[0,1.5],1,5); v('5',pr(z.x,[2.93,6.5,7.93]) and pr(z.fun,45.8,.03) and pr(z.x**2,[8.6,42.3,62.9],.06))
M=np.array([[1,-1/3,2/3],[1,.5,-.5],[1,.5,-1.5]]); v('8',pr(np.linalg.solve(M,[6,26,6]),[10,52,20]))
v('9',pr(opt(A,[0,1,3],1,4).x,[3,8,8]) and utile(A,[0,1,4]) and not utile(A,[0,1,3.9]) and opt(A,[0,1,2.9],1,4).fun>31.01)
g0,h0=np.array([.1,.3,.6]),np.array([.5,.3,.2]); P=[a*g0+(1-a)*h0 for a in(.25,.5,.75)]; z=opt(P,[0,1,3],1,4); v('10',pr(z.x,[0,3.33,10]) and pr(z.fun,43.3,.05)); v('melange',utile(P,[0,1,3]) and not utile(P,[0,1,1.5]))
z=opt(A,[0,1,2],2,4,True); y=opt(A,[0,1,2],2,4); v('16',pr(z.x,[3.34,6.59,6.71]) and pr(z.fun,37.8,.03) and pr(y.fun,z.fun,1e-4) and pr((z.fun-16)/.6,36.3,.06))
p,q=np.array([.3,.4,.3]),np.array([.5,.4,.1]); w=np.array([0,5,10]); v('17-19',pr((p-q)@w,2) and pr(p@w,5) and pr(2/((p-q)@[0,50,100])*(p@[0,50,100]),5) and pr(2/.018,111,.2))
v('20',pr((80+sqrt(4400))/200,.73) and pr(100-100*(80+sqrt(4400))/200,27,.3) and pr((84-sqrt(84**2-6400))/128,.456,.001))
e,I,S=bil(np.array([10,50,60.])); d=(40-6.8)/.66; v('22',pr([e,I],[.4,40]) and pr(d,50.3,.05) and pr((120-d)/125,.56) and bil(de(d))[1]>40)
G,H,x=np.array([.2,.3,.5]),np.array([.5,.3,.2]),np.array([30,90,150.])
v('24.1',pr(bil(0*x,30),[.6,0,82.8]))
def tr2(f):
    T=np.linspace(0,150,3001); y=[bil(f(t),30)[1]-60 for t in T]; j=next((i for i,a in enumerate(y) if a>=0),None)
    if j is None: return max(y)+60
    t=brentq(lambda t:bil(f(t),30)[1]-60,T[j-1],T[j]); return t,bil(f(t),30)
t,b=tr2(lambda t:x*t/150); v('24.2',pr(t/150,.78) and pr(b,[.13,60,76.2],.05)); t,b=tr2(lambda t:np.minimum(x,t)); v('24.3',pr(t,79.5,.06) and pr(b,[.35,60,81],.05))
t,b=tr2(lambda t:np.minimum(x-10,t)); v('24.4',pr(t,109.5,.06) and pr(b,[.15,60,76.8],.05)); y=tr2(lambda t:np.minimum(x-20,t)); v('24.5',type(y) is not tuple and pr(y,52,.01))
G,H,x=np.array([.1,.3,.6]),np.array([.5,.3,.2]),np.array([20,60,120.]); print('32 :',tr(de,44,40.)[1],tr(pa,44,40.)[1])
v('30',pr(4/.4*.6,6))
print(ok,'bons',ko,'ecarts')
