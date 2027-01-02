# Chapitre 9 : les nombres du texte ; les theoremes testes contre une recherche directe.
import numpy as np, itertools
from math import sqrt,log
from scipy.optimize import minimize, linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.0061:np.allclose(a,b,atol=d)
rng=np.random.default_rng(9)
def soir(x,vv,p=.5,D=.25,c=1.):
    """meilleure offre : deux lignes quelconques (bonne, ratee) pour chacun"""
    q=p-D; g=c/D; M=vv+c
    f=lambda z:x*(p*z[0]**2+(1-p)*z[1]**2)+(1-x)*(q*z[2]**2+(1-q)*z[3]**2)
    W=lambda z,i:p*z[i]+(1-p)*z[i+1]; L=lambda z,i:q*z[i]+(1-q)*z[i+1]
    C=[{'type':'ineq','fun':lambda z:W(z,0)-M},{'type':'ineq','fun':lambda z:L(z,2)-vv},{'type':'ineq','fun':lambda z:W(z,0)-W(z,2)},{'type':'ineq','fun':lambda z:L(z,2)-L(z,0)}]
    z0=np.array([M+(1-p)*g,M-p*g,vv,vv]); r=minimize(f,z0,constraints=C,tol=1e-13,options={'maxiter':500}); return r.x,f(z0)-r.fun
xs=lambda vv,p=.5,D=.25,c=1.:D*vv/(p*(1-p)*c/D+D*vv)
b=True
for _ in range(80):
    p=rng.uniform(.3,.9); D=rng.uniform(.1,p-.05); c=rng.uniform(.3,1.5); vv=p*c/D-c+rng.uniform(.3,4); x=xs(vv,p,D,c)
    b&=soir(x*.97,vv,p,D,c)[1]<1e-6 and soir(x+(1-x)*.15,vv,p,D,c)[1]>1e-6
v('chance de travailler, 80 tirages',b)
v('x*',pr([xs(4),xs(9),xs(16),xs(12),xs(4,.8,.4),xs(5,.5,.25,2),xs(4,.5,.5)],[.5,.69,.8,.75,.8,.385,.8]))
v('offre .8',pr(soir(.8,4)[0],[5.588,4.412,4.706,4.706],.002) and pr(np.square([5.588,4.412,4.706]),[31.2,19.5,22.1],.06)); v('offre .6',pr(soir(.6,4)[0],[6.43,3.57,4.29,4.29]) and pr(4.2857**2,18.4,.06))
v('k au minimum',pr([.2*1.1765**2+.2*(5-.25*1.1765)**2+20,.125*16+8+12.5],[24.706,22.5],.001))
v('gages',[((a+b)/2)**2 for a,b in((7,3),(8,4),(9,5))]==[25,36,49] and [(a*a+b*b)/2 for a,b in((7,3),(8,4),(9,5))]==[29,40,53] and pr(sqrt(400),20))
v('valeur',pr([.25*60-13,.25*80-13,13/.25,.8*(5.5**2*.8+9*.2)+.2*16],[2,7,52,24])); v('vu',(7+9)/4==4 and (11+9)/4==5 and pr([sqrt(29)-1,sqrt(19),(49+27)/4],[4.385,4.359,19],.0006))
# menu d'un jour et cliquet, par programme lineaire
def menu(Rb,Rh,L,F,pi):
    best=-9
    for ql,qf in itertools.product((0,1),repeat=2):   # ce que posent le lent, le rapide
        pl,pf=(L[ql],L[qf]),(F[qf],F[ql])             # peine propre, peine si l'on imite
        r=linprog([1-pi,pi],A_ub=[[-1,0],[0,-1],[-1,1],[1,-1]],b_ub=[-L[ql],-F[qf],L[qf]-L[ql],F[ql]-F[qf]],bounds=(None,None))
        if r.status==0: best=max(best,(1-pi)*(Rb,Rh)[ql]+pi*(Rb,Rh)[qf]-r.fun)
    return best
b=True; n=0
while n<200:
    L0,F0=sorted(rng.uniform(0,8,2))[::-1]; F1=F0+rng.uniform(0,6); L1=L0+rng.uniform(0,14); Rb=L0+rng.uniform(.2,5); Rh=Rb+rng.uniform(0,10); pi=rng.uniform(.05,.95)
    if not (Rb-L0>Rh-L1 and Rh-F1>Rb-F0): continue
    n+=1; r=L0-F0; E=(L1-L0)-(F1-F0); b&=E>0 and pr(menu(Rb,Rh,(L0,L1),(F0,F1),pi),pi*(Rh-F1-r)+(1-pi)*(Rb-L0),1e-6)
v('menu d un jour, 200 tirages',b)
def sep(n,L=(4,12),F=(1,3)):
    s=linprog([0,1],A_ub=[[1,-1],[-1,1]],b_ub=[F[0]-F[1]-n*(L[0]-F[0]),L[1]-L[0]],bounds=[(L[0],None),(None,None)]); return s.fun if s.status==0 else None
v('separer',[sep(n) for n in range(5)]==[6,9,12,None,None]); v('separer, exercices',[sep(n,(4,20)) for n in range(4,6)]==[18,None] and sep(2,(3,10),(1,4))==10 and sep(3,(3,10),(1,4)) is None and sep(3,(5,12),(3,4)) is not None and sep(4,(5,12),(3,4)) is None and sep(2,(5,16),(2,5))==14 and sep(3,(5,16),(2,5)) is None)
def prof(T,Rb,Rh,L,F,pi): # meilleur jour
    return max((T-n-1)*(Rb-L[0])+pi*(Rh-sep(n,L,F))+(1-pi)*(Rb-L[0])+n*(pi*(Rh-F[1])+(1-pi)*(Rb-L[0])) for n in range(T) if sep(n,L,F) is not None)
v('chantier',pr([prof(10,7,10,(4,12),(1,3),.25),prof(6,7,10,(4,12),(1,3),.25),prof(10,8,12,(3,10),(1,4),.2),prof(12,9,14,(5,16),(2,5),.4)],[30.75,6*3.25-.75,52-1.4,50.4],1e-9))
v('menus',pr([menu(7,10,(4,12),(1,3),.25),menu(8,12,(3,10),(1,4),.2),menu(9,14,(5,16),(2,5),.4),12*4.8,12*(.4*9+.6*4),.4*9],[3.25,5.2,4.8,57.6,72,3.6],1e-7))
v('divers',16*1.75>=27>15*1.75 and 4*3*2==24 and .25*4+.75*3==3.25 and 307-162==145)
print(ok,'bons,',ko,'ecart')
