# Chapitre 1 : chaque nombre du texte, recalcule. Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import minimize_scalar, brentq
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(x-y)<=(t or .5*10**-d*1.02+1e-9): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-11}).x
def eq(a,b,d,n,k):                      # equilibre de vendeurs semblables, par reponses successives
    p=[k+5.]*n
    for _ in range(400):
        for i in range(n):
            s=sum(p)-p[i]; p[i]=mx(lambda x:(x-k)*(a-b*x+d*s),k,k+500)
    return p
def test(a,b,d,n,k,p,G,h):              # profit par vendeur du groupe apres la hausse
    P=[p*(1+h) if i in range(G) else p for i in range(n)]
    return np.mean([(P[i]-k)*(a-b*P[i]+d*(sum(P)-P[i])) for i in range(G)])
crit=lambda h,m:100*h/(h+m)
c('parts',[100*90/100,100*90/200,100*90/1800],[90,45,5]); c('six',[3/6,1/6,2/6,4/6],[.5,.17,.33,.67])
cars=(120,2,1,2,30); p=eq(*cars)[0]; c('cars',[p,120-p,30*(120-p),(p-30)/p,p/(120-p)*2],[60,60,1800,.5,2],1e-4)
c('pharm',[1/.8],[1.25]); c('test',[test(*cars,60,1,.05),test(*cars,60,2,.05)],[1782,1881])
M=(205,4,.5,4,30); p=eq(*M)[0]; c('moulin eq',[p,205-4*p+1.5*p],[50,80],1e-4)
c('moulins',[test(*M,50,k,h) for h in(.05,.1,.2) for k in(1,2,3,4)],[1575,1603,1631,1659,1500,1563,1625,1688,1200,1350,1500,1650],.51)
c('tableau',[crit(h,m) for h in(.05,.1) for m in(.2,.4,.6,.8)],[20.0,11.1,7.7,5.9,33.3,20.0,14.3,11.1])
c('village',[crit(.05,.25),12*92,10*100],[16.7,1104,1000]); c('verif',[crit(.05,.5),50*1,.5/4*100,crit(.05,.4),crit(.1,.4),crit(.2,.4),25,37.5],[9.1,50,12.5,11.1,20,33.3,25,37.5])
# theoreme du report contre le calcul direct, sur des vendeurs semblables tires au sort
g=np.random.default_rng(1); bad=0
for _ in range(400):
    n=int(g.integers(2,7)); b=g.uniform(1,5); d=g.uniform(.02,.95)*b/(n-1); k=g.uniform(5,40); a=g.uniform(1.2,6)*k*b
    P=(a+b*k)/(2*b-(n-1)*d); 
    if a-b*P+(n-1)*d*P<=0 or P<=k: continue
    m=(P-k)/P; h=g.uniform(.01,.3); G=int(g.integers(1,n+1)); D=(G-1)*d/b
    passe=test(a,b,d,n,k,P,G,h)>test(a,b,d,n,k,P,G,0)
    if abs(D-h/(h+m))>1e-6: bad+=(passe!=(D>h/(h+m)))
c('theoreme',[bad],[0])
c('avocat',[crit(.05,.8),1.25*5*.7],[5.9,4.4])
pm=mx(lambda x:(x-30)*(120-x),30,120); c('entente',[pm,45*45,78.75,48.75,41.25,48.75*41.25,100*(75/60-1)],[75,2025,78.75,48.75,41.25,2010.9,25],.06)
# cellophane : aucun groupe contenu dans G ne passe, demandes tirees au sort
bad=0
for _ in range(100):
    n=4; A=g.uniform(50,150,n); B=-g.uniform(0,.5,(n,n)); np.fill_diagonal(B,0); np.fill_diagonal(B,-B.sum(1)-B.sum(0)+1); k=g.uniform(5,15,n)
    q=lambda p:A-B@p; Gp=[0,1,2]; p=np.full(n,40.)
    S=B[np.ix_(Gp,Gp)]; r=A[Gp]-B[Gp,3]*p[3]; p[Gp]=np.linalg.solve(S+S.T,r+S.T@k[Gp])
    if (p[Gp]<=k[Gp]).any() or (q(p)[Gp]<=0).any(): continue
    from itertools import combinations
    for z in(1,2,3):
        for H in combinations(Gp,z):
            H=list(H); P=p.copy(); P[H]*=1.03; bad+=((P-k)*q(P))[H].sum()>((p-k)*q(p))[H].sum()+1e-9
