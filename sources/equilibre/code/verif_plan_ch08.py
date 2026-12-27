# Nombres du plan du chapitre 8 (Atteindre), recalcules.
import numpy as np
from math import sqrt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,fsolve
ok=ko=0
def c(n,x,y,t=.0051):
    global ok,ko
    if np.allclose(x,y,atol=t): ok+=1
    else: ko+=1; print('ECART',n,x,y)
# 1. Exemple principal : ou mene le tatonnement ? P' = z1 = -Z(t)/P
s=2/7; Zt=lambda t:s*t**3-t*t+t-s
def fin(P0): return solve_ivp(lambda u,P:[-Zt(P[0]**(1/3))/P[0]],(0,4000),[P0],rtol=1e-9,atol=1e-12,method='LSODA').y[0,-1]
for a,b in((.02,.125),(.9,.125),(1.1,8),(20,8)): c(('bassin',a),fin(a),b,.02)
# 2. Pas a pas : z1=K/P-L, K=L=5 (deux personnes, racine) ; P <- P + lam*z
def orbite(lam,P=1.1,n=4000,k=8):
    for i in range(n): P=P+lam*(5/P-5)
    o=[]
    for i in range(k): P=P+lam*(5/P-5); o.append(P)
    return np.round(o,4)
c('seuil',2/5,.4)
for lam in(.1,.3,.39,.45,.5,.52,.55,.58): print('pas',lam,orbite(lam))
def lyap(lam,P=1.1,n=20000):
    L=0
    for i in range(n): L+=np.log(abs(1-lam*5/P**2)); P=P+lam*(5/P-5)
    return L/n
print('lyapunov',[(l,round(lyap(l),3)) for l in(.45,.52,.55,.57,.58,.6)])
# 3. Scarf : i possede 1 de i, veut autant de i que de i+1 ; variante : i possede e de i et 1-e de i+1
def z(p,e=1.): 
    w=e*p+(1-e)*np.roll(p,-1); m=w/(p+np.roll(p,-1)); return m+np.roll(m,1)-e-(1-e)
def J(e): h=1e-6; p=np.ones(3); return np.array([(z(p+h*np.eye(3)[j],e)-z(p-h*np.eye(3)[j],e))/2/h for j in range(3)]).T
for e in(1,.9,.7,.5,.2,0): print('scarf e=',e,np.round(np.linalg.eigvals(J(e)),4))
# variante de Hirota : i possede 1 d'un autre bien
# 4. Newton : z(t)=exp(-t) z(0) sur Scarf
def newton(u,q): p=np.r_[q,1]; h=1e-6; D=np.array([(z(np.r_[q+h*np.eye(2)[j],1])-z(np.r_[q-h*np.eye(2)[j],1]))[:2]/2/h for j in range(2)]).T; return -np.linalg.solve(D,z(p)[:2])
q0=np.array([1.3,.7]); S=solve_ivp(newton,(0,8),q0,rtol=1e-9,atol=1e-11,t_eval=[0,1,2,4,8]); Zs=np.array([z(np.r_[q,1])[:2] for q in S.y.T]); print('newton scarf',S.y.T.round(4).tolist(),(Zs/Zs[0]).round(4).tolist())
c('exp',Zs[1]/Zs[0],np.exp(-1),1e-4); c('newton fin',S.y[:,-1],[1,1],.002)
# 5. Suivre l'arc du chapitre 6 dans l'exemple principal, depuis un prix q0 : a=(.05, .05 q0)
for t0 in(.3,.7,.95,1.05,1.3,1.6,2.5):
    A=lambda t:.025*(t0**3-t**3); sig=lambda t:A(t)/(A(t)+Zt(t)); # a l'equilibre simple t0 ; on suit en t vers le cote ou sigma monte
    d=1e-3; dirn=1 if 0<sig(t0+d)<1 else -1; t=t0
    while True:
        t+=dirn*1e-4
        if min(abs(t-x) for x in(.5,1,2))<2e-4 or t<.05 or t>6: break
    print('arc depuis',t0,'->',round(t,2))
# 6. Echanger au mauvais prix : A (10,0), B (0,10), racine(xy) ; au prix 2 (huile par ble), A vend d
for d in(1,2,3):
    A=np.array([10-d,2*d]); B=np.array([d,10-2*d]); q=(A[1]+B[1])/(A[0]+B[0]); wA=A@[q,1]; print('faux prix',d,'U apres echange',np.sqrt(A.prod()).round(3),np.sqrt(B.prod()).round(3),'final A',wA/2,10-wA/2)
print(ok,'bons',ko,'ecarts')
