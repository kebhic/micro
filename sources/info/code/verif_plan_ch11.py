# Nombres du plan du chapitre 11 : une recolte vaudra 80 ou 120, une chance sur deux
from math import log, sqrt, exp
import numpy as np
from scipy.optimize import brentq
# etain : trois ateliers, demandes 35-p/2, 40-p/2, 45-p ; offre 60 puis 40
D=lambda p:[35-p/2,40-p/2,45-p]
for O in (60,40): p=brentq(lambda p:sum(D(p))-O,0,45); print('etain, offre',O,'prix',p,D(p))
# prix naif : la moitie informee demande v-p, l'autre 100-p, offre nulle
print('prix naif',[(v+100)/2 for v in (80,120)])
# ordres : part mu d'informes ; les autres achetent ou vendent au hasard
for mu in (0,.2,.6,.9): print('mu',mu,'achat',100+20*mu,'vente',100-20*mu,'gain d un informe',20*(1-mu))
print('information a 8 : mu',1-8/20)
mu=.6
for n in range(5): o=((1+mu)/(1-mu))**n; print(n,'achats de suite : chance',o/(1+o),'prix',80+40*o/(1+o))
# simulation : combien d'ordres pour que le prix dise la verite a 95 % ?
g=np.random.default_rng(11)
for mu in (.2,.6):
    N=20000; k=np.zeros(N); t=np.zeros(N); r=log((1+mu)/(1-mu)); act=np.ones(N,bool); w=0
    while act.any(): k[act]+=np.where(g.random(act.sum())<(1+mu)/2,1,-1); t[act]+=1; act&=abs(k*r)<log(19)
    print('mu',mu,'ordres en moyenne',t.mean(),'trompe',(k<0).mean())
# Grossman et Stiglitz : a=1, var theta=var eps=var offre=1
val=lambda l,sx=1:.5*log(1+1/(1+l*l/sx)); print('valeur',[round(val(l),4) for l in (0,.5,1)])
for sx in (1,.5): l=brentq(lambda l:val(l,sx)-.25,0,3); print('bruit',sx,'part informee',l,'ce que dit le prix',l*l/sx/(1+l*l/sx))
print('par la formule',1-1/( 1/(exp(.5)-1)) )
