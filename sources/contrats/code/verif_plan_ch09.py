# Plan du chapitre 9 : nombres, et theoremes testes au hasard.
import numpy as np
from scipy.optimize import minimize, linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
rng=np.random.default_rng(9)
# 1. renegocier apres l'effort : huile de Samir, racine ; x = chance qu'il ait travaille ; v = satisfaction du paresseux
def mieux(x,vv,p,D,c):
    """la meilleure nouvelle offre : deux menus (bonne, ratee), chacun garde au moins ce qu'il a"""
    q=p-D; g=c/D; M=vv+c
    f=lambda z:x*(p*z[0]**2+(1-p)*z[1]**2)+(1-x)*(q*z[2]**2+(1-q)*z[3]**2)
    W=lambda z,i:p*z[i]+(1-p)*z[i+1]; L=lambda z,i:q*z[i]+(1-q)*z[i+1]
    C=[{'type':'ineq','fun':lambda z:W(z,0)-M},{'type':'ineq','fun':lambda z:L(z,2)-vv},{'type':'ineq','fun':lambda z:W(z,0)-W(z,2)},{'type':'ineq','fun':lambda z:L(z,2)-L(z,0)}]
    z0=np.array([M+(1-p)*g,M-p*g,vv,vv]); r=minimize(f,z0,constraints=C,tol=1e-13,options={'maxiter':500}); return f(z0)-r.fun
xs=lambda vv,p,D,c:D*vv/(p*(1-p)*c/D+D*vv)
v('une fois sur deux',abs(xs(4,.5,.25,1)-.5)<1e-12 and mieux(.49,4,.5,.25,1)<1e-7 and mieux(.55,4,.5,.25,1)>1e-4)
b=True
for _ in range(60):
    p=rng.uniform(.3,.9); D=rng.uniform(.1,p-.05); c=rng.uniform(.3,1.5); vv=p*c/D-c+rng.uniform(.3,4); x=xs(vv,p,D,c)
    b&=mieux(x*.97,vv,p,D,c)<1e-6 and mieux(x+(1-x)*.15,vv,p,D,c)>1e-6
v('seuil general, 60 tirages',b); print('seuil si v=9 :',round(xs(9,.5,.25,1),2),' cout a 1/2 :',.5*29+.5*16)
# 2. cliquet : lent et rapide ; l rapporte 7, h rapporte 10 ; peines lent 4,12 ; rapide 1,3
def separe(Sl,Sh,Fl,Fh,R):
    """existe-t-il des prix qui separent le premier jour, si R est ce que le rapide gagne en se cachant ensuite ?"""
    r=linprog([0,1],A_ub=[[1,-1],[-1,1],[-1,0]],b_ub=[Fl-Fh-R,Sh-Sl,-Sl],bounds=(None,None)); return r.status==0
v('separer : 12 oui, 8 non',separe(4,12,1,3,3) and not separe(4,8,1,3,3))
b=True
for _ in range(300):
    Sl,Fl=sorted(rng.uniform(0,10,2))[::-1]; Fh=Fl+rng.uniform(0,6); Sh=Sl+rng.uniform(0,15); R=Sl-Fl; n=int(rng.integers(1,5)); d=(Sh-Sl)-(Fh-Fl)-n*R
    if abs(d)>1e-6: b&=separe(Sl,Sh,Fl,Fh,n*R)==(d>0)
v('separer, 300 tirages',b)
v('une date',(10-6,7-4,10-3)==(4,3,7)); pi=.25; v('promettre vaut mieux',2*(4*pi+3*(1-pi))==6.5 and 3+4*pi+3*(1-pi)==6.25); v('duree',[separe(4,12,1,3,3*n) for n in (1,2,3)]==[True,True,False])
print(ok,'bons,',ko,'ecart')
