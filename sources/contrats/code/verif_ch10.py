# Chapitre 10 : nombres du texte ; conditions testees par programmation lineaire.
import numpy as np
from scipy.optimize import linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.0061:np.allclose(a,b,atol=d)
rng=np.random.default_rng(10); K=lambda d:d/(1-d)
def multi(c,V,k,aM=0,aY=0,GY=None):
    """accords lies : f_i, b_i ; toute trahison met fin a tout. Chaque sous-ensemble de trahisons est teste."""
    c,V=np.atleast_1d(c),np.atleast_1d(V); m=len(c); A=[];B=[]
    for s in range(1,2**m):
        I=np.array([(s>>i)&1 for i in range(m)])
        A.append(np.r_[k*np.ones(m),k+I]); B.append(k*(V.sum()-aM))            # Mourad ne paie pas I
        A.append(np.r_[-k*np.ones(m),-k-I]); B.append(-(I@c)-k*(c.sum()+aY))    # Yacine ne soigne pas I
    A.append(-np.ones(2*m)); B.append(-c.sum()-aY); A.append(np.ones(2*m)); B.append(V.sum()-aM)
    Ae=None if GY is None else [np.ones(2*m)]; be=None if GY is None else [GY+c.sum()]
    lo=linprog(np.r_[np.zeros(m),np.ones(m)],A_ub=A,b_ub=B,A_eq=Ae,b_eq=be,bounds=[(None,None)]*m+[(0,None)]*m)
    hi=linprog(-np.r_[np.zeros(m),np.ones(m)],A_ub=A,b_ub=B,A_eq=Ae,b_eq=be,bounds=[(None,None)]*m+[(0,None)]*m)
    return (lo.status==0,lo.fun,-hi.fun) if lo.status==0 else (False,None,None)
b=True
for _ in range(300):
    m=int(rng.integers(1,4)); c=rng.uniform(1,10,m); V=c+rng.uniform(.5,12,m); k=rng.uniform(.1,4); a=rng.uniform(0,2,2); z=k*((V-c).sum()-a.sum())-c.sum()
    if abs(z)>1e-5: b&=multi(c,V,k,*a)[0]==(z>0)
v('tenir, ailleurs, lies : 300 tirages',b)
v('force',pr([K(.5),K(.6),K(.9),.95/1.01,K(.95/1.01)],[1,1.5,9,.94,15.83],.01)); v('moitie',multi(20,40,K(.501))[0] and not multi(20,40,K(.499))[0])
v('primes',pr(multi(20,40,1.5,GY=10)[1:],[5,15]) and pr(multi(20,40,1.5,GY=4)[1:],[14,24]) and pr(multi(20,40,1.5,GY=20)[1:],[0,0]) and pr(multi(20,40,1,GY=8)[1:],[12,12]))
v('affiche',pr([27/1.75,15.43/16.43,15/.75,20/21],[15.43,.939,20,.952]))
e=np.linspace(0,1,200001); S=lambda d:e[(20*e**2<=K(d)*(40*e-20*e**2)+1e-12)].max()
v('soin',pr([S(d) for d in (.1,.2,.25,.3,.35,.45,.5,.8)],[.2,.4,.5,.6,.7,.9,1,1],1e-4)); g=lambda d:40*S(d)-20*S(d)**2; v('gains',pr([g(.3),g(.2),g(.25),g((1-.1**.5)/2)],[16.8,12.8,15,18],.001) and pr([(1-.1**.5)/2,1-.1**.5],[.342,.684],.001))
v('ailleurs',multi(20,40,1.5,2.5,2.5)[0] and not multi(20,40,1.5,3.5,3.5)[0] and pr(20-20/3,13.33) and 20/2==10)
v('lies',not multi(20,38,1)[0] and multi(5,13,1)[0] and multi([20,5],[38,13],1)[0] and multi([20,5,10],[38,13,19],1.0000001)[0] and not multi(10,19,1)[0] and multi([5,30],[25,46],1)[0] and not multi([5,30],[25,42],1)[0] and multi([10,10],[14,30],1)[0] and not multi([20,20],[40,40],K(.45))[0])
v('ecrit',pr([20-20/1.5,30-12,18-12],[6.667,18,6]) and 1.5*14>=20 and 1.5*13<20)
v('partie',20-8<=2/3*19 and 20>2/3*20 and 10<=24 and 16<=21 and pr(2/3*19,12.67))
v('gel',1.5*10==15 and 10+1.5*20==40 and 1.5*18==27 and 2+30==32 and 32-15==17 and 10+15==25)
v('divers',pr([.9/1.02,K(.9/1.02),K(.36),K(.45),K(.45)*20,K(.45)*40,6*7.5],[.882,7.5,.5625,.818,16.36,32.7,45],.03) and 60/3==20)
v('couture',multi(12,30,1)[0] and not multi(12,30,K(.399))[0] and multi(12,30,K(.401))[0] and pr(multi(12,30,1,GY=9)[1:],[3,9]) and not multi(12,30,1,3,4)[0] and multi([12,6],[30,18],1,3,4)[0] and not multi(12,30,1,4,4)[0] and 9+18==27 and 20-9==11 and multi(30,50,1.5001)[0])
print(ok,'bons,',ko,'ecart')
