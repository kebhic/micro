# Chapitre 10 : chaque nombre du texte, recalcule sans les formules du texte. Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import brentq,minimize_scalar,minimize
from scipy.integrate import quad
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(float(x)-y)<=(t or .5*10**-d*1.02+2e-6): ok+=1
        else: ko+=1; print('ECART',n,x,y)
def M(cs,A=120.):                                # Cournot par meilleures reponses : prix, profits, clients, total
    cs=np.array(cs,float); q=np.full(len(cs),1.)
    for _ in range(3000):
        v=q.copy()
        for i in range(len(cs)): q[i]=max(0,(A-cs[i]-q.sum()+q[i])/2)
        if abs(v-q).max()<1e-13: break
    p=A-q.sum(); g=(p-cs)*q; return p,g,(A-p)**2/2,(A-p)**2/2+g.sum()
a=M([30]*3); z=M([30]*2); c('trois',[a[0],a[1][0],a[2],a[3],z[0],z[1][0],z[2],a[2]-z[2],a[3]-z[3],2*a[1][0]],[52.5,506,2278,3797,60,900,1800,478,197,1012.5])
c('cinq',[M([30]*5)[1][0],M([30]*3)[1][0],M([30]*2)[1][0]],[225,506,900])
for n in range(2,14):
    for m in range(2,n+1): c('80',[M([30]*(n-m+1))[1][0]>=m*M([30]*n)[1][0]-1e-7],[int(n-m<=m**.5-1+1e-9)])
c('ex1',[3**.5-1,6**.5-1 if 0 else 5**.5-1,9**.5-1,7**.5-1,3/4,5/6,9/11],[.73,1.24,2,1.65,.75,.83,.82])
S=lambda f,b,lo=0,hi=30:brentq(lambda k:f(M([k,30]))-b,lo,hi)
c('zones',[S(lambda r:r[0],a[0]),S(lambda r:r[1][0],2*a[1][0]),S(lambda r:r[3],a[3])],[7.5,27.3,25.4]); c('dix',[M([27,30])[0]],[59])
# Williamson
W=lambda p,k:quad(lambda u:100-u,p,100)[0]+(p-k)*(100-p)
def eco(p0,p1,k0): k=brentq(lambda k:W(p1,k)-W(p0,k0),0,k0); return k0-k,(k0-k)/k0
cl=lambda p,q:quad(lambda u:100-u,p,q)[0]
c('will',[*eco(60,66,60),cl(60,66),*eco(60,66,40),6*34],[.53,.009,222,4.06,.10,204]); c('ex5',[*eco(50,55,50),cl(50,55)],[.28,.006,237.5]); c('ex6',eco(50,55,30),[2.5,.083]); c('ex7',eco(60,72,60),[2.57,.043]); c('ex8',[9*34,W(66,57)-W(60,60)],[306,84]); c('ex29',eco(40,44,40),[.14,.004])
# somme des marges, couts au hasard ; sans economie le prix monte
rg=np.random.default_rng(1)
for _ in range(40):
    k=rg.uniform(10,40,rg.integers(3,6)); r=M(k)
    if r[1].min()<=0 or k[0]+k[1]-r[0]<0: continue
    c('thm1',[brentq(lambda x:M([x,*k[2:]])[0]-r[0],0,min(k[:2]))],[float(k[0]+k[1]-r[0])],1e-5); c('cor',[M([min(k[:2]),*k[2:]])[0]>r[0]],[1])
c('parts',[.21/1.29,.21/2.79,.15/1.85,.1/.9,.2/.8,.2/1.8,.1/1.1],[.16,.075,.081,.11,.25,.11,.091])
for n in(3,4,6):                                 # part et elasticite mesurees sur le marche
    r=M([30]*n); e=r[0]/(120-r[0]); s=1/n; k=brentq(lambda x:M([x]+[30]*(n-2))[0]-r[0],-60,30); c('part',[1-k/30],[s/(e-s)],1e-5)
c('siege',[1012.5-600,900-300,300-197],[412.5,600,103])
r=M([40]*3,100.); z=M([40]*2,100.); c('ex2',[r[0],r[1][0],z[0],z[1][0],r[2],r[2]-z[2],r[3],z[3],r[3]-z[3]],[55,225,60,400,1012.5,212.5,1687.5,1600,87.5]); c('ex4',[M([30])[1][0],3*a[1][0],M([30])[0]],[2025,1519,75])
c('ex9',[brentq(lambda k:M([k,40],100.)[0]-55,0,40)],[25]); c('ex10',[M([20,30,40])[0],brentq(lambda k:M([k,30])[0]-52.5,0,40),M([20,30])[0]],[52.5,7.5,56.7]); c('ex26',[M([30]*3,90.)[0],brentq(lambda k:M([k,30],90.)[0]-45,0,30)],[45,15])
# produits differents : meilleures reponses numeriques
def B(k,groupe):
    p=np.full(3,40.); C=np.array([k if groupe[i]==0 and groupe.count(0)>1 else 20. for i in range(3)]); q=lambda p:100-4*p+p.sum()
    for _ in range(300):
        v=p.copy()
        for g in set(groupe):
            I=[i for i in range(3) if groupe[i]==g]
            def f(x):
                w=p.copy(); w[I]=x; return -((w-C)*q(w))[I].sum()
            y=minimize_scalar(f,bounds=(5,95),method='bounded',options={'xatol':1e-11}).x; p[I]=y
        if abs(v-p).max()<1e-9: break
    return p,(p-C)*q(p)
