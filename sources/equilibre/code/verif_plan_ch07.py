# Nombres du plan du chapitre 7 (Deplacer), recalcules.
import numpy as np
from math import sqrt
from scipy.optimize import brentq,minimize_scalar
ok=ko=0
def c(n,x,y,t=.0051):
    global ok,ko
    if np.allclose(x,y,atol=t): ok+=1
    else: ko+=1; print('ECART',n,x,y)
# 1. Trois personnes, proportions fixes (ble/huile = k). u = quantite d'huile consommee (ble = k*huile)
k=np.array([1,1/9,1.5]); W=np.array([[3,7],[2,8],[7,3.]])
def Z(q,W): w=W@[q,1]; return (k*w/(q*k+1)).sum()-W[:,0].sum()
def eqs(W): g=np.exp(np.linspace(-9,9,200001)); z=np.array([Z(x,W) for x in g[::20]]); i=np.where(np.sign(z[1:])!=np.sign(z[:-1]))[0]; h=g[::20]; return [brentq(Z,h[j],h[j+1],args=(W,)) for j in i]
def U(q,W): w=W@[q,1]; return np.sqrt(k)*0+w/(q*k+1)               # huile consommee
E0=eqs(W*1.0000001); print('equilibres de depart',E0); print('U0',U(1,W)*(1+k))
for d in(.1,.2,.3,.5,1):
    V=W+np.array([[0,-d],[0,d],[0,0]]); e=eqs(V); print('don',d,np.round(e,4),[np.round(U(q,V)*(1+k),3) for q in e])
C=k/(k+1); m=C*10-W[:,0]; D=m@C; c('D',D,.3,1e-9); c('dW',[-m[2]*(C[2]-C[1])/D,m[2]*(C[2]-C[0])/D],[1.667,-.333])
# 2. Deux personnes : formule dW_A = -|S|/D, exemple principal du chapitre 6 (r=s=2/7), dons de A en huile
s=2/7
def UA(t,r,K=10): P=t**3; return K+(r-t)/P-.5/t**2
def UB(t,s,K=10): return K+s*t**3-t*t-.5*t*t
for t0 in(.5,1,2):
    e=1e-6; tt=brentq(lambda t:s*t**3-t*t+t-(s-e),t0-1e-3,t0+1e-3); print('don de A en t=',t0,'gain par unite',(UA(tt,s-e)-UA(t0,s))/e)
# 3. Detruire : u=-(1/x^2+1/y^2), A a a, B 10
def eq(a): s=lambda p:p**(1/3); f=lambda p:p*a/(p+s(p))+10/(p+s(p))-a; p=brentq(f,1e-9,1e9); x=p*a/(p+s(p)); return p,x,x*s(p)
I=lambda x,y:(1/x**2+1/y**2)**-.5*2**.5
ua=lambda a:I(*eq(a)[1:]); b=minimize_scalar(lambda a:-ua(a),bounds=(1,10),method='bounded'); print('detruire',b.x,-b.fun,eq(b.x),ua(12),ua(15))
c('detruire',[ua(10),-b.fun],[5,5.44])
# formules contre calcul direct. Th. 3 : don infime dans l'exemple a trois
e=1e-6; V=W+np.array([[0,-e],[0,e],[0,0]]); q=brentq(Z,.9,1.1,args=(V,)); c('th3 direct',(U(q,V)-U(1,W))*(1+k)/e,[1.667,-.333,-1.333],.001)
# Th. 2 : dW_A = -|S|/D, en huile ; A prend y=t, B prend x=1/t (sans effet de revenu) ; q=P
for t0 in(.5,1,2):
    P=t0**3; r=s; S=-(1/3)*P**(-2/3)/P*1-(1/3)*P**(-4/3)          # substitution : ble de A = w/P-t/P, ble de B = P^(-1/3)
    h=1e-6; zb=lambda P:(10+r/P-P**(1/3)/P)+P**(-1/3)-10-s; Dd=-(zb(P*(1+h))-zb(P*(1-h)))/(2*h*P)
    c(('th2',t0),S/Dd,{.5:-7,1:14,2:-7}[t0],.01)
print(ok,'bons',ko,'ecarts')
