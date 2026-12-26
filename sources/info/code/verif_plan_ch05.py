# Nombres du plan du chapitre 5 (qualite uniforme de 0 a 100, prix = valeur moyenne)
import numpy as np
from math import sqrt
from scipy.optimize import brentq
q=100
print('silence qui se defait', [100/2**k for k in range(6)])
print('cout de montrer 10 : seuil', 2*10, 'part qui montre', .8, 'depense', .8*10, '; cout 50+ : personne', 2*50)
for a in (.5,.8,.9,1): 
    f=lambda x:((1-a)*50+a*x*x/200)-x*((1-a)+a*x/100)
    x=brentq(f,0,99.99) if a<1 else 0; print('preuve detenue avec proba',a,'seuil',round(x,2),'part qui montre',round(a*(1-x/100),3))
for n in (.25,.5,.75): print('naifs',n,'seuil',round(100*n/(1+n),1))
# test facultatif, cout k : gain a tester si le silence se paie s
g=lambda s:(100-s)**2/200
print('gain a tester : si personne ne teste',g(50),'; si tous testent',g(0))
for k in (5,20,60): print('k',k,'personne: equilibre',g(50)<=k,'; tous: equilibre',g(0)>=k,'reste a chacun',50-k)
# certificateur unique : prix du certificat 50, ne dit rien ; ou dit tout au prix f : part qui achete, recette
F=np.linspace(0,100,10001); print('tout dire : recette max', (F*(1-2*F/100)).max(), 'au prix', F[(F*(1-2*F/100)).argmax()], '; ne rien dire', 50)
# reconnu : assurance entre deux personnes, racine carree ; revenus 100 ou 0
print('assurance avant', sqrt(50), 'apres etre reconnu', .5*sqrt(100))
