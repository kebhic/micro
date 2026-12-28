# Chapitre 5 : les nombres du texte, recalcules.
import numpy as np
from math import sqrt
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
rng=np.random.default_rng(1)
def H(z,w=8.): z=np.clip(np.asarray(z,float)/(2*w),-1,1); return np.where(z<0,(1+z)**2/2,1-(1-z)**2/2)
A=np.linspace(0,60,600001)
def best(o,D,w=8.,c=1.,h=0.): u=D*H(A-o-h,w)-c*A*A/2; return A[u.argmax()],u.max()
e=rng.uniform(-8,8,(2,10**6)); v('H simule',all(abs((e[1]-e[0]<=z).mean()-H(z))<.002 for z in(-9,-3,0,4,11)))
v('duel',pr(best(10,160)[0],10,.001) and pr(H(4),.72) and pr([(H(4)-.5)*160,98-50],[35,48])); v('w=4',pr(best(10,80,4)[0],0) and pr(80*.5-50,-10))
bon=True
for _ in range(300):                                       # theoreme du duel
    w=rng.uniform(1,12); a=rng.uniform(.5,25)
    if abs(a-2*w)<.1: continue
    bon&=(abs(best(a,2*w*a,w)[0]-a)<.01)==(a<2*w)
v('duel, 300 tirages',bon)
# 2 : pas d'equilibre pur si D>4w^2 (recherche sur une grille de meilleures reponses)
def fixe(D,w): g=np.linspace(0,30,301); br=np.array([best(x,D,w)[0] for x in g]); return min(abs(np.interp(br,g,br)-g))
v('sans equilibre',fixe(80,4)>.05 and fixe(160,8)<.01)
def P(s,n,k):                                              # chance d'etre recu, n candidats, k places, par integration
    from math import comb
    t=np.clip((np.arange(20000)+.5)/20000+s,0,1); return sum(comb(n-1,i)*(1-t)**i*t**(n-1-i) for i in range(k)).mean()
v('poussee uniforme',all(pr((P(.01,n,k)-P(-.01,n,k))/.02,1,.02) for n in(2,3,5,8) for k in range(1,n)))
def bestn(a,w,n,k): D=2*w*a; b=np.linspace(0,30,601); return b[np.argmax([D*P((x-a)/(2*w),n,k)-x*x/2 for x in b])]
v('n candidats, une place',pr([bestn(10,w,n,1) for w,n in((20.1,5),(10.1,3),(15.1,4))],10,.06) and bestn(10,19,5,1)<9.5 and bestn(4.4,20,10,1)>4.3)
v('dernier puni',pr([bestn(10,w,n,n-1) for w,n in((5.2,5),(6,3),(8,6))],10,.06))
v('cinq',5*20+400==500 and pr([200/6,100/3+200],[33.3,233.3],.05) and 400/5-50==30)
v('limites',2*3*6==36 and 60-18==42 and pr([16*8/16],8) )
# hasard commun
V=lambda b,s0,s:(1-b)**2*s0+(1+b*b)*s
def opt(s0,s): b=s0/(s0+s); return b,V(b,s0,s),1/(1+V(b,s0,s)),.5/(1+V(b,s0,s))
v('voisin',pr(opt(3,1),[.75,1.75,.364,.182]) and pr(opt(1,1),[.5,1.5,.4,.2]) and pr([.5/3],.167))
V4=1+3*.25/3.25; v('quatre voisins',pr([V4,1/(1+V4)],[1.23,.448])); B=np.linspace(-2,2,40001)
v('formules des minima',pr(B[((1-B)**2*3+1+B*B*.25).argmin()],3/3.25,.001) and pr(((1-B)**2*3+1+B*B*.25).min(),V4) and pr(B[((1+B)**2*3+(1+B*B)).argmin()],-.75,.001))
# inegaux
def ineg(c,g=10,w=8): a=g/(1+g/(2*w)*(1-1/c)); return a,a/c
def total(a,b,c): return 10*(a+b)-a*a/2-c*b*b/2
a,b=ineg(2); v('double',pr([a,b,H(b-a),total(a,b,2),total(10,5,2)],[7.619,3.81,.29,70.75,75]) and pr(best(b,160)[0],a,.01) and pr(best(a,160,c=2)[0],b,.01) and pr(2*total(a,b,2),141.5))
v('handicap',pr(best(5,160,h=5)[0],10,.01) and pr(best(10,160,c=2,h=-5)[0],5,.01) and pr(ineg(3),[7.06,2.35]) and pr(best(ineg(3)[1],160)[0],7.06,.01)); v('risque',pr([H(-6,4),H(-6)],[.031,.195]) and pr(H(-6,16.35),1/3,.001))
v('groupes',pr(best(5,160,c=2)[0],5,.01))
# sabotage : recherche a deux dimensions
def sab(D,k,w=8.):
    g=D/(2*w); a0,s0=g,g/k; a=np.linspace(0,20,401)[:,None]; s=np.linspace(0,12,481)[None]
    u=D*H(a+s-a0-s0,w)-a*a/2-k*s*s/2; i=np.unravel_index(u.argmax(),u.shape); return a[i[0],0]-a0,s[0,i[1]]-s0
v('sabotage, equilibre',pr(sab(80,3),0,.03) and pr(sab(160,3),0,.03) and pr(sab(160/3,2),0,.03)); gs=lambda g,k:10*g*(1-1/k)-(1+1/k)*g*g/2; G=np.linspace(0,12,12001)
v('sabotage, nombres',pr([gs(10,3),gs(5,3),gs(10/3,2)],[0,16.67,8.33]) and pr([G[gs(G,k).argmax()] for k in(3,2,5)],[5,3.333,6.667],.002) and gs(G,1).max()<=1e-9 and pr(6.667*16,106.7,.05))
x,u=best(0,160); v('entente',pr([x,H(x),160*H(x),x*x/2,20+u],[6.15,.811,129.7,18.93,130.77],.03)); v('minimum',pr([.5*(1-4/16)**2,100*.28125],[.28,28.1],.03))
# marches
def marches(w,a,T,prod): m=w*a+a*a/2; L=[i*m for i in range(T)]+[(T-1)*m+2*w*a]; n=[2**(T-1-i) for i in range(T)]+[1]; b=(prod-sum(x*y for x,y in zip(L,n)))/2**T; return [b+x for x in L]
v('deux tours',pr(marches(8,10,2,600),[45,175,335])); v('trois tours',pr(marches(8,10,3,1400),[57.5,187.5,317.5,477.5]) and 10*6+18==78 and 2*10*6==120)
f=130/16; U=175+65-f*f/2; v('finale pauvre',pr([f,U,(U-45)/16],[8.1,207,10.1],.05))
v('divers',pr([.369/.254,.369/.154,1065000/40500],[1.45,2.4,26.3],.01) and 2*50==100)
print(ok,'bons',ko,'ecarts')
