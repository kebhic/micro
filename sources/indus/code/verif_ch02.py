# Chapitre 2 : chaque nombre du texte, recalcule. Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(x-y)<=(t or .5*10**-d*1.02+1e-9): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-11}).x
def rue(a,b,t=20,c1=30,c2=30,N=100):
    X=np.array([a,1-b]); 
    def s(p,q):                                   # client qui hesite, par dichotomie sur les totaux
        f=lambda x:p+t*(x-X[0])**2-q-t*(x-X[1])**2
        if f(1)<=0: return 1.
        if f(0)>=0: return 0.
        lo,hi=0.,1.
        for _ in range(55):
            m=(lo+hi)/2; lo,hi=(m,hi) if f(m)<0 else (lo,m)
        return lo
    p,q=c1+3.,c2+3.
    for _ in range(45):
        p=mx(lambda z:(z-c1)*s(z,q),c1,q+t*(1-a-b)*(1-a+b)); q=mx(lambda z:(z-c2)*(1-s(p,z)),c2,p+t*(1-a-b)*(1+a-b))
    x=s(p,q); return p,q,x,(p-c1)*N*x,(q-c2)*N*(1-x),s
S=rue(0,0)[5]
T=lambda P,t=20,N=100,e=2:N*t*quad(lambda x:min(abs(x-y) for y in P)**e,0,1,points=sorted({.5,*[min(max(y,1e-9),1-1e-9) for y in P]}))[0]
c('sucre',[50+20*.16,48+20*.36],[53.2,55.2]); c('hesite',[S(50,46),1-S(50,46)/.5,1-(.5-4/80)/.5],[.4,.2,.1])
c('huit',[1.5/4],[.375]); c('trajets',[T([.5]),T([0,1]),T([.25,.75]),T([0,1])/T([.25,.75])],[166.7,166.7,41.7,4])
g=np.linspace(0,1,41); c('minimum',[min(T([x,y]) for x in g for y in g if x<=y)],[41.7])
R=rue(0,0); c('bouts',R[:5],[50,50,.5,1000,1000],1e-3); R=rue(.25,.25); c('quarts',R[:5],[40,40,.5,500,500],1e-3)
R=rue(.25,0); c('avance',[R[0],100*R[2],R[3],1.25/2,62.5*20,R[1]],[46.25,54.2,880,.625,1250,43.75]); 
G=np.linspace(0,.48,9); bad=0
for b in(0,.15,.3,.45):
    P=[rue(a,b)[3] for a in G if a+b<.97]; bad+=sum(np.diff(P)>0)
c('theoreme 1',[bad],[0])
def ligne(a,t=10,k=30,N=100):                     # trajet proportionnel, meilleur ecart face a k+t
    X=np.linspace(0,1,2001); q=k+t; best=0
    for p in np.arange(k,k+2*t,.02)+.001: best=max(best,(p-k)*N*np.mean(p+t*abs(X-a)<q+t*abs(X-1+a)))
    return best
c('brader',[ligne(.4)],[800],3); c('tient',[ligne(.2),ligne(.1)],[500,500],1.5); c('ex10',[ligne(.3)],[600],3); c('cinq',[30+2*.2*10,4*100],[34,400]); c('quart',[ligne(.24)<502,ligne(.27)>530],[1,1])
def rond(n,t=40,k=30,N=100,e=1):                  # prix commun par reponses, demande calculee client par client
    p=k+1.
    for _ in range(3000):
        if e==1: f=lambda z:(z-k)*(1/n+(p-z)/t)
        else: f=lambda z:(z-k)*(1/n+(p-z)*n/t)
        p=.6*p+.4*mx(f,k,p+t/n**e)
    return p,N/n*(p-k)
