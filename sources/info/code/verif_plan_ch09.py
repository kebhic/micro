# Nombres du plan du chapitre 9 : pret de 100 ; projet sur : 130 (9/10) ; projet hardi : 150 (1/2) ; 80 % de surs
from math import sqrt
import numpy as np
ps,pr,Xs,Xr=.9,.5,130.,150.
banque=lambda R:(.8*ps*(R<=Xs)+.2*pr*(R<=Xr))*R/(.8*(R<=Xs)+.2)
print('moyennes',ps*Xs,pr*Xr,'| banque a 130, 131, 150',banque(130),banque(131),banque(150))
print('meme moyenne 117 : hardi 234, banque a 130 et 234',.82*130,.5*234)
Rh=(ps*Xs-pr*Xr)/(ps-pr); print('taux qui fait changer de projet',Rh,'banque',ps*Rh,'juste apres',pr*Rh,'max hardi',pr*Xr)
g=np.linspace(100,150,50001); ch=np.where((g<=Xs)&(ps*np.maximum(Xs-g,0)>=pr*np.maximum(Xr-g,0)-1e-9),ps*g,pr*g); print('verif : meilleur pour la banque',g[ch.argmax()],ch.max())
for rho in (0,.05): print('apport minimal, argent a',rho,100-ps*Rh/(1+rho))
C=(150*ps-100)/(ps-(1-ps)); R=150-C; print('garantie',C,R,'hardi',pr*(Xr-R)-(1-pr)*C,'sur',ps*(Xs-R)-(1-ps)*C,'banque',ps*R+(1-ps)*C)
# garantie contre le changement de projet : R - C <= 105 ; .9R+.1C=100
C=(100-ps*Rh)/1.; print('garantie, conduite',C,Rh+C,ps*(Rh+C)+.1*C)
# caution solidaire : R si l'on reussit, et c de plus si l'autre echoue ; R+c<=130 ; les deux choisissent ensemble
c=25/1.4; R=Rh+.4*c; print('caution',c,R,R+c,'banque par personne',ps*R+ps*(1-ps)*c,'surs',ps*(Xs-R)-.09*c,'hardis',pr*(Xr-R)-.25*c)
# tri a l'envers (de Meza et Webb) : meme gain 150, chance p uniforme entre .4 et 1 ; pret 100
p=np.linspace(.4,1,600001)
f=lambda R:(p[p*(150-R)>=pi0].mean() if (p*(150-R)>=pi0).any() else 0)
pi0=15.
from scipy.optimize import brentq
q=lambda R:max(.4,pi0/(150-R)); h=lambda R:(1+q(R))/2*R-100; R=brentq(h,100,145); print('envers : R',R,'dernier p',q(R),'il faudrait',(100+pi0)/150,'part',(1-q(R))/.6,(1-(115/150))/.6)
# la dette : gain uniforme 0..200, verifier coute v ; rembourser 75 en moyenne
D=200-sqrt(200**2-4*75*100); print('dette',D,'on verifie',D/200,'part',75/100,'on verifie toujours')
