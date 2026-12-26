# Nombres du plan du chapitre 6 : richesse 100, perte 72, utilite racine ; accident 1 fois sur 4 (prudents), 1 fois sur 2 (exposes)
from math import sqrt
from scipy.optimize import brentq, minimize_scalar
W,D,p,q=100.,72.,.25,.5
U=lambda r,a,b:(1-r)*sqrt(a)+r*sqrt(max(b,0))
print('connus : exposes',W-q*D,sqrt(W-q*D),'prudents',W-p*D,round(sqrt(W-p*D),3),'primes',q*D,p*D)
print('sans assurance', round(U(q,W,W-D),3), round(U(p,W,W-D),3))
u=4+sqrt(34); v=16-u; a,b=u*u,v*v; UB=U(p,a,b)
print('tri : a,b',round(a,2),round(b,2),'prime',round(W-a,2),'versement net de prime',round(b-(W-D),2),'indemnite',round(D-(a-b),2),'part couverte',round(1-(a-b)/D,3),'U',round(UB,4),'equiv',round(UB**2,2),'cout',round(W-p*D-UB**2,2),'envie exposes',U(q,a,b))
print('expose prend le contrat complet des prudents', round(sqrt(W-p*D),3),'> 8 ; perte assureur', (q-p)*D)
def mel(h):
    r=h*q+(1-h)*p; m=W-r*D
    s=minimize_scalar(lambda x:-U(p,x,(m-(1-r)*x)/r),bounds=(m,W),method='bounded',options={'xatol':1e-9}); return -s.fun,s.x,(m-(1-r)*s.x)/r
hs=brentq(lambda h:mel(h)[0]-UB,1e-4,.95); print('h* (un contrat commun attire tous)',round(hs,4),mel(hs))
# ecremage : contrat commun complet a h=.5
for h in (.1,.5):
    r=h*q+(1-h)*p; m=W-r*D; print('commun h',h,'prix',round(r*D,2),'reste',round(m,2),'U',round(sqrt(m),3))
def paire(h,v):           # exposes couverts a v, prudents avec ce qui reste
    m=(W-p*D)-(v-(W-q*D))*h/(1-h); s=sqrt(v); f=lambda x:U(q,x,(m-(1-p)*x)/p)-s
    if f(m)<0: return 0,0,0
    x=brentq(f,m,m/(1-p)); y=(m-(1-p)*x)/p; return U(p,x,y),x,y
def mws(h):
    lo=W-q*D; vs=[lo+i*(W-p*D-lo)/6000 for i in range(6000)]; return max((paire(h,v)+(v,)) for v in vs)
for h in (.05,.1,.15,.2,.25,.3,.35,.4): z=mws(h); print('paire h',h,'U',round(z[0],4),'a,b',round(z[1],1),round(z[2],1),'exposes',round(z[3],2),'melange',round(mel(h)[0],4))
g=lambda h:paire(h,64.001)[0]-paire(h,64)[0]; print('h** (subvention utile)',round(brentq(g,.05,.8),4))
print('ecremage (93,46) contre 73 :', U(q,93,46), '<', sqrt(73), '<', U(p,93,46), '; profit par prudent', 82-(.75*93+.25*46))
