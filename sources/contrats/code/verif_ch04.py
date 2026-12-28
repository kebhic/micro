# Chapitre 4 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np, itertools
from math import sqrt
from scipy.optimize import linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
f=lambda N:2/N-1/N**2; sep=lambda N:N/sqrt(2*N-1); gp=lambda th,N:th*th*(1/N-1/(2*N*N))
v('nieme',pr([f(N) for N in(2,5,10,4,6)],[.75,.36,.19,.4375,.306]) and pr(10*gp(20,10),380)); v('rester',pr([sep(N) for N in(2,3,4,5,6,10,20)],[1.15,1.34,1.51,1.67,1.81,2.3,3.2],.01))
v('parts inegales',pr([400*(1-(s*s+(1-s)**2)/2) for s in(.5,1)],[300,200])); v('cube',pr((3*5-1)/(2*5**1.5),.626,.001))
def eff(th,share,g=0,at=None,cube=False):                 # effort par recherche directe
    A=np.linspace(0,40,400001); u=th*share*A-(A**3/3 if cube else A*A/2)
    if at is not None: u=u-g*np.maximum(at-A,0)
    return A[u.argmax()]
v('efforts',pr([eff(20,.2),eff(20,.2,6,10),eff(20,.2,6,20),eff(20,.25,5,15),eff(20,.05,1,2)],[4,10,10,10,2],.001)); G=lambda th,a,g=0,at=0:th*a-a*a/2-g*max(at-a,0)
v('pression',pr([G(20,4),G(20,10),G(20,10,6,20),G(20,10,5,15),G(20,2),G(20,20)],[72,150,90,125,38,200]))
# partages complets
def partage(tr,k,x,poche=True):
    N,n=len(tr),len(x); A=np.zeros((N,N*n))
    for j in range(N): A[j,j*n:(j+1)*n]=-np.array(tr[j],float)
    return linprog(np.zeros(N*n),A_ub=A,b_ub=-np.array(k,float),A_eq=np.tile(np.eye(n),N),b_eq=x,bounds=(None,None) if poche else (0,None)).status==0
m,c=[.4,-.4,0],[.4,0,-.4]
v('maison',not partage([[.4,-.4]]*2,[10,10],[60,20]) and partage([m,c],[10,10],[60,20,20],False)); v('trois',not partage([[.4,-.4]]*3,[10]*3,[90,30]) and partage([m,m,c],[10]*3,[90,30,30],False))
S=np.array([[30,5,12.5],[30,5,12.5],[30,20,5]]); v('trois, partage',pr(S.sum(0),[90,30,30]) and pr([S[0]@m,S[1]@m,S[2]@c],[10,10,10]))
m3,c3=[.3,-.3,0],[.3,0,-.3]; v('5',partage([m3,c3],[10,10],[60,20,20]) and not partage([m3,c3],[10,10],[60,20,20],False)); v('7',not partage([[.2,-.2],[.4,-.4]],[5,8],[40,0]) and partage([[.2,-.2],[.4,-.4]],[5,6],[40,0]))
# temoin : (bonne,muet),(bonne,Akli),(mauvaise,muet),(mauvaise,Akli)
A0=np.array([.8,0,.2,0]); A1=np.array([.4*.7,.4*.3,.6*.7,.6*.3]); M1=np.array([.4,0,.6,0]); v('8',partage([A0-A1,A0-M1],[10,10],[60,60,20,20]) and partage([A0-A1,A0-M1],[50,80],[60,60,20,20]))
rng=np.random.default_rng(2); bon=True                     # le theoreme, au hasard, contre le programme dual
for _ in range(400):
    n=3; N=int(rng.integers(2,4)); K=int(rng.integers(1,3)); p=rng.dirichlet([2]*n); x=rng.uniform(0,60,n)
    T=[[p-rng.dirichlet([2]*n) for _ in range(K)] for _ in range(N)]
    if rng.random()<.5: d=T[0]; T=[[np.array(q)*rng.uniform(.5,1) for q in d] for _ in range(N)]
    k=rng.uniform(-2,12,(N,K)); A=np.zeros((N*K,N*n)); r=0
    for j in range(N):
        for b in range(K): A[r,j*n:(j+1)*n]=-T[j][b]; r+=1
    pr1=linprog(np.zeros(N*n),A_ub=A,b_ub=-k.ravel(),A_eq=np.tile(np.eye(n),N),b_eq=x,bounds=(None,None)).status==0
    # poids y>=0 (somme 1), eta libre
    nv=N*K+n; E=[]
    for j in range(N):
        for i in range(n):
            z=np.zeros(nv); 
            for b in range(K): z[j*K+b]=T[j][b][i]
            z[N*K+i]=-1; E.append(z)
    z=np.zeros(nv); z[:N*K]=1; E.append(z); s=linprog(np.r_[-k.ravel(),x],A_eq=np.array(E),b_eq=np.r_[np.zeros(N*n),1],bounds=[(0,None)]*(N*K)+[(None,None)]*n)
    if s.status==0 and abs(s.fun)<1e-6: continue
    bon&=pr1==(s.status!=0 or s.fun>0)
