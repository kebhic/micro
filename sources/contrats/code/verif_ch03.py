# Chapitre 3 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np
from math import exp,log,sqrt
from scipy.optimize import linprog, minimize
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
def jours(paie,T=10,p=.6,q=.3,c=3.):
    V=[None]*(T+1); W={}; V[0]=[paie(n) for n in range(T+1)]
    for t in range(1,T+1):
        V[t]=[]
        for n in range(T-t+1):
            D=V[t-1][n+1]-V[t-1][n]; W[t,n]=(p-q)*D>=c-1e-9; V[t].append(V[t-1][n]+max(q*D,p*D-c))
    d={0:1.}; j=0
    for t in range(T,0,-1):
        e={}
        for n,m in d.items():
            s=p if W[t,n] else q; j+=m*W[t,n]; e[n+1]=e.get(n+1,0)+m*s; e[n]=e.get(n,0)+m*(1-s)
        d=e
    return j,sum(n*m for n,m in d.items()),sum(paie(n)*m for n,m in d.items()),W,V
v('part',pr(jours(lambda n:10*n)[:3],[10,6,60])); A=jours(lambda n:100*(n>=6)); v('100',pr(A[:3],[8.2,5.5,62.9],.05)); v('80',pr(jours(lambda n:80*(n>=6))[:3],[8,5.4,49.7],.05))
carte={1:[0],2:[0,1],3:[0,1,2],4:[0,1,2,3],5:[1,2,3,4],6:[2,3,4],7:[2,3,4,5],8:[3,4,5],9:[4,5],10:[5]}
v('carte',all([n for n in range(j) if A[3][11-j,n]]==carte[j] for j in carte)); v('3',pr([A[4][t][5] for t in(1,2,3,4)],[57,79.8,88.9,92.6],.05) and not A[3][5,5])
v('seuil toujours des jours perdus',all(not all(jours(lambda n,K=K:1e4*(n>=K),T=T)[3].values()) for T in(2,3,5) for K in range(1,T+1)))
B=65/3; b=jours(lambda n:B*(n>=2),T=2); v('1',pr(b[:3],[1.6,1.08,7.8]) and jours(lambda n:(B-.01)*(n>=2),T=2)[0]<1.6); v('2',pr(jours(lambda n:9*n)[:3],[0,3,27]))
def jour(p,q,c,r):
    z=np.linalg.solve([[p,1-p],[q,1-q]],[exp(-r*c),1]); m=-np.log(z)/r; return m,p*m[0]+(1-p)*m[1],z
m,C,z=jour(.6,.3,3,.1); v('un jour',pr(m,[9.28,-2.30]) and pr(C,4.65) and pr(z,[.395,1.259],.001) and pr([10*m[1],m[0]-m[1],10*C],[-23.0,11.6,46.5],.05))
v('deux jours',pr([2*m[0],m.sum(),2*m[1]],[18.6,7.0,-4.6],.05))
def libre(T2=2,r=.1,p=.6,q=.3,c=3.):               # deux jours, trois efforts possibles exclus : tous les contrats
    e=exp(r*c); f=lambda x,i,h:(lambda s,z:(s*z[0]+(1-s)*z[1])*(e if h else 1))(p if h else q,np.exp(-r*np.array(x[2*i:2*i+2])))
    K=[{'type':'ineq','fun':lambda x,i=i:f(x,i,0)-f(x,i,1)} for i in(0,1)]+[{'type':'ineq','fun':lambda x:1-e*(p*f(x,0,1)+(1-p)*f(x,1,1))},{'type':'ineq','fun':lambda x:q*f(x,0,1)+(1-q)*f(x,1,1)-e*(p*f(x,0,1)+(1-p)*f(x,1,1))}]
    return minimize(lambda x:p*p*x[0]+p*(1-p)*(x[1]+x[2])+(1-p)**2*x[3],[20,8,8,0],constraints=K,method='SLSQP',options={'ftol':1e-13,'maxiter':900}).x
