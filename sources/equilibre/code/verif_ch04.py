# Chapitre 4 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np, itertools as it
from math import sqrt,log
from scipy.optimize import linprog,brentq
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
def c(n,x,y,t=.0051): v((n,x,y),bool(np.all(abs(np.asarray(x,float)-np.asarray(y,float))<=t)))
rng=np.random.default_rng(4)
P=lambda a,b,D=10:D*sqrt(a*b)
for a,b in((2,1),(3,2),(1,2),(4,1)):                       # Cauchy-Schwarz : par tirage
    X,Y=rng.dirichlet([1]*(a+b),40000)*10*a,rng.dirichlet([1]*(a+b),40000)*10*b; v('pouvoir',np.sqrt(X*Y).sum(1).max()<=P(a,b)+1e-9)
    th=rng.dirichlet([1]*(a+b)); c('atteint',sum(sqrt(t*10*a*t*10*b) for t in th),P(a,b),1e-9)
bl=lambda t,G,D=10:any(a*t+b*(D-t)<P(a,b,D)-1e-9 for a,b in G)
tous=lambda r:[(a,b) for a in range(r+1) for b in range(r+1) if a+b]
def coeur(G,D=10,n=20001): T=np.linspace(0,D,n); K=[t for t in T if not bl(t,G,D)]; return K[0],K[-1]
c('r=1',coeur(tous(1)),(0,10)); c('r=2',coeur(tous(2)),(4.14,5.86),.0055); c('r=3',coeur(tous(3)),(4.49,5.51),.0055); c('r=10',coeur(tous(10),n=4001),(4.87,5.13),.007)
tr=lambda r:10*(s:=sqrt((r-1)/r))/(1+s); c('t',[tr(r) for r in(1,2,3,10,100,4,5)],[0,4.14,4.49,4.87,4.99,4.64,4.72]); c('s',[sqrt((r-1)/r) for r in(2,3,10,100)],[.707,.816,.949,.995],.0006)
for r in(1,2,3,10,100,1000): v('vitesse',5/4/r-1e-12<=5-tr(r)<=5/r+1e-12)
v('4/5',(tr(2)*2)/10>.8); v('ex17',5-tr(13)>.1>5-tr(14)); c('ex17b',[4.9/5.1,1-(4.9/5.1)**2,1/(1-(4.9/5.1)**2)],[.961,.0769,13.005],.0006); c('ex30',5-tr(1000),.00125,.00001); c('ex32',[tr(50),50*(5-tr(50))],[4.97,1.26])
d=(P(2,1)-14)/3; A,B=4+d,6+d; f=lambda u,a,b:(u/P(a,b)*10*a,u/P(a,b)*10*b); c('contrat',[P(2,1),A,B,*f(A,2,1),*f(B,2,1)],[14.14,4.047,6.047,5.72,2.86,8.55,4.28]); c('contrat2',[sqrt(np.prod(f(A,2,1))),2*f(A,2,1)[0]+f(B,2,1)[0]],[A,20],1e-9)
v('ex1',bl(4.4,[(3,2)]) and not bl(4.5,[(3,2)])); c('ex1b',[P(3,2),3*4.4+2*5.6],[24.49,24.4]); c('ex2',[2*4.2+5.8,3*4.2+5.8,P(3,1),3*4.2+2*5.8],[14.2,18.4,17.32,24.2]); v('ex2b',[bl(4.2,[g]) for g in((2,1),(3,1),(3,2))]==[False,False,True])
d=(P(3,2)-24.4)/5; c('ex3',[d,4.4+d,5.6+d,(4.4+d)/P(3,2),(5.6+d)/P(3,2),*f(4.4+d,3,2),*f(5.6+d,3,2)],[.019,4.419,5.619,.1804,.2294,5.41,3.61,6.88,4.59])
c('fumee',log(6*3.7/25)+.2,.08); v('fumeeB',4*6.3>25)
# couturieres : m[i] metres, manteau 4 m, 12
def cout(m,x=None):
    n=len(m); g=lambda S:12*(sum(m[i] for i in S)//4); S=[s for k in range(1,n+1) for s in it.combinations(range(n),k)]
    if x is not None: return abs(sum(x)-g(range(n)))<1e-9 and all(sum(x[i] for i in s)>=g(s)-1e-9 for s in S)
    A=[[-1. if i in s else 0. for i in range(n)] for s in S]; e=lambda q:linprog(q,A_ub=A,b_ub=[-g(s) for s in S],A_eq=[[1.]*n],b_eq=[g(range(n))],bounds=[(None,None)]*n)
    if e([0]*n).status: return None
    return [(round(e([1. if j==i else 0. for j in range(n)]).fun,6),round(-e([-1. if j==i else 0. for j in range(n)]).fun,6)) for i in range(n)]
v('pair',all((cout([2]*n) is None)==(n%2==1) for n in range(2,8))); v('ex15,28',cout([2]*4)==[(6,6)]*4 and cout([2]*6)==[(6,6)]*6); v('ex14',cout([4,2,2])==[(12,12),(0,12),(0,12)]); v('ex10',cout([3]*3,(8,8,8)) and cout([3]*3,(0,12,12)) and not cout([3]*3,(0,0,24)))
for x in((4,4,4),(6,6,0),(7,0,5),(0,4,8)): v('ronde',sum(x)==12 and not cout([2]*3,x))
c('101',600/101,5.94); v('ex13',4*24<5*24)
# emplois du temps
em=lambda n,E:all(abs(sum(d for S,d in E if i in S)-1)<1e-12 for i in range(1,n+1))
v('emploi',em(3,[(s,.5) for s in it.combinations((1,2,3),2)]) and em(4,[(s,1/3) for s in it.combinations(range(1,5),3)]) and em(4,[((1,2,3),2/3),((1,4),1/3),((2,4),1/3),((3,4),1/3)]) and em(5,[((i,i%5+1),.5) for i in range(1,6)]))
v('ex12',20**2+1==401 and 19**2==361 and 2*10**2==200)
# le ble : A u=y (10,10) ; B u=x+2 racine(y) (10,0)
v('ble',all(not(a>=1 and 10*a>10*a) for a in range(5)))
# lampe : groupes, par tirage
for n in(3,12):
    for _ in range(400):
        q=rng.dirichlet([rng.choice([.3,1,5])]*n)*12*(1+.0); q=q+rng.choice([0,1])*(lambda z:z-z.mean())(rng.normal(0,1,n)); s=np.sort(q)
        bloque=(q>5+1e-9).any() or any(s[-k:].sum()>12+1e-9 for k in range(1,n)); v('lampe',bloque==(not((q>=-1e-9).all() and (q<=5+1e-9).all())))
v('lampe 5 5 2',5+5+2==12 and 12>10); 
def born(val,K=12): n=len(val); e=lambda s:linprog([s]+[0]*(n-1),A_eq=[[1]*n],b_eq=[K],bounds=[(0,x) for x in val]).x[0]; return e(1),e(-1)
v('ex21,22,29',born([5]*3)==(2,5) and born([5]*12)==(0,5) and born([8,3,3])==(6,8) and born([5,5],10)==(5,5))
c('syndicat',coeur([(a,b) for a in(0,2) for b in range(3) if a+b]),(4.14,10),.0055); c('ex23',coeur([(2,0),(0,2),(2,2)]),(0,10))
c('ex25,26,31',[P(4,1),20-P(1,2),P(2,1)-10],[20,5.86,4.14])
# synthese
c('24.2',coeur(tous(2),12),(4.97,7.03),.006); p=brentq(lambda p:18+12/p-36,.1,3); eE,mE=sqrt(24),sqrt(54); c('24.3',[p,12*p/2/p,12*p/2,6/p,eE,mE,3*eE+2*mE,P(3,2,12)],[2/3,6,4,9,4.90,7.35,29.39,29.39])
def c24(G): E=np.linspace(0,P(3,2,12)/3,20001); m=(P(3,2,12)-3*E)/2; k=np.all([a*E+b*m>=P(a,b,12)-1e-9 for a,b in G],0); return E[k][0],E[k][-1]
F=[(a,b) for a in range(4) for b in range(3) if a+b]; c('24.4',c24(F),(4.55,5.39),.006); c('24.5',c24([g for g in F if g[0] in(0,3)]),(4.06,9.80),.006); c('24 t',[c24([(2,1)])[0],c24([(3,1)])[0],c24([(1,2)])[1],c24([(1,1)])[1],P(2,1,12),P(3,1,12)],[4.55,4.06,6.21,5.39,16.97,20.78],.006)
c('gaspi',sqrt(24),4.90); L=[(10,9),(9,8),(8,7),(7,6),(6,5),(10,8)]; c('menace',[[4.8*a+5.2*b,P(a,b)] for a,b in L],[[94.8,94.87],[84.8,84.85],[74.8,74.83],[64.8,64.81],[54.8,54.77],[89.6,89.44]]); v('menace2',[bl(4.8,[g]) for g in L]==[True]*4+[False]*2 and min(a+b for a,b in tous(10) if bl(4.8,[(a,b)]))==13)
def tau(x,M=30): return max([M*x[0],M*x[1]]+([(10+M)/2] if min((10+M)/2-M*x[0],(10+M)/2-M*x[1])>=-1e-9 else []))
v('preuve',tau((.5,.5))==20 and tau((1,0))==30 and [abs(tau((x,1-x))-20)<1e-9 for x in(.3,1/3,.5,2/3,.7)]==[False,True,True,True,False]); v('18',3*.5*12==18)
c('foule',[tr(100),10-tr(100)],[4.99,5.01]); c('syndicat 10',coeur([(a,b) for a in(0,10) for b in range(11) if a+b],n=4001),(4.87,10),.007)
print(ok,'bons',ko,'ecarts')
