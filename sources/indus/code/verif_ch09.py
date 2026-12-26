# Chapitre 9 : chaque nombre du texte, recalcule sans les formules du texte. Lancer depuis le dossier du volume.
import numpy as np, itertools
from scipy.optimize import brentq
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(x-y)<=(t or .5*10**-d*1.02+2e-6): ok+=1
        else: ko+=1; print('ECART',n,x,y)
N=6000
def tient(d,n,l=1,g=1.):                         # annee par annee
    x=d*g; k=np.arange(N); return (x**k).sum()/n-(x**k[:l]).sum()
def s(n,l=1,g=1.): return brentq(lambda d:tient(d,n,l,g),.01,min(.995,.995/g))
c('seuils',[s(2),s(2,2),s(4),s(4,2),s(2,1,.9),s(2,1,1.1),s(3),s(6),s(2,3),s(2,1,.8),s(5,2),s(2,1,1.2)],[.5,.707,.75,.866,.556,.455,.667,.833,.794,.625,.894,.417])
c('mois',[brentq(lambda d:.5-(1-d**.5),.01,.99)],[.25]); c('combien',[max(n for n in range(1,40) if tient(d,n)>=-1e-9) for d in(.8,.85,.75)],[5,6,4])
g=lambda d,x:sum(d**k*x for k in range(3000))
c('defense',[g(.8,10),3*g(.8,10),g(.8,40)-40],[50,150,160],1e-6); c('ex6',[g(.75,15),3*g(.75,15),g(.75,60)-60],[60,180,180],1e-6)
c('inegal',[brentq(lambda d:p/(1-d)-1,.01,.99) for p in(.6,.4)],[.4,.6])
# deux marches : toutes les dates de tricherie possibles sur 6 ans
def lie(d,l,n=2):
    best=0
    for a,b in itertools.product(range(7),repeat=2):
        if a==b==0: continue
        fin=min([x for x in(a and a+1,b and b+l) if x]); best=max(best,sum(d**(t-1)*((1. if a==t else 1/n)+(1. if b and b<=t else 1/n)) for t in range(1,fin))+0)
        # apres fin : rien. avant la premiere tricherie : la part normale
    return 2/n/(1-d)-best
c('contact',[brentq(lambda d:lie(d,l),.3,.95) for l in(1,2,3)],[.5,.640,.725]); c('ex7',[brentq(lambda d:lie(d,1,3),.3,.95)],[.667])
c('reserve',[.5/.35-1,1.65-.5/.35,.65*(.5/.35-1),.5/.38-1,1.62-.5/.38,.62*(.5/.38-1)],[.429,.221,.279,.316,.304,.196])
# bonnes annees : rabotage
def K(d,h=2.,w=.5):
    b,H=1.,h
    for _ in range(4000): V=d/(1-d)*((1-w)*b+w*H)/2; b,H=min(1,2*V),min(h,2*V)
    return b,H
se=lambda h,w=.5:brentq(lambda d:K(d,h,w)[1]-h*(1-1e-6),.5005,.75)
c('cycle',[se(2),se(3),se(4),se(2,.25)],[.571,.6,.615,.615]); c('K',[*K(.55),*K(.48),K(.55)[1]/2,K(.55,3.)[1],round(K(.55,3.)[1]/3,2),K(.52)[1],K(.52)[1]/2],[1,1.571,0,0,.786,1.571,.52,1.182,.591],.0006)
px=lambda f:brentq(lambda p:(p-40)*(100-p)-900*f,40,70); c('prix',[px(K(.55)[1]/2),900*K(.55)[1]/2,1-px(K(.55)[1]/2)/70,px(K(.52)[1]/2),900*K(.52)[1]/2],[56.1,707,.20,50.8,531.8])
def dang(m): return [brentq(lambda d:sum(d**k*m[(i+k)%len(m)] for k in range(1,2500))-m[i],.05,.98) for i in range(len(m))]
c('chute',dang([1,1,2,2]),[.424,.346,.560,.611]); c('ex13',dang([1,2,3,2]),[.313,.449,.621,.548])
# prix caches : iteration de la valeur, puis meilleur ecart
def V(d,a,T):
    v=0.
    for _ in range(500): v=(1-a)*(.5+d*v)+a*d**(T+1)*v
    return v