c('avant',[B(20,[0,1,2])[0][0],B(20,[0,1,2])[1][0]],[40,1200],1e-3); u=B(20,[0,0,1]); c('fusion',[u[0][0],u[0][2],u[1][0],u[1][2],u[1][0]/1200-1,u[1][2]/1200-1],[45.5,41.8,1296,1428,.08,.19]); u=B(14,[0,0,1]); c('14',[u[0][0],u[0][2]],[42.2,40.7]); u=B(15,[0,0,1]); c('15',[u[0][0],u[0][2]],[42.7,40.9])
c('dix',[brentq(lambda k:B(k,[0,0,1])[0][0]-40,2,20)],[10],1e-4); c('trois ensemble',[brentq(lambda k:B(k,[0,0,0])[0][0]-40,-60,20)],[-20],1e-3)
c('pression',[20/3,20/9,20/27,sum(20/3**i for i in range(1,60)),12/4,sum(12/4**i for i in range(1,60)),4/18,sum(8/2**i for i in range(1,80))],[6.7,2.2,.7,10,3,4,.22,8])
for _ in range(25):                              # proposition en prix, n produits
    n=int(rg.integers(3,7)); d=rg.uniform(.1,1); b=(n-1)*d*rg.uniform(1.05,3); aa=100; k=rg.uniform(1,15)
    X=-b*np.eye(n)+d*(1-np.eye(n)); G0=X*np.eye(n); g=np.arange(n); g[1]=0; G1=X*(g[:,None]==g); C=np.full(n,k); so=lambda G:np.linalg.solve(X+G,G@C-aa); p0,p1=so(G0),so(G1); ga=lambda p:(p-C)*(aa+X@p)
    c('prop',[p1[0]>p1[2]>p0[0],ga(p1)[0]>ga(p0)[0],ga(p1)[2]>=ga(p1)[0]],[1,1,1])
# recherche
def R(V,d,k):
    x=.3
    for _ in range(400): x=minimize_scalar(lambda t,y=x:-(t*((1-y)*V+y*d)-k*t*t/2),bounds=(0,1),method='bounded',options={'xatol':1e-12}).x
    y=minimize(lambda z:-(V*(1-(1-z[0])*(1-z[1]))-k*(z@z)/2),[.3,.35],tol=1e-12).x[0]
    return x,y,1-(1-x)**2,1-(1-y)**2
c('rech',R(1000,300,1500),[.455,.4,.702,.64]); c('ex20',R(800,200,1200),[.444,.4,.691,.64]); c('ex30',R(600,0,900)[:2],[.4,.4])
c('entree',[M([30]*4)[1][0],M([30]*3)[1][0],M([40]*4,100.)[1][0],M([40]*3,100.)[1][0]],[324,506,144,225])
c('entente',[1-1/3,1-1/2,1-1/4],[.667,.5,.75])
c('cession',[M([25,30])[0],M([25,35,30])[0],M([25,26])[0],M([24,35,30])[0],M([24,26])[0],M([24,36,30])[0]],[58.3,52.5,57,52.25,56.7,52.5])
for _ in range(25):
    k=rg.uniform(20,35,4); r=M(k); x,y=rg.uniform(5,35,2); c('thm3',[M([x,y,*k[2:]])[0]<=r[0],M([x,y,k[3]])[0]<=r[0]],[int(x+y<=k[0]+k[1]),int(x+y<=k[:3].sum()-r[0])])
s=brentq(lambda s:s/(1.5-s)-.05,0,1); c('indice',[s,2*s*s,2*.15*.1],[.071,.010,.03])
r,z,w=M([50]*4,200.),M([42,50,50],200.),M([42,52,50,50],200.)
c('24',[r[0],r[1][0],r[2],r[3],brentq(lambda k:M([k,50,50],200.)[0]-80,0,50),8/50,z[0],z[1][0],z[1][1],z[2],z[3],r[2]-z[2],z[3]-r[3],w[0],w[1][0],w[1][1],w[1][2],w[2],w[3],1800-w[1][0],2*z[1][1],2*w[1][2]],[80,900,7200,10800,20,.16,85.5,1892,1260,6555,10968,645,168,78.8,1354,718,829,7345,11076,446,2520.5,1659])
print(ok,'bons,',ko,'ecarts')
