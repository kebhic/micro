"""Vérification des nombres du chapitre 12. Lancer : python3 code/verif_ch12.py"""
from itertools import combinations, permutations
from math import factorial as f, comb, sqrt, isclose
from fractions import Fraction as F
import random
import numpy as np
from scipy.optimize import linprog
ok=n_=0
def T(c,m=''):
    global ok,n_; n_+=1; ok+=bool(c)
    if not c: print('ECHEC',m)
def pr(a,b,m='',t=6e-4): T(abs(float(a)-float(b))<=t,f'{m} {a} {b}')
sub=lambda n:[frozenset(S) for r in range(1,n+1) for S in combinations(range(n),r)]
def ordres(n,v):
    for p in permutations(range(n)):
        S=frozenset();x=[0]*n
        for i in p: x[i]=v(S|{i})-v(S);S|={i}
        yield p,x
def shap(n,v): return [sum(F(x[i]) for _,x in ordres(n,v))/f(n) for i in range(n)]
def form(n,v): return [sum(F(f(len(S))*f(n-1-len(S)),f(n))*F(v(S|{i})-v(S)) for S in [frozenset()]+sub(n) if i not in S) for i in range(n)]
def coeur(x,n,v): return abs(sum(x)-v(frozenset(range(n))))<1e-9 and all(sum(x[i] for i in S)>=v(S)-1e-9 for S in sub(n))
def faudrait(n,v):     # primal (emplois du temps) et dual
    G=sub(n); d=linprog([1]*n,A_ub=[[-(i in S) for i in range(n)] for S in G],b_ub=[-v(S) for S in G],bounds=[(None,None)]*n).fun
    p=-linprog([-v(S) for S in G],A_eq=[[int(i in S) for S in G] for i in range(n)],b_eq=[1]*n).fun; T(abs(p-d)<1e-6,'dualité'); return d
def convexe(n,v): return all(v(S)+v(U)<=v(S|U)+v(S&U)+1e-9 for S in sub(n) for U in sub(n))
def tab(d): return lambda S:d.get(tuple(sorted(i+1 for i in S)),0)
# taxi
def cout(c): return lambda S:max([c[i] for i in S],default=0)
def eco(c): return lambda S:sum(c[i] for i in S)-cout(c)(S)
c=(6,12,42);v=eco(c); T([v(frozenset(S)) for S in ((0,1),(0,2),(1,2),(0,1,2))]==[6,6,12,18]); T(convexe(3,v)); T(shap(3,v)==[4,7,7] and shap(3,cout(c))==[2,5,35])
O={tuple(i+1 for i in p):x for p,x in ordres(3,v)}; T(O=={(1,2,3):[0,6,12],(1,3,2):[0,12,6],(2,1,3):[6,0,12],(2,3,1):[6,0,12],(3,1,2):[6,12,0],(3,2,1):[6,12,0]},O)
# villages
A=tab({(1,2):60,(1,3):40,(2,3):30,(1,2,3):90}); B=tab({(1,2):60,(1,3):50,(2,3):40,(1,2,3):70})
T(coeur([30]*3,3,A) and not coeur([20,30,40],3,A) and not convexe(3,A)); pr(faudrait(3,A),90,t=1e-6); pr(faudrait(3,B),75,t=1e-6)
for S,m in (((1,2),60),((0,2),50),((0,1),30)): T(90-A(frozenset(S))==m)
for _ in range(3000):
    x=np.random.dirichlet([1]*3)*90; T(coeur(x,3,A)==(x[0]<=60 and x[1]<=50 and x[2]<=30))
O={tuple(i+1 for i in p):x for p,x in ordres(3,A)}; T(O[1,2,3]==[0,60,30] and not coeur(O[1,2,3],3,A) and O[3,2,1]==[60,30,0] and coeur(O[3,2,1],3,A))
s=shap(3,A); T(s==[F(110,3),F(95,3),F(65,3)]==form(3,A) and coeur([float(x) for x in s],3,A))
T(all(sum(x[i] for i in S)==w for x in [(35,25,15)] for S,w in (((0,1),60),((0,2),50),((1,2),40))))
# hasard : théorèmes sur beaucoup de jeux
random.seed(1)
for _ in range(150):
    n=random.choice((3,4)); val={S:random.randint(0,20) for S in sub(n)}; v=lambda S:val.get(frozenset(S),0); N=frozenset(range(n)); M=faudrait(n,v)
    r=linprog([0]*n,A_ub=[[-(i in S) for i in range(n)] for S in sub(n)],b_ub=[-v(S) for S in sub(n)],A_eq=[[1]*n],b_eq=[v(N)],bounds=[(None,None)]*n)
    T((r.status==0)==(M<=v(N)+1e-7)); T(shap(n,v)==form(n,v) and sum(shap(n,v))==v(N))
    q=[random.randint(1,9) for _ in range(n)]; cv=eco(sorted(q)); T(convexe(n,cv) and all(coeur(x,n,cv) for _,x in ordres(n,cv)) and coeur([float(x) for x in shap(n,cv)],n,cv))
    q=sorted(q); y=[sum(F(q[k]-(q[k-1] if k else 0),n-k) for k in range(i+1)) for i in range(n)]; T(y==shap(n,cout(q)))
