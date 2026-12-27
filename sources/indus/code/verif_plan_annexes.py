# Nombres du plan des annexes et de la relecture finale.
import numpy as np
from scipy.integrate import quad
ok=ko=0
def c(n,x,y,t=.06):
    global ok,ko
    if abs(x-y)<=t: ok+=1
    else: ko+=1; print('ECART',n,x,y)
# ch. 5 : serie limitee a 50 pieces ; objet qui ne dure qu'un an (valeur annuelle = 20 % de la valeur totale)
p=np.arange(0,100.01,.01); c('serie',max(p*np.minimum(50,100-p)),2500); c('deux dates',45*25+.8*37.5*37.5,2250)
g=np.arange(0,20.001,.001); c('usure prix',g[(g*(100-5*g)).argmax()],10); c('usure total',max(g*(100-5*g))/(1-.8),2500)
# ch. 3 : la norme fait fermer le second ; il reste un vendeur de qualite 2, gouts repartis de 0 a 100
pr=np.arange(0,200.01,.01); f=pr*(100-pr/2); P=pr[f.argmax()]; c('seul prix',P,100); c('seul profit',f.max(),5000); c('seul clients',quad(lambda t:2*t-P,P/2,100)[0],2500); c('fermer',355<380<417,1)
# annexe A : dossier fictif de deux minoteries. prix 100, cout 65, report 0.4, hausse 5 %
m=.35; c('perte critique',100*.05/(.05+m),12.5); D=.4; e=35*D/(1-D); c('economie',e,23.3); c('part du cout',100*e/65,35.9)
print(ok,'bons,',ko,'ecart')