v('deux jours, tous les contrats',pr(libre(),[2*m[0],m.sum(),m.sum(),2*m[1]],.01))
S,E=400/9,100/9; v('racine',pr([sqrt(2*S),sqrt(S+E),sqrt(2*S)-sqrt(S+E),sqrt(S+E)-sqrt(2*E)],[9.43,7.45,1.97,2.74])); v('9',pr((sqrt(S+E)+10/3)**2-S,71.9,.05))
v('5',pr(-10*log((exp(-1)+1)/2),3.80) and pr(((sqrt(15)+sqrt(5))/2)**2,9.33)); m2,C2,z2=jour(.5,.2,2,.2); v('6',pr(m2,[10.57,-.99]) and pr(C2,4.79) and pr(z2,[.121,1.220],.001))
# parier
def corde(x,w): return np.array([-linprog(-np.array(w,float),A_eq=[np.ones(len(x)),x],b_eq=[1,t]).fun for t in x])
a,b=np.array([.2,.3,.5]),np.array([.5,.3,.2]); X=np.array([0,50,100.])
h=corde(X,[0,0,10]); v('corde',pr(h,[0,5,10]) and pr(a@h,6.5)); v('10',pr(corde([0,10,20,30],[0,0,12,12]),[0,6,12,12])); v('28',pr(corde([0,40,100],[0,2,20])[1],8))
v('11',pr(corde([20,60,120],[0,6.3,66.3])[1],26.5,.03) and pr(.6*20+.4*53.7,33.5,.03)); v('12',pr((a-b)@[0,10,10],3) and pr(a@[0,10,10],8)); v('13',pr(.1*a@[20,60,120],8.2) and pr(.1*a@[0,40,100],6.2))
rng=np.random.default_rng(3); bon=True
for _ in range(1500):                               # theoreme du pari, contrats au hasard
    w=np.r_[rng.uniform(0,3),rng.uniform(0,25,2)]; h=corde(X,w)
    if (a-b)@h>=3: bon&=a@h>=6.5-1e-7
v('theoreme pari',bon)
# garantie
P=np.array([.2,.6,.2])
def G(w,A,x=X):
    w=np.array(w,float); U=max(np.dot(p,w)-c for p,c in A); return linprog(x-w,A_ub=[-w],b_ub=[-U],A_eq=[np.ones(len(x))],b_eq=[1]).fun
K=[(P,2.)]; v('garanties',pr([G([0,0,20],K),G([0,10,10],K),G(.2*X,K),G([0,5,30],K),G(.5*X,K)],[8,24,32,16.3,23],.04)); v('15',pr(G([7,7,7],K),-7)); v('18',pr(G(3+.2*X,K),29))
bon=True
for _ in range(1500):
    n=int(rng.integers(3,6)); x=np.r_[0,np.sort(rng.uniform(5,100,n-1))]; A=[(rng.dirichlet(np.ones(n)),rng.uniform(.5,15)) for _ in range(int(rng.integers(1,4)))]; w=rng.uniform(0,40,n)*rng.integers(0,2,n)
    if w.max()==0: continue
    best=max([0]+[(sqrt(p@x)-sqrt(c))**2 for p,c in A if c<p@x]); bon&=G(w,A,x)<=best+1e-6
v('theoreme de Carroll, 1500 tirages',bon)
g=lambda al,m,c:(1-al)*(m-c/al); r=lambda m,c:(sqrt(c/m),(sqrt(m)-sqrt(c))**2)
v('deux facons',pr(r(80,10),[.35,33.4],.05) and pr(G(.3536*X,K+[(np.array([.1,.2,.7]),10.)]),33.4,.05)); v('terres',pr([r(50,c)[1] for c in(1,2,4.5,8)],[36.9,32,24.5,18],.05) and pr([g(.2,50,c) for c in(1,2,4.5,8)],[36,32,22,8]))
v('erreur',pr(50*(.2-.3)**2/.2,24.5-22) and pr([49-g(t,100,9) for t in(.25,.15,.45)],[1,15,5])); v('16',pr(r(80,5),[.25,45])); v('32 %',pr(sqrt(.1),.32))
v('semence',pr([45/5,33/5,9/33-3/11,12/48],[9,6.6,0,.25])); v('21',pr(r(50,3.25),[.255,27.8],.05))
v('23',pr([a@[0,0,10]-3,b@[0,0,10],a@X*.1-3,b@X*.1,.3*90,.9*(a@X)],[2,2,3.5,3.5,27,58.5]))
Y=np.array([0,60,120.]); Q=np.array([.25,.5,.25]); V=[(Q,2.4)]; v('24',pr(r(60,2.4),[.2,38.4]) and pr([G([0,8,8],V,Y),G([0,0,20],V,Y)],[23.4,13]) and pr(r(90,10),[1/3,40]) and pr(g(.2,90,10),32) and pr([12-2.4,18-10,20-2.4,30-10,.8*60,90*2/3],[9.6,8,17.6,20,48,60]))
v('26-27',pr([10*m[1]+7*(m[0]-m[1]),10*C+20],[58.1,66.5],.05))
u=jours(lambda n:30*(n>=1),T=2); v('avant',pr(u[0],1.4) and pr(u[4][1][0],15)); E=exp(-.6); v('trop',pr([E,2-E,(E-.4*(2-E))/.6],[.549,1.451,-.05]) and pr(-log(.8/1.4)/3,.1865,.001)); v('semblant',pr([50-8,.6*40,.6*10,.6*10],[42,24,6,6]))
q=jours(lambda n:100*(n>=4)); print('32 :',[round(t,2) for t in q[:3]])
print(ok,'bons',ko,'ecarts')