c('cinq v',rond(5),[38,160],1e-2); c('dix v',rond(10),[34,40],1e-2)
tot=lambda n,t=40,F=40,N=100:n*F+N*t/(4*n); c('total',[tot(10),tot(5),min(range(1,40),key=tot)],[500,400,5])
c('paie',[34+40/40,38+40/20,160-40,5*120],[35,40,120,600]); c('report',[100*1.7/80,10-100*1.7/80,5.7*7.875],[2.1,7.875,44.9])
p=mx(lambda p:p*100*(60-p)/60,0,60); c('village',[p,p*50,50*30/2,1500+750-2000],[30,1500,750,250],1e-3)
c('treize',[80/1000,1000/80,1000/13-40,1000-520,1000/40],[.08,12.5,36.9,480,25])
en=lambda l,gg:1000*l*(1+gg*(1-l)); l=mx(lambda l:en(l,3),0,1); c('tapis',[l,100*(1+3*(1-l)),20*l,en(l,3)],[.667,200,13.3,1333])
c('ex1',[S(44,52),14*70,22*30],[.7,980,660]); s=rue(.2,.1)[5]; c('ex2',[s(40,40),s(45,40)],[.55,.371]); c('ex3',[T([.1,.9])/2,T([.1,.9])],[43.3,86.7]); c('ex4',[T([0,1],1,1,1)/T([.25,.75],1,1,1),T([.25,.75],1,1,1)],[2,.125],1e-6)
R=rue(0,0,36); c('ex5',[R[0],R[3]],[66,1800],1e-2); R=rue(.1,.3); c('ex6',[R[0],R[1],100*R[2],100-100*R[2],R[3],R[4],rue(.1,0)[4]],[41.2,42.8,46.7,53.3,523,683,841])
R=rue(0,0,20,24,30); c('ex7',R[:5],[46,48,.55,1210,810],1e-2); c('ex8',[166.67/100,41.67/100,1000+125,166.7-41.7],[1.67,.42,1125,125]); c('ex9',[80-20*.25,45*100,80-20/16,48.75*100],[75,4500,78.75,4875])
c('ex12',[rue(.4,.4)[0],20*(.36-.16)],[34,4],1e-3); c('ex13',[rond(8,64,50)[0],100/8,rond(8,64,50)[1],6400/81],[58,12.5,100,79],.02)
c('ex14',[(400*25/100)**.5,25/10],[10,2.5]); c('ex15',[(400*40/40)**.5,30+40/20,400/20],[20,32,20]); c('ex16',[(1000)**(1/3),(1000/6)**(1/3),6**(1/3),rond(6,40,30,100,2)[0]-30],[10,5.5,1.82,40/36],.03)
c('trajet rond carre',[100*40*quad(lambda x:min(abs(x-i/7) for i in range(8))**2,0,1,limit=200)[0]],[100*40/(12*49)],1e-3); c('ex17',[160-40-120,600/100,35-(40-6)],[0,6,1])
p=mx(lambda p:(p-20)*50*(80-p)/80,20,80); P=(p-20)*50*(80-p)/80; c('ex18',[p,P,P/2,1.5*P,1.5*P-700],[50,562.5,281.25,843.75,143.75],1e-2); c('ex19',[30*100,3000-2000],[3000,1000])
c('ex20',[1600/100,1600-800,1600/50],[16,800,32]); c('ex21',[520+4000/52,1000+40,40/52,.4],[597,1040,.77,.4]); l=mx(lambda l:en(l,2),0,1); c('ex22',[l,100*(1+2*.25),en(l,2),en(1,.8),float(mx(lambda l:en(l,.8),0,1))],[.75,150,1125,1000,1],1e-3)
c('ex23',[rond(4)[0],rond(4)[1],12*(25-2.5),12*20],[40,250,270,240],.02)
t24=lambda n:n*600+1000*40/(4*n); c('ex24',[1200/12000,12000/600,12000/10-600,.5*(40000/600)**.5,t24(4),(40000/600)**.5,40/8,1000*4/10-600,t24(10),t24(20),t24(8),min(range(1,30),key=t24),40000/40,40000/80],[.1,20,600,4.08,4900,8.2,5,-200,7000,12500,6050,4,1000,500])
c('ex',[30+12,(.2+.6)/2,(100*90/10)**.5,5/8,60*1600/160,900,600/100,(900*40/40)**.5],[42,.4,30,.625,600,900,6,30])
print(ok,'bons,',ko,'ecarts')
