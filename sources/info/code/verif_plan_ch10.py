# Nombres du plan du chapitre 10 : effort e=10, surveillance d=1/2 par an, departs s=5 %, taux r=5 %, allocation b=40, produit y=60
from math import sqrt
from scipy.optimize import brentq, minimize_scalar
import numpy as np
w=lambda u,b=40,e=10,d=.5,s=.05,r=.05: b+e+e/d*(r+s/u)
eq=lambda y=60,**k: brentq(lambda u:w(u,**k)-y,1e-6,1) if w(1,**k)<y else None
print('rente',10/.5,'salaire a u=5,10,20 %',[round(w(u),2) for u in (.05,.1,.2)]); print('chomage',eq(),'| b=30',eq(b=30),'| d=1',eq(d=1),'| s=2,5 %',eq(s=.025),'| y=66',eq(y=66),'| e=8',eq(e=8))
# valeurs : verification directe (temps continu) a l'equilibre
u=eq(); a=.05*(1-u)/u; W=60; import numpy.linalg as L
# r VE = W-e + s(VU-VE) ; r VU = b + a(VE-VU) ; r VS = W + (s+d)(VU-VS)
VE,VU=L.solve([[.05+.05,-.05],[-a,.05+a]],[W-10,40]); VS=(W+(.05+.5)*VU)/(.05+.05+.5); print('valeurs',VE,VU,VE-VU,'tricher',VS,'duree chomage (ans)',1/a)
for W2 in (59,60,61): print('  une entreprise seule paie',W2,'soigner',(W2-10+.05*VU)/.1,'tricher',(W2+.55*VU)/.6)
# rendements decroissants F=100L-20L^2 : trop peu d'emploi
Lm=brentq(lambda l:100-40*l-w(1-l),.5,.99); Lo=brentq(lambda l:100-20*l-w(1-l),.5,.99); S=lambda l:100*l-20*l*l+50*(1-l)-10*0-50*0
G=lambda l:100*l-20*l*l-50*l; print('emploi marche',Lm,'salaire',w(1-Lm),'emploi possible',Lo,'salaire',w(1-Lo),'gain total',G(Lm),G(Lo),'produit du dernier a Lo',100-40*Lo)
# paye differee : 4 ans, 60 par an, sans taux ; pension 20 perdue si l'on est pris
print('salaire',(4*60-20)/4,'risque de perte',.5*20,'effort',10)
# surveiller ou payer : a u=10 %, surveiller coute 22 d
f=lambda d,u:10/d*(.05+.05/u)+22*d
for u in (.05,.1,.2): r=minimize_scalar(lambda d:f(d,u),bounds=(.01,3),method='bounded'); print('u',u,'surveillance',r.x,'salaire',50+10/r.x*(.05+.05/u),'cout',50+r.fun)
# attirer : talent a accepte si salaire >= 30+a^2/250 ; talent moyen = sqrt(250(w-30))/2
c=lambda w:w/(sqrt(250*(w-30))/2); r=minimize_scalar(c,bounds=(30.1,69),method='bounded'); print('salaire efficace',r.x,'talent moyen',sqrt(250*30)/2,'cout par unite a 45, 60, 69',c(45),c(60),c(69))
