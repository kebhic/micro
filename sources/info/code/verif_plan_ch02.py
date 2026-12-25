from math import *
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
print('n fixe',[(n,round(100/(n+1)+2*n,2)) for n in (1,4,5,6,7,8)])
for c in (.5,2,8,18): R=sqrt(200*c); print('c',c,'R',R,'visites',100/R,'prix moyen',R/2)
# dispersion : prix entre 25 et 75, meme moyenne 50
R=25+sqrt(2*50*2); print('prix 25-75',R)
# prix 0/50/100 ? deux prix 40 et 60
print('memoire: dernier magasin')
# salaire
for b in (20,30,0):
    for d in (.9,.95):
        k=d/(1-d)/200; u=(-1+sqrt(1+4*k*(100-b)))/(2*k); print('salaire b',b,d,'w*',100-u,'duree',100/u,'salaire moyen',100-u/2)
# deux boites (Weitzman) : economies ; sigma: E(x-s)+=c
print('boites: sure 50 cout 1; pari 100 une fois sur 4 cout 5 ->', 'sigma sure',50-1,'pari',100-5*4)
A=.25*100+.75*max(0,50-1)-5; B=50-1+0; B2=-1+max(50, .25*100+.75*50-5); print('pari d abord',A,'sure d abord',B2)
# Burdett Judd v=100, part q voit deux prix
def bj(q):
    a=(1-q)/(2*q); lo=100*(1-q)/(1+q); S=lambda p:a*(100-p)/p
    m=lo+quad(S,lo,100)[0]; mi=lo+quad(lambda p:S(p)**2,lo,100)[0]; return lo,m,mi,m-mi,100*(1-q)
for q in (.1,.25,.5,.75,.9): print(q,[round(x,2) for x in bj(q)])
r=minimize_scalar(lambda q:-bj(q)[3],bounds=(.01,.99),method='bounded'); print('max gain',r.x,-r.fun)
for c in (5,8,10): print(c,[round(brentq(lambda q:bj(q)[3]-c,*I),3) for I in ((1e-4,r.x),(r.x,.9999))])
print('cout 5, prix moyens',[round(bj(q)[1],1) for q in (.179,.948)])
