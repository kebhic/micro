# Chapitre 3 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np, itertools as it, re, io, contextlib
from fractions import Fraction as Fr
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
def dem(u,p,m,g=2000):                 # meilleurs paniers sur le budget (ble a p, huile a 1)
    t=np.linspace(0,1,g+1); x,y=t*m/p,(1-t)*m; w=u(x,y); return [(round(a,6),round(b,6)) for a,b,c in zip(x,y,w) if c>w.max()-1e-9*abs(w.max())]
c2=lambda x,y:x*x+y*y
v('p=1',sorted(dem(c2,1,20))==[(0,20),(20,0)]); v('p=.5',dem(c2,.5,15)==[(30,0)]); v('p=2',dem(c2,2,30)==[(0,30)])
def exact(ch,w):                       # choix : listes de paniers ; existe-t-il un total w ?
    S={(0,0)}
    for D in ch: S={(round(a+x,4),round(b+y,4)) for a,b in S for x,y in D}
    return min(max(abs(a-w[0]),abs(b-w[1])) for a,b in S)
for n in range(1,41): v(('pair',n),exact([dem(c2,1,20)]*n,(10*n,10*n))==(0 if n%2==0 else 10))
for n in(1,2,3): 
    for p in(.3,.8,.99,1.01,1.7,4): v(('autre prix',n,p),exact([dem(c2,p,10*p+10)]*n,(10*n,10*n))>=10*n-1e-6)
v('101',51*20==1020 and round(10/101,1)==.1); v('ex1',exact([dem(c2,1,20)]*2+[dem(c2,1,40)],(40,40))==0); v('ex2',round(10/7,2)==1.43)
u4=lambda x,y:x*x+4*y*y; v('ex3',sorted(dem(u4,.5,15))==[(0,15),(30,0)]); u9=lambda x,y:x*x+9*y*y
for n in range(1,13):
    v('ex3n',(exact([dem(u4,.5,15)]*n,(10*n,10*n))<1e-3)==(n%3==0))
    P=[(40.,0.),(0.,40/3)]; v('ex26',(exact([P]*n,(10*n,10*n))<1e-2)==(n%4==0))
m9=10/3+10; v('ex26p',abs(u9(m9*3,0)-u9(0,m9))<1e-9)
for p in np.r_[np.linspace(.05,3,200),1]:
    m=10*p+10; v('ex4',min(max(abs(a+m/2/p-20),abs(b+m/2-20)) for a,b in dem(c2,p,m,400))>4)
v('ex5',(.75*20,.25*20)==(15,5)); v('ex6',7 not in {3*k for k in range(6)} and 7/5==1.4 and 7/5<=3)
N=1000                                  # geant
for g,e in((1,N),(.1,N/10)):
    best=min(max(abs(a+N*(p+1)/(2*p)-(1+g)*N),abs(b+N*(p+1)/2-(1+g)*N)) for p in np.r_[np.linspace(.05,1,300),np.linspace(1,20,300)] for a,b in dem(c2,p,g*N*(p+1),200)); v(('geant',g),abs(best-e)<1e-6*N)
v('ex9',2*10/.5==40); v('ex10',10/1001<=.01 and 10/999>.01)
def eqv(val,c,pas=.25): return [q for q in np.arange(0,12.01,pas) if sum(x>q for x in val)<=c<=sum(x>=q for x in val)]
R=lambda L:(L[0],L[-1])
v('voitures',R(eqv([2,5,9,3,4,7,8],3))==(5,7) and 9+8+7-16==8); v('ex12',R(eqv([1,6,8,2,5,7,10],3))==(6,7)); v('ex13',(6-2)+(6-5)+(7-6)+(8-6)==8==(5-2)+0+2+3)
v('ex14',R(eqv([2,5,9],3))==(0,2)); v('ex27',R(eqv([4,9],1))==(4,9)); v('ex31',eqv([3,3,3,8],2)==[3])
s=open('chapitres/ch03-des-biens-entiers.qmd').read(); B=[c for l,c in re.findall(r'```\{(r|python)\}\n(.*?)```',s,re.S) if l=='python']
with contextlib.redirect_stdout(io.StringIO()): exec(B[0])
def eqm(V,q,s):                         # s : maison de chaque famille ou None
    V=np.array(V); g=V-np.array(q); return all((g[h,s[h]] if s[h] is not None else 0)>=max(0,g[h].max())-1e-9 for h in range(len(V))) and all(q[j]==0 or j in s for j in range(V.shape[1])) and len([x for x in s if x is not None])==len({x for x in s if x is not None})
def tous(V,Q):
    n,m=np.shape(V); A=[s for s in it.product([None]+list(range(m)),repeat=n)]; return [q for q in it.product(Q,repeat=m) if any(eqm(V,q,s) for s in A)]
V0=[[8,6,3],[9,5,4],[7,4,1]]; E=tous(V0,range(10)); v('familles',tuple(montee(np.array(V0))[0])==(5,2,0)==tuple(np.min(E,0)) and eqm(V0,(5,2,0),(1,2,0)))
q=np.zeros(3,int); T=[(0,0,0),(1,0,0),(2,0,0),(3,0,0),(4,1,0),(5,2,0)]; A=[[{0},{0},{0}],[{0},{0},{0}],[{0,1},{0},{0}],[{1},{0},{0,1}],[{1},{0},{0,1}],[{1},{0,2},{0,1}]]
for t,a in zip(T,A): G=np.array(V0)-t; v(('etape',t),[set(np.flatnonzero(G[h]==G[h].max())) for h in range(3)]==a)
rng=np.random.default_rng(3)
for _ in range(60):                     # theoreme : prix les plus bas, et equilibre
    n,m=rng.integers(1,4,2); W=rng.integers(0,6,(n,m)); q=tuple(int(x) for x in montee(W)[0]); E=tous(W,range(7)); v('montee',q in E and all(all(a<=b for a,b in zip(q,e)) for e in E))
