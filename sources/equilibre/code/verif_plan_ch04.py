# Nombres du plan du chapitre 4 (S'allier), recalcules.
import numpy as np, itertools as it
from math import sqrt
from scipy.optimize import linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
# r copies : A (10,0), B (0,10), racine(xy). Un groupe (a,b) peut donner a*U+b*W=10 racine(ab)
def borne(r): return max(10*(s:=sqrt(b/a))/(1+s) for a in range(1,r+1) for b in range(0,a))
for r,t in((1,0),(2,4.14),(3,4.49),(10,4.87),(100,4.99)): v(('borne',r),abs(borne(r)-t)<.0051)
for r in(1,2,3,10,100,1000): print(r,round(borne(r),4),round(10-borne(r),4),round(5-borne(r),4))
rng=np.random.default_rng(0)            # frontiere du groupe (2,1), par tirage de partages
best=0
for _ in range(300000):
    p,q=rng.dirichlet([1]*3),rng.dirichlet([1]*3); u=np.sqrt(20*p*10*q); best=max(best,u.sum())
v('somme max',abs(best-10*sqrt(2))<.05 and best<=10*sqrt(2)+1e-9); v('r=2',abs(borne(2)-10*(sqrt(2)-1))<1e-12)
# syndicat des A : a=0 ou r
for r in(2,10): print('syndicat',r,max(10*(s:=sqrt(b/r))/(1+s) for b in range(r)))
# exemple du ch. 1 : A (10,10) u=y ; B (10,0) u=x+2 racine(y) ; coeur (bloquer = tous y gagnent)
F=[(xa,ya) for xa in np.linspace(0,20,81) for ya in np.linspace(0,10,81)]
def ub(xa,ya): return (20-xa)+2*sqrt(10-ya)
C=[(xa,ya) for xa,ya in F if ya>=10-1e-9 and ub(xa,ya)>=10-1e-9 and not any(y>ya+1e-9 and ub(x,y)>ub(xa,ya)+1e-9 for x,y in F)]
print('coeur ch1',C[0],C[-1],len(C))
# trois personnes (10,10), x^2+y^2 : coeur vide ?
def paire(u):                           # le plus que l'autre obtient si l'une a u : total (20,20)
    g=np.linspace(0,20,401); X,Y=np.meshgrid(g,g); U=X**2+Y**2; W=(20-X)**2+(20-Y)**2; return W[U>=u-1e-9].max()
L=np.linspace(0,800,161); P=np.array([paire(u) for u in L]); pa=lambda u:np.interp(u,L,P)
g=np.linspace(0,30,61); n=0; vide=True
S=[(a,b) for a in g for b in g if a+b<=30]
S=np.array(S); X=S[:,None,:]; 
A1=S[:,0][:,None]; A2=S[:,1][:,None]; B1=S[:,0][None,:]; B2=S[:,1][None,:]
u1=A1**2+B1**2; u2=A2**2+B2**2; u3=(30-A1-A2)**2+(30-B1-B2)**2
m=(u1>=200)&(u2>=200)&(u3>=200)
for x,y in((u1,u2),(u1,u3),(u2,u3)): m&=(pa(np.minimum(x,800))<=y+15)|(x>=800)
print('trois : partages encore debout',m.sum()); v('vide',m.sum()==0)
# lampadaire : cout 12, chacun y gagne 5
for n in(3,4,12):
    ok_=True
    for _ in range(300):
        c=rng.dirichlet([1]*n)*12
        dans=(c<=5).all()
        bl=any(5*k-12>sum(sorted(5-c)[:k])+1e-9 for k in range(1,n+1)) or (5-c<-1e-9).any()
        ok_&=(dans==(not bl))
    v(('lampadaire',n),ok_)
print(ok,'bons',ko,'ecarts')
