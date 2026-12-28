# Nombres du plan de « Theorie des contrats ». Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import linprog, minimize, brentq
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
r=round
# --- ch. 1 : trois efforts, deux resultats, u = racine
P=[.2,.5,.8]; c=[0,1,3]; U=4
def cout(k,c=c):                      # moindre cout moyen, par optimisation directe
    p=P[k]; f=lambda u:p*u[0]**2+(1-p)*u[1]**2
    g=[{'type':'ineq','fun':lambda u:p*u[0]+(1-p)*u[1]-c[k]-U}]
    for j in range(3):
        if j!=k: g.append({'type':'ineq','fun':lambda u,j=j:(p-P[j])*(u[0]-u[1])-c[k]+c[j]})
    s=minimize(f,[U+4,U],constraints=g,bounds=[(0,None)]*2,method='SLSQP',options={'ftol':1e-13,'maxiter':500}); return s
C=[cout(k).fun for k in range(3)]; v('couts',[r(x,2) for x in C]==[16,27.78,56.11])
v('vus',[(U+x)**2 for x in c]==[16,25,49])
v('seuils caches',r((C[1]-C[0])/.3,1)==39.3 and r((C[2]-C[1])/.3,1)==94.4 and r(9/.3,6)==30 and r(24/.3,6)==80)
lo=lambda k,c:max([(c[k]-c[j])/(P[k]-P[j]) for j in range(3) if j<k]+[-1e9]); hi=lambda k,c:min([(c[j]-c[k])/(P[j]-P[k]) for j in range(3) if j>k]+[1e9])
v('milieu possible',r(lo(1,c),2)==3.33 and r(hi(1,c),2)==6.67)
d=[0,3,4]; v('milieu impossible',r(lo(1,d),6)==10 and r(hi(1,d),2)==3.33 and .5*(d[0]+d[2])<d[1] and .5*(P[0]+P[2])==P[1])
# punir une fois sur dix mille, u = ln, e = 1, U = 0
e=1;a,b=1e-4,1e-2; g=e/(b-a); uS=e+a*g; uE=uS-g; m=(1-a)*np.exp(uS)+a*np.exp(uE); v('mirrlees',r(g,1)==101 and .009<m/np.exp(1)-1<.0105 and abs((1-a)*uS+a*uE-e)<1e-12); print('  surcout',m/np.exp(1)-1)
# --- ch. 2 : dette ou part
D=40; p=1-D/100; v('dette',r(p*D+(1-p)*20,9)==32 and p==.6)
s=np.linspace(0,1,100001); q=.8*(1-s); v('part',r((s*(20+80*q)).max(),2)==27.56); x=np.linspace(20,100,80001); v('dette max',r(((1-x/100)*x+x/100*20).max(),6)==36)
# --- ch. 3 : part robuste (Carroll)
al=np.linspace(.01,1,9901); G=(1-al)*(100-25/al); v('robuste',r(al[G.argmax()],2)==.5 and r(G.max(),6)==25==(10-5)**2)
# --- ch. 4 : equipe
v('equipe',r(4*(.25-.25**2/2),3)==.875 and 4*.5==2)
# --- ch. 5 : tournoi, bruits uniformes sur [-10,10], cout e^2/20, ecart de prix 20
F=lambda d:np.where(d<0,(20+d)**2/800,1-(20-d)**2/800); E=np.linspace(0,20,20001); T=20*F(E-10)-E**2/20
v('tournoi',r(E[T.argmax()],2)==10 and r(T.max(),6)==5 and r(float(T[0]),6)==2.5)
# --- ch. 7 : etaler la recompense, u = racine
f=lambda T:T*.16*(5/T)**2; v('etaler',(r(f(1),9),r(f(2),9),r(f(10),9))==(4,2,.4))
# --- ch. 8 : carriere de cinq ans, variances 4 (talent) et 12 (hasard)
w=[4/(4*n+12) for n in range(1,5)]; v('carriere',[r(sum(w[t:]),2) for t in range(5)]==[.76,.51,.31,.14,0])
# --- ch. 10 : parole donnee
def eff(d):
    e=np.linspace(0,1,100001); return e[(e**2/2<=d/(1-d)*(e-e**2/2)+1e-12)].max()
v('parole',r(eff(.3),3)==.6 and eff(.5)==1 and eff(.8)==1)
# --- ch. 11 : investir a moitie
v('blocage',10*10-50==50 and 10*5-12.5==37.5 and 1-37.5/50==.25)
# --- ch. 12 : ce que l'on peut promettre
v('promettre',r(.8*(150-15/.3),6)==80 and .8*150-100==20)
print(ok,'bons',ko,'ecarts')