V1=[[5,3],[6,1]]; E=tous(V1,np.arange(0,7.01,.5)); v('ex15',tuple(montee(np.array(V1))[0])==(2,0)); v('ex16',tuple(np.max(E,0))==(6,3) and (6,3) in E and tuple(np.min(E,0))==(2,0)); v('ex17',all(eqm(V1,q,(1,0)) for q in((2.7,.4),(2,0),(3,0))))
V2=[[10,8],[9,4],[6,5]]; E=tous(V2,range(12)); v('ex24',tuple(montee(np.array(V2))[0])==(7,5) and tuple(np.max(E,0))==(9,7) and (9,7) in E and eqm(V2,(7,5),(1,0,None))); v('ex28',tuple(montee(np.array([[7,7],[7,7],[3,3]]))[0])==(3,3))
def paire(nA,nB,c,b,q):                 # A : 10 pour les deux ; B : b pour l'un
    a=10-sum(q); dA=[(0,0)]*bool(a<=0)+[(1,1)]*bool(a>=0); g=[b-q[0],b-q[1]]; m=max(0,*g); dB=[(0,0)]*bool(m==0)+[(1,0)]*bool(g[0]==m)+[(0,1)]*bool(g[1]==m)
    S={(0,0)}
    for D in [dA]*nA+[dB]*nB: S={(x+i,y+j) for x,y in S for i,j in D if x+i<=c and y+j<=c}
    return any((x==c or q[0]==0) and (y==c or q[1]==0) for x,y in S)
g=[k*.5 for k in range(25)]; ex=lambda n,b:[q for q in it.product(g,g) if paire(n,n,n,b,q)]
v('paire',ex(1,6)==[]); v('double',(5,5) in ex(2,6)); v('ex29',ex(1,5)==[(5,5)]); v('ex19',all(bool(ex(1,b))==(b<=5) for b in(1,3,4.5,5,5.5,7,9,10,11,12)))
v('c pair',all(paire(c,c,c,6,(5,5)) for c in(2,4,10))); v('c=101',not paire(101,101,101,6,(5,5)) and 100+101==201 and round(100/202,1)==.5)
v('mensonge',all(P[i].index(cercles({**P,i:list(r)})[i-1])>=P[i].index(cercles(P)[i-1]) for i in P for r in it.permutations(range(1,6)))); v('ex32',cercles({**P,1:[1,2,3,4,5]})==(1,3,2,5,4))
for _ in range(40): Q={i:[int(x) for x in rng.permutation(4)+1] for i in range(1,5)}; v('coeur',[y for y in it.permutations(Q) if not bloquee(Q,y)]==[cercles(Q)])
v('ex20',cercles({1:[2,1,3,4],2:[1,2,3,4],3:[1,4,2,3],4:[3,1,2,4]})==(2,1,4,3)); v('ex24b',cercles({1:[2,4,3,1],2:[3,1,2,4],3:[2,1,3,4],4:[3,1,2,4]})==(4,3,2,1)); v('ex21',cercles({i:[3,1,4,2] for i in range(1,5)})==(1,2,3,4)); v('ex24-5',cercles({1:[4,2,3,1],2:[3,1,2,4],3:[2,1,3,4],4:[3,1,2,4]})==(4,3,2,1))
rk={1:{2:0,1:1,3:2},2:{1:0,3:0,2:1},3:{2:0,3:1,1:2}}  # ex aequo
def bl(y,fort):
    for k in(1,2,3):
        for S in it.combinations((1,2,3),k):
            for z in it.permutations(S):
                d=[rk[i][b]-rk[i][y[i-1]] for i,b in zip(S,z)]
                if (max(d)<0 if fort else max(d)<=0 and min(d)<0): return True
    return False
Y=list(it.permutations((1,2,3))); v('ex22',[y for y in Y if not bl(y,0)]==[] and sorted(y for y in Y if not bl(y,1))==[(1,3,2),(2,1,3)])
v('sortes',exact([dem(c2,1,20)]*99+[[(10,10)]]*500,(5990,5990))==10 and round(10/599,3)==.017 and 50*20-990==10); v('pareils',eqv([6]*10,4)==[6]); v('controle',(6-2)+(4-0)+(7-5)+5+2==17)
pr={1:2,2:2,3:2,4:1,5:1}; v('tarif',all(cercles(P)[i-1]==next(j for j in P[i] if pr[j]<=pr[i]) for i in P))
V7=[9,8,7,5]; V=sorted([9,8,7,6,5],reverse=True); v('huitieme, 6',(V[3],V[2])==(6,7)); V=sorted([9,8,7,7.5,5],reverse=True); v('huitieme, 7,5',(V[3],V[2])==(7,7.5) and sum(V[:3])==24.5 and 9+8+7==24)
print(ok,'bons',ko,'ecarts')