for _ in range(400):      # critère à trois
    d={(1,2):random.randint(0,20),(1,3):random.randint(0,20),(2,3):random.randint(0,20),(1,2,3):random.randint(0,20)}; v=tab(d); w=d[1,2,3]
    T((faudrait(3,v)<=w+1e-7)==(sum(d.values())-w<=2*w and max(d.values())<=w))
# votes
def vote(p,q): return lambda S:int(sum(p[i] for i in S)>=q)
T(shap(3,vote((50,49,1),51))==[F(2,3),F(1,6),F(1,6)]); T(shap(6,vote((4,4,4,2,2,1),12))==[F(7,30)]*3+[F(3,20)]*2+[0])
a=F(84*f(8)*f(6),f(15)); pr(a,.00186,t=6e-6); pr((1-10*a)/5,.196); pr(10*a,.0186,t=6e-5); a=F(28*f(8)*f(6),f(15)); pr(a,.00062,t=5e-6); pr(9*a,.0056,t=5e-5); pr((1-9*a)/6,.166)
T(shap(3,vote((40,40,20),51))==[F(1,3)]*3 and shap(3,vote((29,51,20),51))==[0,1,0]); T(shap(4,vote((35,35,20,10),51))==[F(1,3)]*3+[0]); T(shap(3,vote((3,2,1),4))==[F(2,3),F(1,6),F(1,6)])
for _ in range(80):
    n=4; p=[random.randint(1,6) for _ in range(n)]; q=random.randint(sum(p)//2+1,sum(p)); v=vote(p,q); T((faudrait(n,v)<=1+1e-7)==any(v(frozenset(range(n))-{i})==0 for i in range(n)))
# gants, vendeur, briques, divers
g=lambda S:12 if 0 in S and len(S)>1 else 0
T(shap(3,g)==[8,2,2] and coeur([12,0,0],3,g) and not coeur([8,2,2],3,g) and not convexe(3,g)); T(shap(4,g)[0]==9)
O={tuple(i+1 for i in p):x for p,x in ordres(3,g)}; T(O[2,1,3]==[12,0,0] and O[1,2,3]==[0,12,0])
w=tab({(1,2):10,(1,3):20,(1,2,3):20}); T(shap(3,w)==[F(35,3),F(5,3),F(20,3)]); T(coeur([10,0,10],3,w) and coeur([20,0,0],3,w) and not coeur([9,0,11],3,w) and not coeur([15,1,4],3,w))
T(all(g(S)==12*({0,1}<=S)+12*({0,2}<=S)-12*(len(S)==3) for S in sub(3)))
m=lambda S:{(1,):30,(2,):10,(3,):10,(1,2):70,(1,3):50,(2,3):20,(1,2,3):90}.get(tuple(sorted(i+1 for i in S)),0); T(coeur([45,25,20],3,m) and coeur([40,35,15],3,m))
pr(faudrait(3,tab({(1,2):50,(1,3):50,(2,3):50})),75,t=1e-6); pr(faudrait(4,lambda S:12 if len(S)==3 else 0),16,t=1e-6)
q=lambda S:len(S)**2; T(convexe(4,q) and coeur([4]*4,4,q)); T(not coeur([6]*4,4,lambda S:12*sqrt(len(S))))
o=lambda S:10*(len(S)-1) if 0 in S else 0; T(convexe(4,o) and shap(4,o)==[15,5,5,5])
T(shap(3,cout((6,12,100)))==[2,5,93]); T(shap(2,lambda S:{(0,):10,(1,):20,(0,1):50}.get(tuple(sorted(S)),0))==[20,30])
T(shap(3,lambda S:30*(len(S)==3)+20*({0,1}<=S))==[20,20,10]); T(shap(4,cout((6,12,42,42)))==[F(3,2),F(7,2),F(37,2),F(37,2)])
x=lambda S:(30 if S&{0,2} and not 1 in S else 50 if S&{0,2} else 10 if 1 in S else 0); T(shap(3,x)==[F(50,3)]*3)
T(shap(3,lambda S:min(200,sum((100,200,300)[i] for i in S)))==[F(100,3),F(250,3),F(250,3)]); T(shap(2,cout((10,30)))==[5,25])
C=(40,70,130,180); T(shap(4,cout(C))==[10,20,50,100]); T(sum(C)==420)
def solide(y,C): return abs(sum(y)-max(C))<1e-9 and all(sum(y[i] for i in S)<=cout(C)(S)+1e-9 for S in sub(len(C)))
T(solide([10,20,50,100],C) and not solide([45]*4,C) and solide([180*z/420 for z in C],C)); pr(180*40/420,17.1,t=.05); pr(180*130/420,55.7,t=.05); pr(180*180/420,77.1,t=.05)
T(shap(5,cout((40,70,130,180,70)))==[8,F(31,2),F(91,2),F(191,2),F(31,2)])
T(shap(5,lambda S:60*({0,1,3}<=S))==[20,20,0,20,0]); pr(faudrait(3,tab({(1,2):70,(1,3):60,(2,3):50,(1,2,3):85})),90,t=1e-6); T(f(10)==3628800 and 2**9==512 and 2**14==16384)
print(ok,'/',n_)
