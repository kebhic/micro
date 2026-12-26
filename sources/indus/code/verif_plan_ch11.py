# Nombres du plan du chapitre 11, recalcules sans les formules du texte
import numpy as np
from scipy.optimize import minimize_scalar,minimize,brentq
ok=ko=0
def c(n,v,a,t=.003):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(float(x)-y)<=t*max(1,abs(y)): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}).x
def chaine(n,k=20.):                             # n vendeurs l'un apres l'autre ; prix final
    if n==1: return mx(lambda p:(p-k)*(100-p),k,100)
    return chaine(n-1,mx(lambda w:(w-k)*(100-chaine(n-1,w)),k,100))
p=[chaine(n) for n in(1,2,3)]; c('chaine',p,[60,80,90]); c('gains',[(p[0]-20)*(100-p[0]),(p[1]-20)*(100-p[1]),(100-p[0])**2/2,(100-p[1])**2/2],[1600,1200,800,200])
# trois contrats : forfait (gros 20), prix plafond 60, partage des recettes (magasin garde 1/4, paie 5)
c('contrats',[mx(lambda p:(p-20)*(100-p),0,100),mx(lambda p:(.25*p-5)*(100-p),0,100),mx(lambda w:(w-20)*(100-60)*(w<=60),20,60)],[60,60,60])
# service : demande 100-p+s, cout s^2
r=minimize(lambda z:-((z[0]-20)*(100-z[0]+z[1])-z[1]**2),[60,10]).x; q=100-r[0]+r[1]
c('service',[r[0],r[1],(r[0]-20)*q-r[1]**2,q*q/2],[73.33,26.67,2133.3,1422.2])
# livraisons secretes : chaque magasin croit que l'autre a la quantite d'equilibre
x=10.
for _ in range(200): x=mx(lambda z,y=x:z*(80-z-y),0,80)
c('secret',[x,100-2*x,2*x*(80-2*x),(2*x)**2/2],[26.67,46.67,1422.2,1422.2])
# contrat avec dedit (Aghion et Bolton) : client a 100, installe a 50, cout du rival au hasard entre 0 et 100
g=np.linspace(0,100,200001)
def sans(): e=g<50; return np.where(e,50,0).mean(),np.where(e,0,50).mean()      # client, installe
c('sans contrat',sans(),[25,25])
def inst(P,D): e=g<=P-D; return np.where(e,D,P-50).mean()                          # client paie P dans tous les cas
D=max(np.arange(0,75.01,.25),key=lambda d:inst(75,d)); c('dedit',[75-D,D,inst(75,D)],[25,50,31.25])
# qui possede ? valeurs a*i et b*j, couts i^2/2 ; separes : chacun recoit la moitie ; unis : le proprietaire seul investit
def sep(a,b): i=mx(lambda i:a*i/2-i*i/2,0,99); j=mx(lambda j:b*j/2-j*j/2,0,99); return a*i-i*i/2+b*j-j*j/2
uni=lambda a:max(a*i-i*i/2 for i in np.linspace(0,99,9901))
c('posseder',[sep(40,20),uni(40),sep(40,30),brentq(lambda b:sep(40,b)-uni(40),1,60)],[750,800,937.5,40/3**.5])
c('semoule',[3250+150+200,3500+200+300,350/3600,1.05*1.10],[3600,4000,.0972,1.155])
print(ok,'bons,',ko,'ecarts')
