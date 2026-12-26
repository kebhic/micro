# Chapitre 11 : chaque nombre du texte, recalcule sans les formules du texte. Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import minimize_scalar,minimize,brentq
from scipy.integrate import quad
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(float(x)-y)<=(t or .5*10**-d*1.02+2e-5): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-11}).x
def ch(n,w=20.,A=100.,k=0.):                     # prix payes a chaque maillon ; k : cout du dernier
    if n==1: return [mx(lambda p:(p-w-k)*(A-p),w,A)]
    v=mx(lambda x:(x-w)*(A-ch(n-1,x,A,k)[-1]),w,A); return [v]+ch(n-1,v,A,k)
def prof(l,co=20.,A=100.): q=A-l[-1]; u=[co]+l; return [(u[i+1]-u[i])*q for i in range(len(l))]+[q*q/2]
c('un',ch(1)+prof(ch(1)),[60,1600,800],1e-2); c('deux',ch(2)+prof(ch(2)),[60,80,800,400,200],2e-2); l=ch(3); c('trois',[l[-1],sum(prof(l)[:3]),prof(l)[3]],[90,700,50],.2)
c('plafond',[10*60,60*60/2,15*50,50*50/2,2*750+1250],[600,1800,750,1250,2750])
l=ch(2,20.,80.); c('ex1',l+prof(l,20.,80.),[50,65,450,225,112.5],2e-2); c('ex1u',ch(1,20.,80.)+prof(ch(1,20.,80.),20.,80.),[50,900,450],2e-2)
c('ex2',[ch(1,20.,100.,10.)[0],*ch(2,20.,100.,10.)],[65,55,82.5],1e-3); c('ex25',[ch(1,20.,60.)[0],ch(2,20.,60.)[-1]],[40,50],1e-3)
def chaine(n,A=100.,co=20.):                     # longue chaine, par grille sur la demande derivee
    w=np.linspace(co,A,4001); p=w.copy()
    for _ in range(n): j=[np.argmax(np.where(w>=x,(w-x)*(A-p),-1)) for x in w]; p=p[np.array(j)]
    return p[0]
c('longue',[chaine(4),chaine(5)],[95,97.5],.4)
w=mx(lambda w:(w-20)*(100-1.1*w),20,90); c('ex6',[w,1.1*w],[55.5,61]); 
# contrats
g=np.linspace(0,100,100001); D=100-g
def m(f): i=np.argmax(f); return g[i],f[i],(g[i]-20)*D[i]
for f in((g-20)*D-1200,(g/4-5)*D,np.where(g<=60,(g-50)*D,-1e9)): c('contrats',m(f),[60,400,1600],1e-2)
a=m((.4*g-8)*D); c('ex8',[a[0],a[1],a[2]-a[1]],[60,640,960],1e-2); a=m(np.where(g<=50,(g-45)*D,-1e9)); c('ex9',[a[1],a[2]-a[1],a[2]],[250,1250,1500],1e-2); c('ex27',[m((g/2-10)*D)[0]],[60],1e-2)
D6=60-g; j=np.argmax((g-20)*D6); c('saison',[(g[j]-20)*D6[j],(1600+400)/2,1600-1000,400-1000,np.max((g/4-5)*D6)],[400,1000,600,-600,100],1e-2); D8=80-g; h=np.max((g-20)*D8); c('ex10',[h,(1600+h)/2,1600-(1600+h)/2],[900,1250,350],1e-2); c('ex7',[900-225,450],[675,450])
# service : prix minimal, marge epuisee en service, le fournisseur choisit p et w
def serv(A,co):
    r=minimize(lambda z:-((z[0]-co)*(A-z[0]+z[1])-z[1]**2),[A*.7,5],tol=1e-12).x; q=A-r[0]+r[1]; return r[0],r[1],q,(r[0]-co)*q-r[1]**2,q*q/2,r[0]-r[1]**2/q
