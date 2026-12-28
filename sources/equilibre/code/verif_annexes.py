# Annexe A : les nombres de la petite economie. Lancer depuis le dossier du volume.
import re, numpy as np
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
r=round
def eq(a,b,e,f):                       # A (a,b), B (e,f) : prix du ble
    return (.4*b+.6*f)/(.6*a+.4*e)
uA=lambda x,y:x**.4*y**.6; uB=lambda x,y:x**.6*y**.4
p=eq(12,0,0,6); v('base',p==.5 and r(.4*12,9)==4.8 and r(.6*12*p,9)==3.6 and r(.6*6/p,9)==7.2 and r(.4*6,9)==2.4)
q=6*(2**1.5-1)/(10*2**1.5-5); v('lots',r(q,3)==.471 and abs(uB(5,6-5*q)-uB(10,6-10*q))<1e-12 and 15*q>6 and 11*10+14*5==180==25*7.2)
def nash(n):                           # n vendeurs, meilleure reponse, par bissection
    f=lambda s:.6*(1/s-1/(n*s))-.4/(12-s); a,b=1e-9,11.99
    for _ in range(200):
        m=(a+b)/2; a,b=(m,b) if f(m)>0 else (a,m)
    return a
v('rivaux',r(nash(10),1)==6.9 and r(nash(100),2)==7.17 and abs(nash(10)-7.2*.9/.94)<1e-6)
p=eq(10,0,2,6); y=.6*10*p; v('don',r(p,3)==.529 and r(y,2)==3.18 and r(1-uA(4,y)/uA(4.8,3.6),2)==.14)
def cr(l,n):
    s=[.4]
    for _ in range(n): s.append(s[-1]+l*(3.6/s[-1]-7.2))
    return [r(x,3) for x in s[1:]]
v('crieur',cr(.1,5)==[.58,.481,.51,.496,.502] and cr(.15,4)==[.67,.396,.68,.394] and r(2/14.4,3)==.139)
v('annees',r(1/.9-1,2)==.11 and r((8/9)**20,3)==.095)
p=eq(6,0,0,6); v('feu',p==1 and 6*p==6 and r(.4*6,9)==2.4 and r(3.6/p,9)==3.6)
v('pertes',r(1-uA(2.4,3.6)/uA(4.8,3.6),2)==.24 and r(1-uB(3.6,2.4)/uB(7.2,2.4),2)==.34)
v('maths',r((5**.5-1)/2,3)==.618 and np.linalg.det([[2,-1],[-1,2]]).round(9)==3 and sorted(np.linalg.eigvals([[-2,1],[1,-2]]).round(9))==[-3,-1] and np.linalg.solve([[1,1],[1,3]],[.9,1.5]).round(9).tolist()==[.6,.3])
print(ok,'bons',ko,'écarts')
