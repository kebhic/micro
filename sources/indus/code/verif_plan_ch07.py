# Nombres du plan du chapitre 7, recalcules sans les formules du texte
import numpy as np
from itertools import product
from scipy.optimize import minimize_scalar
ok=ko=0
def c(n,v,a,t=.004):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(x-y)<=t*max(1,abs(y)): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}).x
# 1-2 guerre des prix : demande 120-Q, cout 30, cout fixe 200 par an, patience .8
x=y=20.
for _ in range(300): x=mx(lambda z:z*(90-z-y),0,90); y=mx(lambda z:z*(90-z-x),0,90)
m=mx(lambda z:z*(90-z),0,90); D,M,W=x*(90-x-y)-200,m*(90-m)-200,-200; c('annees',[D,M,D-W,M-D],[700,1825,900,1125])
d=.8; net=[sum(d**t*W for t in range(T))+d**T*M/(1-d)-D/(1-d) for T in range(1,7)]; print(np.round(net)); c('duree',[sum(n>0 for n in net)],[3])
# bourse finie : N annees de pertes possibles ; recurrence arriere
part=[True]                                      # sans argent, la proie est partie
for N in range(1,12):                            # le chasseur se bat-il ? la proie reste-t-elle ?
    VM=M/(1-d); bat=W+d*VM> D/(1-d) if part[-1] else False; part.append(bool(bat and W+0<0))
c('bourse',[all(part)],[1])
# 3 preteur : 1000 ou 0, chance d'echec .5 ou .8, pret 100 par an, cout de la guerre 200, gain si la proie sort 1000
def pret(bh,bl,th=.5): R=(bh-bl)*(1-th)*1000; return -100+(1-th)*(R-bh*100)-th*bl*100,R
c('dur',pret(1,0),[100,500]); c('souple',pret(1,1/3),[0,333.33]); c('tentation',[.3*1000-200,.3*2/3*1000-200],[100,0])
# 5 vente liee : 100 clients, rue t=20, cout 30, le bien A vaut 50 pour tous et ne coute rien ; B vaut 90
def rue(c1,c2,t=20):
    p=q=40.
    for _ in range(400): p=.5*p+.5*mx(lambda z:(z-c1)*min(1,max(0,.5+(q-z)/(2*t))),c1,q+t); q=.5*q+.5*mx(lambda z:(z-c2)*min(1,max(0,.5+(p-z)/(2*t))),c2,p+t)
    s=.5+(q-p)/(2*t); return p,q,s,100*(p-c1)*s,100*(q-c2)*(1-s)
c('libre',rue(30,30)[3:],[1000,1000]); L=rue(-20,30); print(L); c('lie',L,[16.67,33.33,.9167,3361,27.8],.01)
G=np.arange(30,90,.01); seul=lambda a:max((p+a-30)*100*min(1,(90-p)/20) for p in G); c('seul',[seul(50),5000+1000],[9000,6000])
for a in(10,20,30,40,55): R=rue(30-a,30); c('formule',R[3:],[2.5*(20+a/3)**2,2.5*(20-a/3)**2],.01); c('perd',[R[3]<100*a+1000],[1])
# un seul profit : B vendu au cout 30 par d'autres ; A vaut 100, coute 20
c('chicago',[100*(100-20),max(100*(P-50) for P in range(0,200) if 100+90-P>=90-30)],[8000,8000])
# 6 contrats : 4 acheteurs, demande 100-p, couts 40 et 30, entree 1700
p=mx(lambda z:(z-40)*(100-z),40,100); pi=(p-40)*(100-p); perte=60**2/2-(100-p)**2/2; c('client',[p,pi,perte,60*10],[70,900,1350,600]); need=min(k for k in range(1,5) if 600*k>1700); c('signer',[need,4-need+1,(5-need)*perte,4*pi],[3,2,2700,3600])
# equilibres sans paiement : signer rapporte 450 ; refuser 1800 si au moins 3 libres
def gain(s,i): libre=4-sum(s); return 450 if s[i] else (1800 if libre>=need else 450)
eq={sum(s) for s in product((0,1),repeat=4) if all(gain(s,i)>=gain(s[:i]+(1-s[i],)+s[i+1:],i) for i in range(4))}; print('signatures a l equilibre',eq); c('equilibres',[0 in eq,4 in eq],[1,1])
print(ok,'bons,',ko,'ecarts')