c('service',serv(100,20),[73.3,26.7,53.3,2133,1422,60]); c('ex11',serv(80,20)[:5],[60,20,40,1200,800],1e-2); c('ex28',[serv(50,20)[0]-20,serv(50,20)[1]],[20,10],1e-3); c('ex12',[40*(serv(100,20)[0]-60)],[533])
# livraisons secretes
def sec(n,A=100.,co=20.):
    q=np.full(n,5.)
    for _ in range(600):
        for i in range(n): o=q.sum()-q[i]; q[i]=mx(lambda x:x*(A-co-x-o),0,A)
    Q=q.sum(); return q[0],A-Q,Q*(A-Q-co),Q*Q/2
c('secret',sec(2),[26.7,46.7,1422,1422]); c('ex14',sec(2,80.),[20,40,800,800],1e-2); c('ex15',sec(3)[1:3],[40,1200],1e-2); c('ex29',[sec(4)[1]],[36],1e-2)
q=mx(lambda x:x*(80-x-20),0,80); c('promesse',[q,100-20-q,20*60,20*(80-q),q*(60-q),20*(60-20)],[30,50,1200,1000,900,800],1e-3)
best=max(np.linspace(0,60,601),key=lambda q:(lambda x:(x+q)*(80-x-q))(mx(lambda x:x*(80-x-q),0,80))); c('fermer',[best],[0])
def duo(a,b,A=100.):
    x=y=5.
    for _ in range(300): x=mx(lambda z:z*(A-a-z-y),0,A); y=mx(lambda z:z*(A-b-z-x),0,A)
    return A-x-y,x,y
c('ailleurs',[duo(20,35)[0],duo(20,25)[0],*duo(20,50),duo(20,60)[0]],[51.7,48.3,56.7,36.7,6.7,60],.06); c('public',[brentq(lambda w:duo(w,w)[0]-60,20,80),20*40+2*400],[40,1600],1e-3)
# dedit
def ded(co,v=100.):
    k=(np.arange(400000)+.5)*v/400000; U=np.where(k<co,v-co,0).mean(); P=v-U; f=lambda D:np.where(k<P-D,D,P-co).mean()
    Ds=np.linspace(0,P,int(P*4)+1); e=[f(D) for D in Ds]; i=int(np.argmax(e)); D=Ds[i]; perte=np.where((k>P-D)&(k<co),co-k,0).mean(); return P,D,P-D,e[i],e[i]-np.where(k<co,0,v-co).mean(),U,perte
c('50',ded(50),[75,50,25,31.25,6.25,25,3.125],2e-3); c('40',ded(40)[:3]+(ded(40)[4],),[76,56,20,4],2e-3); r=ded(60); c('60',[r[2],r[4]],[30,9],2e-3); c('dix',[50-10,25-10,50+25,100-10],[40,15,75,90])
# posseder
G=np.linspace(0,100,10001); ef=lambda a,t:(lambda i:a*i-i*i/2)(G[np.argmax(t*a*G-G*G/2)])
sep=lambda a,b:ef(a,.5)+ef(b,.5)
c('posseder',[sep(40,20),ef(40,1),ef(40,1)+ef(20,1),sep(40,30),sep(60,20),ef(60,1),sep(60,40),sep(50,25),ef(50,1),brentq(lambda b:sep(60,b)-1800,20,50),brentq(lambda b:sep(40,b)-800,5,39)],[750,800,1000,937.5,1500,1800,1950,1172,1250,34.6,23],.06 if 0 else None)
# donnees
c('semoule',[3250+150+200,3500+200+300,35000/3600,50000/4000,15000/3600,20000/3600,50*4,75*4],[3600,4000,9.7,12.5,4.2,5.6,200,300])
# 24
l=ch(3,60.,140.); c('24a',l+prof(l,60.,140.),[100,120,130,400,200,100,50],.3); l=ch(2,60.,140.); c('24b',l+prof(l,60.,140.),[100,120,800,400,200],.02); l=ch(1,60.,140.); c('24c',l+prof(l,60.,140.),[100,1600,800],.02)
w=mx(lambda w:(w-60)*(140-1.155*w),60,121); p=1.155*w; q=140-p; c('24d',[w,p,q,(w-60)*q,.05*w*q,.105*w*q,q*q/2],[90.6,104.6,35.4,1082,160,336,625],.6)
c('totaux',[600+600+1800,1600+800,ch(1,20.,60.)[0]],[3000,2400,40],1e-2)
print(ok,'bons,',ko,'ecarts')
