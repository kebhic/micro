# Nombres du plan du chapitre 8 : richesse 100, perte 72, racine ; soigneux 1/4, negligent 1/2 ; le soin coute e (en utilite)
from math import sqrt
import numpy as np
from scipy.optimize import minimize_scalar, brentq
W,D=100.,72.; V=lambda r,a,b:(1-r)*sqrt(a)+r*sqrt(b)
print('complet, negligent', 8.0, '| sans assurance, soigneux', round(V(.25,100,28),4), 'negligent', round(V(.5,100,28),4))
def soin(e): x=sqrt(82-3*e*e); return (x+e)**2,(x-3*e)**2,x-e
for e in (.25,.5,.75): a,b,U=soin(e); print('e',e,'a,b',round(a,2),round(b,2),'franchise',round(a-b,2),'prime',round(100-a,2),'U',round(U,4),'visible',round(sqrt(82)-e,4),'sans',round(max(V(.25,100,28)-e,V(.5,100,28)),4))
print('seuil : soin abandonne si e >',(sqrt(34)-4)/2)
# e=0,5 : un second assureur vend k d'indemnite de plus, au prix 0,30 par dinar
e=.5; a,b,U=soin(e); best=max((max(V(.25,a-.3*k,b+.7*k)-e,V(.5,a-.3*k,b+.7*k)),V(.5,a-.3*k,b+.7*k)>V(.25,a-.3*k,b+.7*k)-e,k) for k in np.linspace(0,D-37.9,3411)); I=D-(a-b)
print('second contrat : k',best[2],'U',round(best[0],4),'negligent',best[1],'| perte du premier',round(.25*I,2),'du second par dinar',.5-.3)
# prix unique par dinar d'indemnite, quantite libre (I<=72) : que fait le client ?
def client(pi,e):
    f=lambda r:minimize_scalar(lambda I:-V(r,W-pi*I,W-D+(1-pi)*I),bounds=(0,D),method='bounded',options=dict(xatol=1e-9))
    s,n=f(.25),f(.5); return -s.fun-e,s.x,-n.fun,n.x
for pi in (.25,.28,.3,.33,.35,.4,.5): c=client(pi,e); print('prix',pi,'soigneux U,I',round(c[0],4),round(c[1],1),'negligent',round(c[2],4),round(c[3],1),'->', 'soigne' if c[0]>c[2] else 'neglige')
ps=brentq(lambda p:client(p,e)[0]-client(p,e)[2],.26,.5); print('prix d indifference',round(ps,4),client(ps,e))
# trop de soins : malade 1 fois sur 2 ; richesse 150 ; valeur marginale 120-30m, cout 30 l'unite, le malade paie x ; la maladie fait perdre 240, que les soins gratuits rendent
def med(x): m=(120-x)/30; s=150-.5*(30-x)*m; return .5*sqrt(s)+.5*sqrt(s-240+120*m-15*m*m-x*m)
xs=np.linspace(0,30,3001); u=[med(x) for x in xs]; i=int(np.argmax(u)); print('soins gratuits',4,'utiles',3,'gaspillage',.5*1*30,'| participation',round(xs[i],2),'soins',round((120-xs[i])/30,2),'equivalents : gratuit, meilleur, plein tarif',[round(z*z,2) for z in (u[0],u[i],u[-1])])
# franchise ou pourcentage : pertes 0 (1/2), 20 (1/4), 80 (1/4) ; frais 20 % ; meme prime 12
L=[0,20,80]; pr=[.5,.25,.25]
F=brentq(lambda F:1.2*sum(p*max(l-F,0) for p,l in zip(pr,L))-12,0,80); al=12/(1.2*25)
for n,f in (('franchise',lambda l:min(l,F)),('part',lambda l:(1-al)*l)): print(n,round(F,2) if n=='franchise' else round(al,3),[round(88-f(l),2) for l in L],round(sum(p*sqrt(88-f(l)) for p,l in zip(pr,L)),4))
