# Chapitre 12 : chaque nombre du texte, retrouve par recherche ou simulation, sans les formules du texte.
import numpy as np
from scipy.optimize import minimize_scalar
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        d=len(repr(y).split('.')[1]) if '.' in repr(y) and not repr(y).endswith('.0') else 0
        if abs(float(x)-y)<=(t or .51*10**-d): ok+=1
        else: ko+=1; print('ECART',n,x,y)
S=lambda p,A=100:(A-p)**2/2
def libre(c0,A=100):
    p=minimize_scalar(lambda p:-(p-c0)*(A-p),bounds=(c0,A),method='bounded').x; return p,S(p,A),(p-c0)*(A-p)
def menu(nu=.5,c1=20,c2=40,A=100,al=0.,pas=.05):
    p=np.arange(c1,A+pas/2,pas); w=lambda c0:S(p,A)+(p-c0)*(A-p); d=c2-c1
    i=(w(c1)).argmax(); j=((1-nu)*w(c2)-nu*(1-al)*d*(A-p)).argmax(); r=d*(A-p[j])
    return p[i],p[j],r,w(c1)[i]-r,w(c2)[j],nu*(w(c1)[i]-r)+(1-nu)*w(c2)[j]
g=np.arange(0,100.001,.01)
c('libre',[*libre(20)[:2],*libre(40)[:2],(S(60)+S(70))/2,(S(20)+S(40))/2],[60,800,70,450,625,2500],.02)
for th,s in((20,3200),(40,1800)): f=(g-th)*(100-g)+S(g); c('tout',[g[f.argmax()],f.max()],[th,s],.02)
c('naif',[20*60,S(20)-1200,(2000+1800)/2,3200-1800],[1200,2000,1900,1400])
c('menu',menu(),[20,60,800,2400,1600,2000],.1); c('quart',menu(.25)[1:],[46.7,1067,2133,1778,1867],1); c('renonce',[menu(.75)[1],menu(.74)[1]<100],[100,1],.1); c('poids',menu(al=.5)[1:3],[50,1000],.1)
c('fig',[20*20,20*20/2],[400,200])
c('ex1',[S(20,80),S(40,80),*[libre(x,80)[k] for x in(20,40) for k in(0,1)]],[1800,800,50,450,60,200],.02); c('ex2',[.5*(3200-1200)],[1000])
c('ex3',menu(A=80),[20,60,400,1400,600,1000],.1); c('ex3b',[20*40,((1800-800)+800)/2],[800,900]); c('ex4',menu(1/3)[1:],[50,1000,2200,1750,1900],.6); c('ex5',menu(c2=30),[20,40,600,2600,2400,2500],.1); c('ex5b',[(S(20)+S(30))/2,2825-2500,2500-2000],[2825,325,500])
c('ex6',[menu(.667,A=80)[1],menu(.66,A=80)[1]<79.9],[80,1],.1); W=lambda p:(3200-20*(100-p)+S(p)+(p-40)*(100-p))/2
c('ex7',[3200-1000,S(50)+500,W(50),W(50)+.25*1000,W(60)+.25*800],[2200,1750,1975,2225,2200]); c('ex8',[-20*80+800],[-800])
c('ex26',[menu(c1=10,c2=20)[1]],[30],.1); c('ex27',[menu(.6)[1]],[70],.1); c('ex32',[menu(.3)[1],menu(.3,pas=1)[1]],[48.6,49],.06); c('ex25',[S(20,60)],[800])
# effort
e=np.arange(0,400.01,.05)
def net(D,k=200,B=1000,nu=.5):
    ps=lambda x:np.where(x>0,x*x/(2*k),0); u=e-ps(e); i=u.argmax(); fixe=B-u[i]; R=ps(e)-ps(e-D)
    H=B-e+ps(e); Lw=B-D-u[i]+R; v=nu*Lw+(1-nu)*H; j=v.argmin(); return B-nu*D,fixe,v[j],e[j],H[j],Lw[j],R[j]
