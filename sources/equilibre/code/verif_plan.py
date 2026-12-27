# Fils rouges du plan d'Equilibre general, recalcules.
import numpy as np
from scipy.optimize import brentq,minimize_scalar
from scipy.integrate import solve_ivp
ok=ko=0
def c(n,x,y,t=.006):
    global ok,ko
    if abs(x-y)<=t: ok+=1
    else: ko+=1; print('ECART',n,x,y)
# ch1 : A a 10 ble + 10 huile et ne veut que l'huile ; B a 10 ble et e huile, moitie-moitie. huile = 1
exc=lambda p,e:(10+10*p)+(10*p+e)/2-(10+e)
for e in(3,.3,.03): c('manquer',brentq(lambda p:exc(p,e),1e-12,10),e/30,1e-6); c('ble de B',(10*e/30+e)/2/(e/30),20)
assert all(exc(p,0)>0 for p in np.geomspace(1e-9,1e6,400))
# ch3 : n personnes, (10,10), u=x^2+y^2 : au prix 1, chacune prend 20 d'un seul bien ; ecart minimal
for n,v in((1,10),(2,0),(3,10),(100,0),(101,10)): c('melange',min(abs(20*k-10*n) for k in range(n+1)),v)
for p in(.5,.9,1.1,2): assert (10+10/p)**2!=(10*p+10)**2      # hors du prix 1, tous choisissent le meme bien
c('par tete',10/101,.1,.002)
# ch4-5 : r copies, (10,0) et (0,10), u=xy : borne du coeur, par recherche sur toutes les coalitions
def borne(r):
    f=lambda t:max([max(0,(10*a-b*(10-t)))*b*t/a**2 for a in range(1,r+1) for b in range(1,r+1) if a!=b])-t*t
    return brentq(f,1e-6,4.99999)
for r,v in((2,3.33),(3,4),(10,4.74),(100,4.97)): c('coeur',borne(r),v)
# ch6 : exemple 9 de Mathematiques 3 ; r(t^3-1)=t(t-1) ; trois equilibres si r<1/3
r=np.sort(np.roots([2/7,-1,1,-2/7]).real)
for a,b in zip(r,(.5,1,2)): c('trois',a,b,1e-6)
for q,n in((.32,3),(.34,1)): c('nombre',sum(abs(np.roots([q,-1,1,-q]).imag)<1e-9),n)
# ch7 : A a a ble, B 10 huile, u=-(1/x^2+1/y^2) : A gagne-t-elle a detruire une part ?
def eq(a):
    s=lambda p:p**(1/3)          # y/x = p^(1/3)
    f=lambda p:p*a/(p+s(p))+10/(p+s(p))-a
    p=brentq(f,1e-9,1e9); x=p*a/(p+s(p)); return p,x,x*s(p)
U=lambda a:(lambda t:(1/t[1]**2+1/t[2]**2)**-.5*2**.5)(eq(a))
b=minimize_scalar(lambda a:-U(a),bounds=(1,10),method='bounded'); print('detruire',U(10),b.x,-b.fun,eq(10),eq(b.x),[ (a,round(U(a),2)) for a in(9,8,7,6,5)])
# ch8 : Scarf, dotation 1 de son bien, i veut autant de i que de i+1
def z(p): m=p/(p+np.roll(p,-1)); return m+np.roll(m,1)-1
s=solve_ivp(lambda t,p:z(p),(0,60),[1.3,1,.7],rtol=1e-10,atol=1e-12); P=s.y
print('scarf produit',P.prod(0)[[0,-1]],'somme2',(P**2).sum(0)[[0,-1]],'dist',np.abs(P-P.mean(0)).max(0)[[0,-1]], np.abs(P-P.mean(0)).max(0).min())
c('scarf',P.prod(0)[-1],P.prod(0)[0],1e-6)
# ch10 : patiences .9 et .8 ; ch12 : generations (3,1), u=xy
c('patience',(.8/.9)**20,.095,.0006); c('autarcie',3*1,3); c('or',2*2,4)
print(ok,'bons,',ko,'ecarts')
