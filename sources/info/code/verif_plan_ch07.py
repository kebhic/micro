# Nombres du plan du chapitre 7. t : part des gens assures, ranges de celui qui paierait le plus a celui qui paierait le moins
import numpy as np
from math import sqrt
from scipy.integrate import quad
P=lambda t:120-90*t; M=lambda t:100-60*t; A=lambda t:100-30*t
g=lambda a,b:quad(lambda t:P(t)-M(t),a,b)[0]
print('marche',1/3,P(1/3),'gain',g(0,1/3),'| meilleur',2/3,g(0,2/3),'| tous',A(1),g(0,1))
print('obligation : prix 70 ; gagnants jusqu a t=',50/90,'gain des premiers',90-70,'perte du dernier',P(1)-70,'somme',1/3*20+quad(lambda t:P(t)-70,1/3,1)[0])
print('prime versee pour 2/3 :',A(2/3)-P(2/3),'depense',2/3*(A(2/3)-P(2/3)),'cout a 30% :',.3*2/3*20)
for z in (0,10,20,30,40): t=(20+z)/60; print('amende',z,'assures',round(t,3),'prix',A(t),'gain',round(g(0,t),3),'recette',round(z*(1-t),2))
s=np.linspace(0,40,4001); t=(20+s)/60; val=20*t-15*t*t-.3*s*t; i=val.argmax(); print('meilleure aide si 0,3 par dinar',s[i],t[i],val[i])
# a l'envers : les prudents sont aussi les plus craintifs
P2=lambda t:100-60*t; M2=lambda t:40+20*t; A2=lambda t:40+10*t
print('envers : marche',60/70,'meilleur',60/80,[quad(lambda t:P2(t)-M2(t),0,b)[0] for b in (60/70,.75,1)])
# base obligatoire + complement libre = meilleure paire du chapitre 6
for h in (.1,.2):
    k=h/(1-h); r=(1+h)/4; x2=(82+64*k)/(1+5*k/3+4*k*k/9); x=sqrt(x2); I0=(x2-64)/(.5-r)
    mp=82-(r-.25)*I0; t=(-x+sqrt(x*x+4*(mp-x2)))/2
    print('h',h,'base',round(I0,2),'part',round(I0/72,3),'prix',round(r*I0,2),'exposes',round(x2,2),'prudents a,b',round((x+t)**2,2),round((x-t)**2,2),'U',round(x+t/2,4))
# derriere le voile : avant de savoir son risque
T=8.9155
for h in (.2,.3,.5): m=100-72*(1+h)/4; print('voile h',h,'obligation',round(sqrt(m),4),'tri',round((1-h)*T+h*8,4),'equiv',round(m,2),round(((1-h)*T+h*8)**2,2))
# secours gratuit : perte 100, une chance sur deux ; richesse 100 ; l'hopital efface 60
s=(sqrt(100)+sqrt(36))/2; print('secours : seul', s, s*s, 'assure', round(sqrt(50),3), 'cout hopital', .5*36, 'bilan', s*s-18, 'contre', 50)