def T0(d,a): return next((T for T in range(1,150) if V(d,a,T)>=(1-a)+d**(T+1)*V(d,a,T)-1e-12),None)
p=lambda d,a:V(d,a,T0(d,a))*(1-d)/.5
c('guerre',[T0(.8,.1),V(.8,.1,2),p(.8,.1),V(.8,.1,400)*.2/.5,T0(.8,.2),p(.8,.2),.8**4,T0(.6,.2) is None,T0(.9,.1),V(.9,.1,2),p(.9,.1),T0(.7,.28),T0(.95,.3)],[2,1.967,.79,.64,3,.58,.410,1,2,3.843,.77,11,3])
for d in(.6,.7,.8,.9):
    m=max(a for a in np.arange(.01,.6,.002) if T0(d,a)); c('max',[m],[1-1/2/d],.006)
for d,a in itertools.product((.7,.8,.9),(.1,.2)): c('courte',[T0(d,a) is None or all(V(d,a,T)<V(d,a,T0(d,a)) for T in range(T0(d,a)+1,30))],[1])
def temps(a,T,n=400000):
    r=np.random.default_rng(3); w=G=0
    for u in r.random(n):
        if w: w-=1; G+=1
        elif u<a: w=T
    return G/n
c('temps',[temps(.1,2),temps(.2,3),temps(.28,11)],[.167,.375,.755],.006); c('stat',[1000*(.9-p(.8,.1)),1000*p(.8,.1)],[113,787])
# quotas : meilleures reponses numeriques
def quotas(n,R,k=1.):
    x=np.full(n,R/n/2)
    G=np.linspace(0,R,24001)
    for _ in range(80):
        for i in range(n): o=x.sum()-x[i]; b=G[np.argmax(R*G/(G+o)-k*G)]; x[i]=.5*x[i]+.5*b
    return x.sum()*k,R*x[0]/x.sum()-k*x[0]
c('quotas',[*quotas(4,1200),*quotas(3,900),*quotas(5,1000)],[900,75,600,100,800,40],1.)
def tour(n): return brentq(lambda d:sum(d**(n-1+n*k) for k in range(2000))-1,.3,.95)
c('tour',[tour(n) for n in(2,3,4,5)],[.618,.755,.819,.857]); c('sort',[brentq(lambda d:d/(1-d)/n-1,.1,.95) for n in(2,3,4)],[.667,.75,.8]); c('plus dur',[tour(n)>1-1/n for n in range(2,12)],[1]*10)
# clemence : valeurs par iteration
def S(A,a=.3,q=.3,d=.8,g=50):
    v=0.
    for _ in range(250): v=g+(1-a)*d*v+a*(q*-A+(1-q)*d*v)
    return v
def U(A,r,a=.3,d=.8,g=50):
    v=0.
    for _ in range(250): v=g+(1-a)*d*v-a*(r*A+A)/2
    return v
c('S',[S(240),.56*S(240),U(240,0),S(150),S(260),U(260,0)],[104.4,58.5,31.8,134.2,97.8,25.0]); par=lambda A,r,**k:-r*A>-.3*A+.56*S(A)
c('parle',[par(240,0),par(240,.5),par(150,0),par(240,.055),par(240,.058)],[1,0,0,1,0]); c('bornes',[brentq(lambda A:.3*A-.56*S(A),50,400),brentq(lambda A:S(A)-100,50,400),.3-.56*S(240)/240],[212,253,.056])
c('naitre',[S(800,.05,.9),U(800,0,.05),.9*800,800/2],[59.3,125,720,400])
c('secretaire',[brentq(lambda w:sum(.8**k*(100-w/4) for k in range(3000))-400,0,399)],[80],1e-6); c('ex22',[.3*120,.3*1000,.3*2000],[36,300,600])
s3=lambda A:S(A,.2,.25,.8,100); c('ex24',[30*10000,.8**2,brentq(lambda A:s3(A)-300,1,2000),brentq(lambda A:.25*A-.75*.8*s3(A),1,2000)],[300000,.64,560,667])
print(ok,'bons,',ko,'ecarts')
