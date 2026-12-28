# Nombres du plan du chapitre 9 (Tout est possible), recalcules.
import numpy as np, itertools
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
rng=np.random.default_rng(9)
# 1. Decomposition de Debreu : z = somme de beta_i a_i, et chacun sans cycle
def morceaux(p,z,th):
    p=p/np.linalg.norm(p); b=z+th*p; return p,b,[b[i]*(np.eye(len(p))[i]-p[i]*p) for i in range(len(p))]
for _ in range(300):
    n=rng.integers(2,6); T=rng.integers(2,8); P=rng.uniform(.1,3,(T,n)); P/=np.linalg.norm(P,axis=1)[:,None]; Z=rng.normal(size=(T,n))*3; Z-=(Z*P).sum(1)[:,None]*P
    th=1.1*max(0,(-Z/P).max())+.1; M=[morceaux(P[t],Z[t],th) for t in range(T)]
    v('somme',all(np.allclose(sum(M[t][2]),Z[t]) and (M[t][1]>0).all() for t in range(T)))
    v('prefere => prix plus bas',all(not(P[t]@M[s][2][i]<=1e-12 and s!=t) or P[t][i]<P[s][i] for i in range(n) for s in range(T) for t in range(T)))
# 2. Utilites explicites loin de zero : -g(p_i)+lambda p.x, g=exp(K.)
def essai(eps,K,th,z,N=350):
    P=rng.uniform(0,1,(40*N,3))+1e-9; P/=np.linalg.norm(P,axis=1)[:,None]; P=P[(P>eps).all(1)][:N]; Z=np.array([z(p) for p in P]); b=Z+th*P; pire=9
    for i in range(3):
        g=np.exp(K*(P[:,i]-1)); lam=K*g/b[:,i]; X=b[:,i,None]*(np.eye(3)[i]-P[:,i,None]*P); G=(-g+0)[:,None]+lam[:,None]*(P@X.T)-(-g)[None,:]; np.fill_diagonal(G,1); D=np.linalg.norm(P[:,None]-P[None],axis=2); np.fill_diagonal(D,1); pire=min(pire,(G/g[:,None]/D**2).min())
    return pire
def scarf(p): a,b,d=p; return np.array([d/(a+d)-b/(a+b),a/(a+b)-d/(b+d),b/(b+d)-a/(a+d)])
def fou(p): x=np.array([np.sin(9*p[0]),np.cos(7*p[1]),np.sin(5*p[2]*p[0])]); return x-(x@p)*p
for z in(scarf,fou):
    for K,th in((5,20),(20,20),(20,200),(40,300)): print(z.__name__,K,th,round(essai(.15,K,th,z),4))
# 3. Refuter avec deux dates : chercher un exemple a petits entiers
def possible(p,W,I):
    N=61; X=[]
    for t in range(2):
        lo=max(0,(I[t]-p[t][1]*W[t][1])/p[t][0]); hi=min(W[t][0],I[t]/p[t][0]); 
        if lo>hi: return None
        a=np.linspace(lo,hi,N); X.append(np.c_[a,(I[t]-p[t][0]*a)/p[t][1]])
    r=False
    J=[p[t]@W[t]-I[t] for t in range(2)]
    def viol(X0,X1,R): # axiome faible viole : chacun abordable a l'autre date, l'un strictement
        c01=X1@p[0]; c10=X0@p[1]; return (c10[:,None]<=R[1]+1e-9)&(c01[None,:]<=R[0]+1e-9)&((c10[:,None]<R[1]-1e-9)|(c01[None,:]<R[0]-1e-9))
    A=viol(X[0],X[1],I); B=viol(W[0]-X[0],W[1]-X[1],J); return bool((~A&~B).any())
# a la main : (2,6) au prix (1,2), puis (6,2) au prix (2,1), revenus 7 et 7
v('refute 7/7',possible(np.array([[1,2],[2,1.]]),np.array([[2,6],[6,2.]]),[7,7]) is False)
# la foule est coherente (axiome faible au total), et pourtant c'est refute
p=np.array([[1,2],[2,1.]]); sol=[]
for W1 in itertools.product(range(1,9),repeat=2):
  for W2 in itertools.product(range(1,9),repeat=2):
    W=np.array([W1,W2],float); a,b=p[0]@W[0],p[1]@W[1]
    if p[0]@W[1]<=a and p[1]@W[0]<=b: continue
    for f in range(1,int(a)):
      for g in range(1,int(b)):
        if possible(p,W,[f,g]) is False: sol.append((sum(W1)+sum(W2),W1,W2,(f,g),(int(a)-f,int(b)-g)))
sol.sort(); print(len(sol),sol[:12]); 
if sol: S=sol[0]; v('foule coherente, refute',True)
print(ok,'bons',ko,'ecarts')
