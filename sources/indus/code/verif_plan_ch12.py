# Controles du plan du chapitre 12 : chaque nombre est retrouve par recherche numerique.
import numpy as np
from scipy.optimize import minimize_scalar, minimize
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        d=len(repr(y).split('.')[1]) if '.' in repr(y) else 0
        if abs(float(x)-y)<=(t or .51*10**-d): ok+=1
        else: ko+=1; print('ECART',n,x,y)
S=lambda p:(100-p)**2/2
g=np.arange(0,100.001,.01)
# 12.1 l'entreprise recoit le gain des clients (Loeb-Magat)
for th,s in((20,3200),(40,1800)):
    f=(g-th)*(100-g)+S(g); c('LM',[g[f.argmax()],f.max()],[th,s],.02)
c('info complete',[(S(20)+S(40))/2],[2500]); c('libre',[(S(60)+S(70))/2],[625])
# 12.2 deux couts, menu : toutes les paires de prix, transferts au plus juste
G=np.arange(20,100.01,.5); 
def menu(nu,al=0.):
    best=None
    for ph in G:
        rl=20*(100-ph)                       # ce que gagnerait le bon en se disant cher
        for pl in G[G<=ph]:
            w=nu*(S(pl)+(pl-20)*(100-pl)-(1-al)*rl)+(1-nu)*(S(ph)+(ph-40)*(100-ph))
            if best is None or w>best[0]+1e-9: best=(w,pl,ph,rl)
    return best
b=menu(.5); c('BM',b,[2000,20,60,800],1e-6); c('BM naif',[.5*(3200-1200)+.5*1800],[1900])
c('BM alpha .5',[menu(.5,.5)[2]],[50],.01); c('BM nu .75',[menu(.75)[2]],[100],.01); c('BM nu .25',[menu(.25)[2]],[46.7],.3)
# 12.3 reseau : cout beta - e, effort e^2/400
e=np.arange(0,400.01,.5); psi=lambda x:np.where(x>0,x*x/400,0)
i=(e-psi(e)).argmax(); c('effort',[e[i],(e-psi(e)).max()],[200,100])
def couts(D):
    fixe=1000-100; remb=1000-D/2
    v=[.5*(1000-x+psi(x))+.5*(1000-D-200+100+psi(x)-psi(x-D)) for x in e]; k=int(np.argmin(v)); return remb,fixe,v[k],e[k],psi(e[k])-psi(e[k]-D)
c('ecart 80',couts(80),[960,900,884,120,32]); c('ecart 400',couts(400)[:2],[800,900]); c('ecart 200',couts(200)[:2],[900,900])
# 12.4 capital : on choisit K et L, prix = cout reconnu (rendement 12 au lieu de 10)
def aj(y,s=12.): p=10/y+s*y; q=100-p; return (s-10)*q*y,p,q,10/y+10*y,q*y
y=minimize_scalar(lambda y:-aj(y)[0],bounds=(.5,8),method='bounded').x; r=aj(y)
c('capital',[r[0],r[1],r[3],y*y],[397,52.4,44.1,17.4]); c('cout minimal',[minimize_scalar(lambda y:10/y+10*y,bounds=(.1,9),method='bounded').fun],[20],1e-4)
c('gel',[100*2-250,100*3-250],[-50,50])
# 12.5 enchere entre deux candidats : le prix est le cout du second
k=[20,40]; P=[max(a,b) for a in k for b in k]; c('enchere',[np.mean(P),np.mean([S(p) for p in P])],[35,2150])
# etalon : quatre villes, payees au cout moyen des trois autres
x=np.zeros(4)
for _ in range(50):
    for j in range(4): x[j]=e[(np.mean(np.delete(1000-x,j))-(1000-e)-psi(e)).argmax()]
c('etalon',x,[200]*4)
# 12.6 acces : prix final 50, reseau 10, detail 20
c('acces',[50-20,50-10,50-30,(10+35)-(10+20)],[30,40,20,15])
print(ok,'bons,',ko,'ecart')
