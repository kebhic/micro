# Plan du chapitre 11 : nombres et theoremes, par maximisation directe.
import numpy as np
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
x=np.linspace(0,20,200001); mx=lambda f:x[np.argmax(f)]
pr=lambda a,b:abs(a-b)<2e-3; T=lambda z:10*z-z*z/2
v('moitie',pr(mx(5*x-x*x/2),5) and T(5)==37.5 and T(10)==50)
b=np.linspace(0,1,10001); g=lambda A,B:b[np.argmax(A*b*(2-b)+B*(1-b**2))]
v('deux investissent',abs(g(50,50)-.5)<1e-3 and abs(g(75,25)-.75)<1e-3 and 50*(.75+.75)==75)
v('ailleurs',pr(mx(4*x+.5*(10-4)*x-x*x/2),7) and T(7)==45.5)
# vitrine : z ne sert qu'ailleurs (rapporte 6z ailleurs, rien ici)
v('vitrine',pr(mx(.5*6*x-x*x/2),3) and 3**2/2==4.5)
# option : livrer vaut 60 ; cout 40 avec la chance y, 80 sinon ; investir coute 20 y^2
y=np.linspace(0,1,100001); my=lambda f:y[np.argmax(f)]
v('option',abs(my(20*y-20*y*y)-.5)<1e-4 and abs(my(.5*20*y-20*y*y)-.25)<1e-4 and abs(my(y*np.maximum(60-40,0)+(1-y)*max(60-80,0)-20*y*y)-.5)<1e-4)
# investir pour l'autre : contrat (q, p) et renegociation, le vendeur ne gagne que beta (1-q) du supplement
v('cooperatif',[round(mx(.5*(1-q)*10*x-x*x/2),2) for q in (0,.5,1)]==[5,2.5,0])
# duree : arbre qui rend 20 ans ; n annees couvertes ; indemnite theta
f=lambda n,th:mx((n/20+th*(1-n/20))*10*x-x*x/2)
v('duree',pr(f(10,0),5) and pr(f(10,.5),7.5) and pr(f(10,1),10) and pr(f(5,0),2.5))
# indemnite parfaite : l'echange n'a lieu que 6 fois sur 10
v('trop',pr(mx(.6*10*x-x*x/2),6) and pr(mx(10*x-x*x/2),10) and 6*6-18==18 and 6*10-50==10)
v('clause',.1*50==5 and .02*50==1)
print(ok,'bons,',ko,'ecart')
