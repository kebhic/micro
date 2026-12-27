# Nombres du plan du chapitre 3 (Des biens entiers), recalcules.
import itertools as it, numpy as np
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
# 3.1 n personnes (10,10), x^2+y^2, prix 1 : k prennent 20 du premier bien
for n in range(1,102): v(n,min(abs(20*k-10*n) for k in range(n+1))==(0 if n%2==0 else 10))
for p in(.3,.9,1.1,4): v(p,(10+10/p)>(10*p+10) if p<1 else (10+10/p)<(10*p+10))
# trois sortes de prix : gouts differents, parts
# 3.4 voitures : valeurs des proprietaires et des autres
own,oth=[2,5,9],[3,4,7,8]
allv=sorted(own+oth,reverse=True); print('voitures : gardent',allv[:3],'prix entre',allv[3],allv[2])
# 3.5 maisons et argent : valeurs, prix minimaux par essais (entiers)
V=np.array([[8,6,3],[9,5,4],[7,4,1]])
best=max(sum(V[i,s[i]] for i in range(3)) for s in it.permutations(range(3))); S=[s for s in it.permutations(range(3)) if sum(V[i,s[i]] for i in range(3))==best]
eq=[]
for p in it.product(range(10),repeat=3):
    for s in S:
        if all(V[i,s[i]]-p[s[i]]>=max(0,max(V[i]-p)) for i in range(3)): eq.append((p,s)); break
print('maisons',best,S,'prix min',min(eq,key=lambda e:sum(e[0])),'max',max(eq,key=lambda e:sum(e[0])),len(eq))
v('min partout',all(all(np.array(min(eq,key=lambda e:sum(e[0]))[0])<=np.array(e[0])) for e in eq))
# encheres montantes de Demange, Gale et Sotomayor (version sur-demandee minimale)
def montee(V):
    n,m=V.shape; p=np.zeros(m,int); T=[]
    while True:
        D=[[j for j in range(m) if V[i,j]-p[j]==max(0,max(V[i]-p))] for i in range(n)]
        z=[max(V[i]-p)<=0 for i in range(n)]
        O=None
        for k in range(1,m+1):
            for S in it.combinations(range(m),k):
                if sum((not z[i]) and set(D[i])<=set(S) for i in range(n))>k: O=S;break
            if O: break
        T.append((tuple(int(a) for a in p),D))
        if not O: return p,T
        p[list(O)]+=1
p,T=montee(V); print('montee',p,[t[0] for t in T]); v('montee=min',tuple(p)==min(eq,key=lambda e:sum(e[0]))[0])
# paire : A veut les deux (10), B l'un ou l'autre (6)
def eqp(nA,nB,c,g=np.arange(0,12.01,.25)):
    R=[]
    for a in map(float,g):
        for b in map(float,g):
            sA=10-a-b; dA=[(0,0)]*(sA<=0)+[(1,1)]*(sA>=0); m=max(0,6-a,6-b); dB=[(0,0)]*(m==0)+[(1,0)]*(6-a==m)+[(0,1)]*(6-b==m)
            for X in it.product(dA,repeat=nA):
                if any((sum(x[0] for x in X)+sum(y[0] for y in Y),sum(x[1] for x in X)+sum(y[1] for y in Y))==(c,c) or
                       (a==0 and b==0 and 0) for Y in it.product(dB,repeat=nB)): R.append((a,b)); break
    return R
print('paire 1,1',eqp(1,1,1)[:3],'2,2',eqp(2,2,2)[:9]); v('paire',not eqp(1,1,1) and (5,5) in eqp(2,2,2))
for c in(1,2,3,4): print(c,'copies',len(eqp(c,c,c,np.arange(4,7.01,.5))))
# 3.6 cinq maisons sans argent
P={1:[2,4,3,5,1],2:[3,1,5,4,2],3:[1,2,4,5,3],4:[1,5,2,4,3],5:[3,4,1,2,5]}
def ttc(P):
    r=set(P); R={}; C=[]
    while r:
        t={i:next(j for j in P[i] if j in r) for i in r}; i=min(r); s=[]
        while i not in s: s.append(i); i=t[i]
        c=s[s.index(i):]; C.append(c)
        for a in c: R[a]=t[a]
        r-=set(c)
    return R,C
R,C=ttc(P); print('ttc',R,C)
rg=lambda i,h:P[i].index(h)
def bloque(A,fort=True):
    for k in range(1,6):
        for S in it.combinations(P,k):
            for s in it.permutations(S):
                d=[rg(i,h)-rg(i,A[i]) for i,h in zip(S,s)]
                if all(x<=0 for x in d) and any(x<0 for x in d): return True
    return False
K=[s for s in it.permutations(range(1,6)) if not bloque(dict(zip(P,s)))]; v('coeur unique',K==[tuple(R[i] for i in P)]); print('coeur',K)
v('verite',all(rg(i,ttc({**P,i:list(q)})[0][i])>=rg(i,R[i]) for i in P for q in it.permutations(range(1,6))))
par=[s for s in it.permutations(range(1,6)) if not any(all(rg(i,t[i-1])<=rg(i,s[i-1]) for i in P) and t!=s for t in it.permutations(range(1,6)))]; print('Pareto',len(par),'sur 120'); print('rangs',{i:rg(i,R[i])+1 for i in P})
print(ok,'bons',ko,'ecarts')