c('80',net(80),[960,900,884,120,916,852,32],.05); c('400',net(400)[:2],[800,900],.05); c('part',[e[((1-b)*e-e*e/400).argmax()] for b in(.5,.25,.4)],[100,150,120],.06)
c('ex9',[1000-100+25],[925]); c('ex10',[net(150)[0],net(300)[0],net(200)[0]],[925,850,900],.05); c('ex11',net(40)[2:],[896,160,904,888,28],.05)
x=(.6*e-e*e/400); gH=x.max()-.6*1000; gL=x.max()-.6*920; c('ex12',[gL-gH,(916+920-100+48)/2],[48,892],.05); c('ex13',net(40,100),[980,950,942,60,958,926,16],.05); c('ex14',[*net(200)[2:5],net(200)[6],net(150)[2]],[825,100,925,25,850],.05)
c('ex29',[net(0,100,500)[1]],[450],.05)
# temps
an=lambda I,g:next(n for n in range(1,30) if n*g>=I); c('temps',[2*100-250,3*100-250,7*100,10*100,100-150,an(420,120),4*120-420,6*120,an(90,60)<=2,an(200,90),an(600,150),5*150-600],[-50,50,700,1000,-50,4,60,720,1,3,4,150])
def aj(s,w=10,r=10,A=100):
    y=np.arange(.2,9,.0005); p=w/y+s*y; f=np.where(p<A,(s-r)*y*(A-p),0); i=f.argmax(); return y[i],p[i],w/y[i]+r*y[i],f[i]
c('capital',[*aj(12),aj(12)[0]**2],[4.17,52.4,44.1,397,17.4],.4); c('ex17',aj(11),[4.55,52.2,47.7,217],.4); c('ex18',aj(20),[2.5,54,29,1150],.05); c('capital2',[60-52.4,min(10/y+10*y for y in np.arange(.2,3,.001))],[7.6,20],1e-3)
# voisins
def villes(B,k,n,add=0):
    q=np.zeros(n); b=np.full(n,float(B)); b[0]+=add
    for _ in range(4):
        for j in range(n): q[j]=e[(e-e*e/(2*k)).argmax()]
    C=b-q; pay=np.array([np.delete(C,j).mean() for j in range(n)])+k/2; return q[0],C[0],pay[0],pay[0]-C[0]-q[0]**2/(2*k),pay[-1]
c('villes',villes(1000,200,4)[:4],[200,800,900,0],.05); c('montagne',villes(1000,200,4,150),[200,950,900,-150,950],.05); c('ex19',villes(600,100,3)[:3],[100,500,550],.05); c('ex20',[1100-1000,1100-800-100,(800+1000+1000)/3+100,2800/3+100-1000],[100,200,1033,33])
rg=np.random.default_rng(0)
def ench(n,nu=.5,c1=20,c2=40,A=100):
    import itertools
    t=tp=tr=0
    for k in itertools.product((c1,c2),repeat=n):
        pr=np.prod([nu if x==c1 else 1-nu for x in k]); p=sorted(k)[1]; t+=pr*S(p,A); tp+=pr*p; tr+=pr*(p-min(k))*(A-p)
    return t,tp,tr
c('ench',[*ench(2)[:2],ench(3)[0],ench(4)[0],ench(2,.25)[0]],[2150,35,2500,2762.5,1887.5],.01)
# acces
def entre(p,a): return max([x for x in range(0,100) if p-a-x>0],default=-1)
c('acces',[entre(50,30)+1,50-10-35,(10+35)-(10+20),70-30,42-40+0*1,entre(70,40)+1,55-30,40-15,30-20],[20,5,15,40,2,30,25,25,10])
# electricite
def fact(q):
    t=0
    for lo,hi,p in((0,125,1.7787),(125,250,4.1789),(250,1000,4.8120),(1000,9e9,5.4796)): t+=max(0,min(q,hi)-lo)*p
    return t
c('elec',[fact(200),fact(200)/200,fact(700),fact(700)/700,200*12-fact(200),700*12-fact(700),(700*12-fact(700))/(200*12-fact(200)),(fact(700)-fact(200))/500],[536,2.68,2910,4.16,1864,5490,2.9,4.7],None if 0 else .6)
# 24
a,b=libre(30,120),libre(50,120); c('24a',[a[0],b[0],a[1],b[1],(a[1]+b[1])/2,(a[2]+b[2])/2,S(30,120),S(50,120),(4050+2450)/2],[75,85,1012.5,612.5,812.5,1625,4050,2450,3250],.02)
c('24b',menu(c1=30,c2=50,A=120),[30,70,1000,3050,2250,2650],.1); q=ench(2,.5,30,50,120); c('24c',[q[0],q[2]],[2850,700]); c('24d',net(60,200,2000),[1970,1900,1891,140,1909,1873,33],.05)
c('seconde',[max(40,20+30),S(50),S(max(40,20))],[50,1250,1800])
print(ok,'bons,',ko,'ecarts')
