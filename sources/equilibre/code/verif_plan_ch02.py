# Nombres du plan du chapitre 2 (Des gouts moins sages), recalcules.
import numpy as np, itertools as it
from math import log
rng=np.random.default_rng(1); ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,t=1e-9: abs(a-b)<=t
# 2.2 couple unanime : 12 bles, parts 1/4 et 3/4 ; B 12 huiles, xy. huile=1
for a,p in((.25,2/3),(.5,1),(.75,2)): v('prix',pr(12*a+6/p,12))
U=lambda a,x,y:a*np.log(x)+(1-a)*np.log(y)
def battu(p,a,n=4001):              # quelqu'un d'autre sur le budget plait-il aux deux ?
    m=12*p; t=np.linspace(.001,.999,n); x,y=t*m/p,(1-t)*m; X,Y=a*m/p,(1-a)*m
    return ((U(.25,x,y)>U(.25,X,Y)+1e-12)&(U(.75,x,y)>U(.75,X,Y)+1e-12)).any()
v('dedans',not battu(1,.5) and not battu(1,.25) and not battu(1,.75)); v('dehors',battu(1,.2) and battu(1,.8))
# 2.3 trois votants, budget 24, parts (1/2,1/4,1/4) et rotations
W=np.array([[2,1,1],[1,2,1],[1,1,2]])/4
voix=lambda z,x:(W@np.log(np.array(z)/np.array(x))>1e-12).sum()
A,B,C=(12,8,4),(4,12,8),(8,4,12)
v('cycle',voix(A,C)==2 and voix(C,B)==2 and voix(B,A)==2)
v('centre',voix((9,9,6),(8,8,8))==2 and voix((9,6,9),(8,8,8))==2 and voix((6,9,9),(8,8,8))==2)
v('moyenne',all(sum(c)/3==8 for c in zip((9,9,6),(9,6,9),(6,9,9))))
g=[(i,j,48-i-j) for i in range(1,47) for j in range(1,48-i)]; G=np.log(np.array(g)/2.)@W.T
nb=[(((G-G[k])>1e-12).sum(1)>=2).any() for k in range(len(g))]; v('tout partage est battu',all(nb)); print(len(g),'partages')
# mediane si pics alignes
Wa=np.array([[2,1,1],[3,2,3],[1,1,2]],float); Wa=Wa/Wa.sum(1,keepdims=True); m=(Wa[0]+Wa[2])/2; v('aligne',np.allclose(m,[3/8,2/8,3/8])and np.allclose(Wa[1],m))
z=rng.dirichlet([1,1,1],200000); v('mediane gagne',(((np.log(z/m)@Wa.T)>1e-12).sum(1)<2).all())
# 2.6 valeurs qui tournent : q(x)=(1+x2,1+x3,1+x1)
q=lambda x:1+np.roll(x,-1); P=lambda z,x:q(np.array(x,float))@(np.array(z,float)-np.array(x,float))>1e-12
def D(p,m): return (m+p.sum())/(p*np.roll(p,-1)).sum()*np.roll(p,1)-1
p=np.array([2.,3,1]); w=np.diag([27.,57,87]); X=np.array([D(p,p@o) for o in w])
v('equilibre',np.allclose(X.sum(0),[27,57,87]) and (X>0).all()); print(X)
for x,o in zip(X,w): v('valeurs',np.allclose(q(x)/q(x)[2],p) and pr(p@x,p@o))
def S(p,m,h=1e-5):
    x=D(p,m); J=np.array([(D(p+h*e,m)-D(p-h*e,m))/(2*h) for e in np.eye(3)]).T; dm=(D(p,m+h)-D(p,m-h))/(2*h); return J+np.outer(dm,x)
print('Slutsky\n',S(np.array([1.,1,1]),27.),D(np.array([1.,1,1]),27.))
# cycles entiers
best=None
for x in it.product(range(0,5),repeat=3):
  for y in it.product(range(0,5),repeat=3):
    if P(y,x) and not P(x,y):
      for t in it.product(range(0,5),repeat=3):
        if P(t,y) and not P(y,t) and P(x,t) and not P(t,x):
          s=sum(x+y+t)
          if best is None or s<best[0]: best=(s,x,y,t)
print('cycle strict',best)
# axiome faible sur la demande
cnt=0
for _ in range(20000):
    a,b=rng.uniform(.2,5,(2,3)); ma,mb=rng.uniform(5,50,2); x,y=D(a,ma),D(b,mb)
    if (x>0).all() and (y>0).all() and a@y<ma-1e-9 and b@x<mb-1e-9: cnt+=1
print('violations axiome faible',cnt)
x,y=np.array([1,40,.5]),np.array([.9,41,1.5]); v('axiome faible viole',q(x)@y<q(x)@x and q(y)@x<q(y)@y); v('Slutsky',np.allclose(S(np.ones(3),27.)[0],[-10/3,-10/3,20/3],atol=1e-4))
v('cycle des paniers',P((0,1,0),(0,0,1)) or P((1,0,0),(0,0,1)))
# pourcentages : z prefere a x si z1/x1+z2/x2>2
Q=lambda z,x:z[0]/x[0]+z[1]/x[1]>2+1e-12
v('chacun prefere l autre',Q((2,1),(1,2)) and Q((1,2),(2,1)))
t=np.linspace(0,12,2401); v('moitie',not any(Q((a,12-a),(6,6)) for a in t) and any(Q((a,12-a),(5.9,6.1)) for a in t))
# pertes comptees double
def L(z,x): d=[z[i]/x[i]-1 for i in(0,1)]; return sum(e if e>0 else 2*e for e in d)>1e-12
R=[x for x in np.arange(.5,12,.5) if not any(L((a,12-a),(x,12-x)) for a in t)]; print('paniers stables',R); v('4 a 8',R[0]==4 and R[-1]==8)
for pp,b in((1,1),(1.2,0),(.8,0)):
    s=all(not any(L((a,(pp*x+y)-pp*a),(x,y)) for a in np.linspace(0,(pp*x+y)/pp,4001)) for x,y in((4,8),(8,4))); v('sans echange',s==bool(b))
# seuil 10 %
v('seuil',9.6**2>100/1.1 and 9.5**2<100/1.1)
# 2.7 gene : A ln x+ln y - .2 x_B
f=lambda x,y,b:log(x)+log(y)-.2*b
v('gene',f(6,3.7,4)>f(5,5,5) and 4*6.3>25); print(f(6,3.7,4)-f(5,5,5),4*6.3)
print(ok,'bons',ko,'ecarts')
