# Nombres du plan du chapitre 6, recalcules sans les formules du texte
import numpy as np
from scipy.optimize import minimize_scalar
ok=ko=0
def c(n,v,a,t=.004):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(x-y)<=t*max(1,abs(y)): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}).x
# prix 120-Q ; capacite 30 l'unite, produire 0 ; l'entrant paie les deux
def apres(K,w=0,r=30):                         # K deja payee : meilleures reponses
    x=y=20.
    for _ in range(300):
        g=lambda z:z*(120-z-y)-w*z-r*max(0,z-K); x=.5*x+.5*mx(g,0,120); y=.5*y+.5*mx(lambda z:z*(120-z-x)-(w+r)*z,0,120)
    return x,y,x*(120-x-y)-w*x-r*max(x,K),y*(120-x-y)-(w+r)*y
c('Cournot',apres(0),[30,30,900,900]); c('50',apres(50),[50,20,1000,400]); A=apres(70); print('70',A); c('70',A[:2],[50,20])
c('45',apres(45),[45,22.5,1012.5,506.25]); best=max((apres(k)[2],k) for k in np.arange(20,75,1.)); c('accueillir',best,[1012.5,45],.03)
mono=lambda K:mx(lambda q:q*(120-q)-30*max(q-K,0),0,120)
for K,q,pr in((45,45,2025),(50,50,2000)): z=mono(K); c('seul',[z,z*(120-z)-30*max(z,K)],[q,pr])
# cout d'entree : trois regimes
def choix(F):
    out=[]
    for K in np.arange(20,75,.5):
        x,y,a,b=apres(K); 
        if b<F+1e-3: z=mono(K); out.append((z*(120-z)-30*max(z,K),K,0))
        else: out.append((a,K,1))
    return max(out)
print([ (F,)+choix(F) for F in(300,405,450,520)])
# prix qui se rapprochent ou non : rue t=20, cout 30 ; le premier abaisse son cout de 6
def rue(c1,c2=30,t=20):
    p=q=50.
    for _ in range(300): p=mx(lambda z:(z-c1)*min(1,max(0,.5+(q-z)/(2*t))),c1,q+t-1e-6); q=mx(lambda z:(z-c2)*min(1,max(0,.5+(p-z)/(2*t))),c2,p+t-1e-6)
    x=.5+(q-p)/(2*t); return p,q,100*(p-c1)*x,100*(q-c2)*(1-x)
c('rue',rue(24),[46,48,1210,810]); c('gain si q fixe',[100*max((z-24)*(.5+(50-z)/40) for z in np.arange(30,60,.01))],[1322.5])
def cour(c1,c2=30):
    x=y=30.
    for _ in range(200): x=mx(lambda z:z*(120-c1-z-y),0,120); y=mx(lambda z:z*(120-c2-z-x),0,120)
    return x,y,x*x,y*y
c('Cournot cout',cour(24),[34,28,1156,784]); c('si y fixe',[((120-24-30)/2)**2],[1089])
# prix qui parle : prix 120-q, couts 20 ou 40, entrant 40, entree 500
m=lambda k:((120+k)/2,((120-k)/2)**2); c('mono',m(20)+m(40),[70,2500,80,1600]); L=cour(20,40); H=cour(40,40); c('apres entree',[L[2],L[3],H[2],H[3]],[1600,400,711.1,711.1])
P=np.arange(20,120,.01); imite=(P-40)*(120-P)+1600>=1600+H[2]; veut=(P-20)*(120-P)+2500>=2500+L[2]; S=P[(~imite)&veut&(P<80)]; c('separation',[S.max(),S.min(),(S.max()-20)*(120-S.max())],[50.18,40,2107],.004); c('melange',[(500-400)/(711.1-400)],[.321])
# PME privees, Algerie (bulletins statistiques n. 30 a 42) : debut, creations, radiations, reactivations, fin
P={2016:(934037,108538,34471,14127,1022231),2017:(1022231,73314,34972,13663,1074236),2019:(1141602,57642,20550,14402,1193096),2020:(1193096,43558,17297,11487,1230844),2021:(1230844,57129,14508,12675,1286140),2022:(1286140,80531,19179,12088,1359580)}
for a,(d,e,r,v,f) in P.items(): c('PME',[d+e-r+v],[f],0); print(a,round(100*e/d,1),round(100*r/d,1))
print(ok,'bons,',ko,'ecarts')