c('prop cellophane',[bad],[0])
hh=lambda *s:sum(x*x for x in s)
c('hhi',[hh(*[.25]*4),hh(.7,.1,.1,.1),.45**2+3*.15**2,1/.52],[.25,.52,.27,1.9]); c('trois prix',[(120-30)/3,120-60,100*30/60,100*45/75],[30,60,50,60])
def cour(A,c1,c2):
    x=y=1.
    for _ in range(300): x=max(0,(A-c1-y)/2); y=max(0,(A-c2-x)/2)
    P=A-x-y; return x,y,P,hh(x/(x+y),y/(x+y)),(P-c1)*x+(P-c2)*y
c('usine',cour(120,30,30),[30,30,60,.5,1800],1e-6); c('usine2',cour(120,15,30),[40,25,55,.53,2225]); c('ex19',cour(120,0,30),[50,20,50,.59,2900])
c('dent',[2400/2,3960/3,1200/800,1320/1200,100*(1-800/1200)],[1200,1320,1.5,1.1,33.3])
v=lambda n:n/(n+1)**2; c('cournot',[v(n)/v(n+1) for n in(1,2,3,4)],[1.125,1.185,1.172,1.152]); c('formule',[n*(n+2)**2/(n+1)**3-v(n)/v(n+1) for n in range(1,9)],[0]*8,1e-12)
T=[(42.42,31.64,25.94),(43.01,31.57,25.42),(29.52,33.15,37.33)]; c('arpce',[hh(*t) for t in T],[3473,3493,3364],.9); c('sommes',[sum(t) for t in T],[100,100,100],.011)
A=np.array([23280698,17361131,14232531]); c('arpce2',[*(100*A/A.sum()),A.sum()/1e6],[42.42,31.64,25.94,54.9],.03); c('ex18',[hh(.4242,.3164,.2594),1/hh(.4242,.3164,.2594)],[.347,2.88])
c('dupont',[.75*20],[15]); c('boul',[crit(.1,.5)],[16.7])
c('ex1',[12/40,8/40],[.3,.2]); c('ex2',[1/.25,40/.75,80-40/.75],[4,53.3,26.7]); c('ex4',[eq(120,2,1,2,36)[0]],[64],1e-4)
f=lambda x:(x-30)*(120-x); c('ex5',[f(66),f(72),f(96),f(90)],[1944,2016,1584,1800]); c('ex7',[crit(.05,.3)],[14.3]); c('ex8',[.5*.5/(2*.5)],[.25])
c('ex9',[12*80,12*94],[960,1128]); c('ex10',[33*54,30*63,33*54+30*63],[1782,1890,3672]); c('ex11',[crit(.05,.2),crit(.05,.6)],[20,7.7]); c('ex12',[3*5*.7],[10.5])
c('ex13',[f(70),f(73.5),f(84)],[2000,2022.75,1944]); r=brentq(lambda p:f(1.05*p)-f(p),62,75); c('ex14',[r,100*(75/r-1)],[73.2,2.5],.06)
c('ex16',[hh(.4,.3,.2,.1),hh(.4,.3,.3)],[.30,.34]); c('ex17',[hh(.3,.25,.2),hh(.3,.25,.2,.2,.05)],[.1925,.235]); c('ex21',[750/600,800/750,100*(1-1/1.25),100*(1-750/800)],[1.25,1.07,20,6],.26)
Q=(100,3,1,3,20); p=eq(*Q)[0]; c('min',[p,100-p,(p-20)*(100-p)],[40,60,1200],1e-3); c('min3',[test(*Q,40,1,.1),test(*Q,40,2,.1)],[1152,1248]); c('min4',[mx(lambda x:(x-20)*(100-x),20,100),1600,46*34],[60,1600,1564],1e-4)
x=y=40.
for _ in range(300): x=mx(lambda t:(t-20)*(100-2*t+y),20,200); y=mx(lambda t:(t-20)*(100-3*t+2*x),20,200)
a,b=100-2*x+y,100-3*y+2*x; c('min5',[x,y,(x-20)*a,(y-20)*b,100*2*a/(2*a+b),100*(x/40-1),100*(y/40-1)],[45.5,41.8,1296,1428,61,14,5],.51)
c('ex',[crit(.05,.2),1/.1,hh(*[.2]*5),eq(120,2,1,2,45)[0],crit(.1,.5),hh(.6,.4),1/.52,1500/1000],[20,10,.2,70,16.7,.52,1.92,1.5],.05)
print(ok,'bons,',ko,'ecarts')
