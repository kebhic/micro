# Nombres du plan du chapitre 10, recalcules sans les formules du texte
import numpy as np
from scipy.optimize import brentq,minimize
ok=ko=0
def c(n,v,a,t=.004):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(x-y)<=t*max(1,abs(y)): ok+=1
        else: ko+=1; print('ECART',n,x,y)
def cour(cs,A=120.):                              # Cournot, meilleures reponses amorties
    q=np.full(len(cs),1.); cs=np.array(cs,float)
    for _ in range(4000):
        for i in range(len(cs)): q[i]=max(0,(A-cs[i]-q.sum()+q[i])/2)
    p=A-q.sum(); return p,(p-cs)*q
c('prix',[cour([30]*3)[0],cour([30]*2)[0],cour([7.5,30])[0]],[52.5,60,52.5])
c('seuil',[brentq(lambda k:cour([k,30])[0]-52.5,0,30),brentq(lambda k:cour([k,30])[1][0]-2*cour([30]*3)[1][0],0,30)],[7.5,27.3])
# combien doivent fusionner : m sur n, sans economie
G=lambda n,m:cour([30]*(n-m+1))[1][0]-m*cour([30]*n)[1][0]
for n in range(2,11):
    for m in range(2,n+1): c('huit dixiemes',[int(G(n,m)>=-1e-6)],[int(n-m<=m**.5-1+1e-9)])
c('parts',[min(m/n for n in range(2,40) for m in range(2,n+1) if n-m<=m**.5-1+1e-9)],[.8])
# Williamson : demande 100-p, on passe du prix 60 (cout 60, puis cout 40) a 66
W=lambda p,k:(100-p)**2/2+(p-k)*(100-p)
c('will',[brentq(lambda k:W(66,k)-W(60,60),40,60),brentq(lambda k:W(66,k)-W(60,40),20,40),(40**2-34**2)/2],[59.47,35.94,222])
# minoteries (ch. 1) : q_i=100-3p_i+p_j+p_k, cout 20 ; 1 et 2 fusionnent au cout k
def bert(k,fus):
    p=np.full(3,40.); q=lambda p,i:100-4*p[i]+p.sum()
    for _ in range(400):
        if fus: x=(100+p[2]+2*k)/4; p[0]=p[1]=x
        else:
            for i in(0,1): p[i]=(100+p.sum()-p[i]+60)/6
        p[2]=(100+p[0]+p[1]+60)/6
    return p,[(p[i]-(k if i<2 and fus else 20))*q(p,i) for i in range(3)]
a,b=bert(20,1); c('bertrand',[a[0],a[2],b[0],b[2]],[45.45,41.82,1296,1428]); c('cout',[brentq(lambda k:bert(k,1)[0][0]-40,0,20)],[10])
c('pression',[20/3],[6.667])
f=lambda p:-((p[0]-20)*(100-3*p[0]+p[1]+p[2])+(p[1]-20)*(100-3*p[1]+p[0]+p[2])); 
c('grille',[minimize(lambda x:f([x[0],x[1],a[2]]),[40,40]).x[0]],[45.45])
# recherche : V a un seul inventeur, d chacun si les deux trouvent, cout k x^2/2
V,d,k=1000,300,1500
x=.3
for _ in range(500): x=(V*(1-x)+d*x)/k
y=minimize(lambda z:-(V*(1-(1-z[0])*(1-z[1]))-k*(z[0]**2+z[1]**2)/2),[.3,.3]).x[0]
c('recherche',[x,y,1-(1-x)**2,1-(1-y)**2],[.4545,.4,.702,.64])
# part et economie : Cournot, elasticite 1.5, parts .21 : marge s/e ; economie necessaire en part du cout
m=.21/1.5; c('quarante',[m/(1-m)],[.163]); c('entente',[1-1/3,1-1/2],[.667,.5])
# ceder : la nouvelle entreprise (30) revend une usine a un nouveau venu : on revient a trois
c('ceder',[cour([25,30,30])[0]],[51.25])
print(ok,'bons,',ko,'ecarts')
