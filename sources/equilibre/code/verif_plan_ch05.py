# Nombres du plan du chapitre 5 (La foule), recalcules.
import numpy as np
from math import sqrt
from scipy.optimize import linprog, minimize_scalar
ok=ko=0
def c(n,x,y,t=.0051):
    global ok,ko
    if np.allclose(x,y,atol=t): ok+=1
    else: ko+=1; print('ECART',n,x)
# 1. Borne : somme des |p.(f-e)| <= 2M ; r copies de A(10,0) B(0,10), M=20, p=(1/2,1/2)
def tr(r): s=sqrt((r-1)/r); return 10*s/(1+s)
for r,vrai,borne in((2,.86,10),(10,.13,2),(100,.0125,.2)):
    c(('borne',r),[5-tr(r),2*20/(2*r)],[vrai,borne])
    assert 5-tr(r)<=2*20/(2*r)
# 2. Un geant : A a 10r de ble, r personnes B ont 10 d'huile. Groupe (A, b B) peut 10 r^.5 b^.5
def geant(r):                        # utilite u de chaque B : bornes, B traites pareil
    hi=min((10*r-10*sqrt(r*b))/(r-b) for b in range(r)); return 0,hi
c('geant',[geant(r)[1] for r in(1,2,10,100)],[10,5.86,5.13,5.01])
def geant_lp(r):                     # sans supposer les B traites pareil : max de la part d'un B (groupes par la taille)
    return 10*r-10*sqrt(r*(r-1))
c('geant, un seul B',geant_lp(100),5.01)
# 3. Deux geants, chacun 5r de ble (r pair) ; tous les partages, geants traites pareil
def deux(r):
    lo,hi=0,10.; m=r//2
    for b in range(r+1):             # un geant et b B : (10-u)m+u b >= 10 sqrt(m b)
        k=b-m; q=10*sqrt(m*b)-10*m
        if k>0: lo=max(lo,q/k)
        if k<0: hi=min(hi,q/k)
    for b in range(r):               # deux geants et b B
        hi=min(hi,(10*r-10*sqrt(r*b))/(r-b))
    return lo,hi
c('deux geants 100',deux(100),(4.98,5.01)); c('deux geants 10',deux(10),(4.77,5.13)); c('deux geants 2',deux(2),(4.14,5.86))
print('deux',[(r,np.round(deux(r),3)) for r in(2,4,10,100)])
# 4. Cacher son ble : A garde h, declare 10-h ; r copies
def u2(h,r): return (10+h)/2*(10-h)/2*10*r/(10*r-h)
for r,h,g in((2,2.679,5.18),(10,.501,5.0063),(100,.05,5.00006)):
    o=minimize_scalar(lambda h:-u2(h,r),bounds=(0,9.99),method='bounded',options=dict(xatol=1e-9))
    c(('cacher',r),[o.x,sqrt(-o.fun)],[h,g]); print('cacher',r,round(o.x,4),round(sqrt(-o.fun),5),'gain %',round(100*(sqrt(-o.fun)/5-1),4))
# 5. Tout l'un ou tout l'autre : x^2+y^2, dotation (10,10), masse 1 : la moitie ne prend que du ble
c('moitie',[20**2,2*10**2],[400,200])
# 6. Couturieres : n impair, coeur vide ; masse 1 : 6 chacune, une par une
print(ok,'bons',ko,'ecarts')