v('theoreme du partage, 400 tirages',bon)
v('perte',pr([20/.4-40,.2*10,24/.4-40,26/.4-40,18/.4-40],[10,2,20,25,5])); v('tiers',pr([.4*25-10,.4*10,.4*30-10,.4*20,.4*20],[0,4,2,8,8]))
v('12',.3*30<10 and pr(10/.3+25,58.33) and pr(.2*(10/.3+25-40),3.67)); v('23',pr(.8*60+.2*20-20,32) and pr(.3*30+.05*20,10))
def equil(P,c,b):
    n=len(b); E=[]
    for a in itertools.product((0,1),repeat=n):
        k=sum(a)
        if all((P[k]-P[k-1])*b[i]>=c-1e-9 if a[i] else (P[k+1]-P[k])*b[i]<=c+1e-9 for i in range(n)): E.append(k)
    return sorted(E)
P=[.1,.2,.4,.8]; v('trois pareils',equil(P,3,[7.5]*3)==[0,3] and equil(P,3,[30.01,15.01,7.51])==[3] and equil(P,3,[30.01]*3)==[3] and 0 in equil(P,3,[29.9]*3)); v('couts',pr([.8*22.5,.8*52.5,.8*90],[18,42,72]))
v('13',equil([.2,.4,.8],4,[10,10])==[0,2] and equil([.2,.4,.8],4,[20.01,10.01])==[2] and equil([.2,.4,.8],4,[15,15])==[0,2] and pr([.8*20,.8*30,.8*40,(4/15-.2)/.2],[16,24,32,1/3])); v('14',equil([.2,.6,.8],4,[20.01]*2)==[2] and equil([.2,.6,.8],4,[20.01,10])==[1]); v('17',pr([3/.2+6/.4,6/.2+3/.4],[30,37.5]))
v('29',equil([.1,.15,.25,.45,.85],2,[40.01,20.01,10.01,5.01])==[4]); v('32',equil([.1,.4,.6,.7],3,[16]*3)==[2]*3)
bon=True                                                    # Winter au hasard : seuil exact
for _ in range(300):
    n=int(rng.integers(2,5)); D=np.sort(rng.uniform(.02,.9/n,n)); Q=np.r_[.05,.05+np.cumsum(D)]; c0=rng.uniform(1,4); b=np.sort(c0/D*rng.uniform(.85,1.3,n))[::-1]
    bon&=(equil(Q,c0,b)==[n])==bool((b>c0/D+1e-9).all())
v('theoreme de Winter, 300 tirages',bon)
def tour(P,c,b):                                            # l'un apres l'autre, vu de tous
    n=len(b)
    def go(j,k):
        if j==n: return k
        k1,k0=go(j+1,k+1),go(j+1,k); return k1 if P[k1]*b[j]-c>=P[k0]*b[j]-1e-9 else k0
    return go(0,0)
v('tour',tour(P,3,[7.5]*3)==3 and tour(P,3,[3/.7,5,7.5])==3 and tour(P,3,[4.2,5,7.5])<3 and tour(P,3,[3/.7,4.9,7.5])<3 and pr(.8*(3/.7+12.5),13.43))
v('aide',pr([.6*10,.8*15,(12-6)/.2,.8*20,(16-6)/.2],[6,12,30,16,50])); B=12.5; u=lambda own,h:(.3+.3*own+.2)*(.6+.2*h)*B-3*own-h
v('lier',u(1,1)>=max(u(0,1),u(1,0),u(0,0))-1e-9 and pr([.64*B,.09*B,(8-6)/.2,4/.34,3/.18,.36*3/.18],[8,1.125,10,11.76,16.67,6]))
v('24',pr([338,gp(26,6),gp(26,2),gp(26,3),G(26,26/6+8)],[338,103.3,253.5,187.8,244.6],.05) and pr(26-sqrt(676-400)-26/6,5.05,.01))
v('relecture',.4*15+.3*14>=10 and .4*25>=10-1e-9 and 42-18==24 and partage([A0-A1,A0-M1],[10,10],[60,60,20,20]))
print(ok,'bons',ko,'ecarts')
