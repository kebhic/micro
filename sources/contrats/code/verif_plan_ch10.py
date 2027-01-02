# Plan du chapitre 10 : nombres, et conditions testees par recherche directe.
import numpy as np
from scipy.optimize import linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
rng=np.random.default_rng(10)
def tient(c,V,d,aA=0,aV=0):
    """existe-t-il un fixe f et une prime b que chacun veut respecter ? gains par jour : acheteur V-f-b, vendeur f+b-c"""
    k=d/(1-d); A=[];B=[]
    A.append([k,1+k]);B.append(k*(V-aA))           # b <= k (V-f-b-aA)
    A.append([-k,-1-k]);B.append(-c-k*c-k*aV)      # c <= b + k (f+b-c-aV)
    return linprog([0,0],A_ub=A,b_ub=B,bounds=[(None,None),(0,None)]).status==0
b=True
for _ in range(400):
    c,V=rng.uniform(1,10),rng.uniform(1,30); d=rng.uniform(.05,.95); aA,aV=rng.uniform(0,3,2); z=d/(1-d)*(V-c-aA-aV)-c
    if abs(z)>1e-6: b&=tient(c,V,d,aA,aV)==(z>0)
v('tenir parole, 400 tirages',b)
v('exemple',not tient(20,40,.49) and tient(20,40,.51))
e=np.linspace(0,1,100001)
for d in (.1,.3,.45,.5,.8):
    m=e[(20*e**2<=d/(1-d)*(40*e-20*e**2)+1e-12)].max(); v('soin %s'%d,abs(m-min(1,2*d))<2e-5)
k=.6/.4; v('ecrit',abs(k*(20-20/3)-20)<1e-9 and k*(20-8)<20); v('ailleurs',k*(20-5)>20 and k*(20-7)<20)
v('ensemble',20+5<=1*(18+8) and 20>18 )
v('affiche',abs(27/1.75-15.43)<.01 and 27/28.75<.94)
print(ok,'bons,',ko,'ecart')
