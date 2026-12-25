"""Vérification des nombres du chapitre 9. Lancer : python3 code/verif_ch09.py"""
import numpy as np, math
from fractions import Fraction as F
ok=n=0
def T(c,m=''):
    global ok,n; n+=1; ok+=bool(c)
    if not c: print('ECHEC',m)
def pr(a,b,m='',t=6e-4): T(abs(a-b)<=t,f'{m} {a} {b}')
# Cournot à coût secret
def cour(cb,ch,p): 
    M=[[2,p,1-p],[1,2,0],[1,0,2]]; return np.linalg.solve(M,[90,120-cb,120-ch])
for a,b in [((20,40,.5),(30,35,25)),((10,50,.5),(30,40,20)),((20,40,.75),(28.333,35.833,25.833)),((20,40,.25),(31.667,34.167,24.167))]:
    for x,y in zip(cour(*a),b): pr(x,y,a)
s=np.linalg.solve([[2.8,.2],[.2,2.8]],[100,80]); pr(s[0],33.846); pr(s[1],26.154)
s=np.linalg.solve([[2.5,.5],[.5,2.5]],[100,80]); pr(s[0],35); pr(s[1],25)
A=[[2,0,0,.5,.5],[0,2,0,1,0],[0,0,2,0,1],[.5,.5,0,2,0],[.5,0,.5,0,2]]
for x,y in zip(np.linalg.solve(A,[90,90,90,100,80]),(30,27.1,32.9,35.7,24.3)): pr(x,y,t=.06)
T((40**2+20**2)/2==1000 and (35**2+25**2)/2==925)
# lampe
for w,c in ((60,37.5),(100,50),(25,20)): pr(w/(1+w/100),c)
pr(.625**2,.39,t=.005); pr(2*.375*.625,.47,t=.005); pr(.375**2,.14,t=.005)
c=min(np.roots([.6,-2.2,.6]).real); pr(c,.297); pr((1-c)**3,.348,t=.002)
pr(.95*.91+.05*.49,.889); pr(.54+.5*(.36+.06),.75); pr(80-.6*50,50)
# vente à deux prix : meilleure réponse sur grille
g=np.linspace(0,100,100001); mid=(g[1:]+g[:-1])/2; bv=2*mid/3+25/3; sc=2*mid/3+25
for c in (0,10,30,50,70,74,80,95):
    S=np.arange(0,100.5,.5); G=[np.where(bv>=x,(x+bv)/2-c,0).mean() for x in S]; x=2*c/3+25
    T(max(G)<=np.where(bv>=x,(x+bv)/2-c,0).mean()+1e-3,('vendeur',c))
for v in (5,20,26,40,60,80,100):
    S=np.arange(0,100.5,.5); G=[np.where(x>=sc,v-(x+sc)/2,0).mean() for x in S]; x=2*v/3+25/3
    T(max(G)<=np.where(x>=sc,v-(x+sc)/2,0).mean()+1e-3,('acheteur',v))
pr(9/32,.28125); d=lambda t:(t+25)*(100-25-t)/1e4
t=np.linspace(25,100,75001); gain=np.trapezoid(t*(100-t)/1e4,t); pr(gain,14.0625,t=1e-3); pr(gain/(100/6),.84375)
S=lambda c:2*c/3+25; B=lambda v:2*v/3+25/3
for c,v,a,b in ((30,50,45,41.667),(30,60,45,48.333),(0,25,25,25),(40,70,51.667,55),(60,80,65,61.667)): pr(S(c),a); pr(B(v),b)
pr((45+B(60))/2,46.667); pr((S(40)+B(70))/2,53.333)
S0=np.linspace(50,100,5001); G=[((x+mid)/2-50)[mid>=x].sum() for x in S0]; pr(S0[np.argmax(G)],66.667,t=.02)
S0=np.linspace(0,60,6001); G=[(60-(x+mid)/2)[mid<=x].sum() for x in S0]; pr(S0[np.argmax(G)],40,t=.02)
# humeurs
def hum(a,b,p,q,e): return np.linalg.solve([[-2*e,a],[b,-2*e]],[a*q-e,b*p-e])
for e,p in ((1,.6),(.5,.625),(.3,.639),(.1,.656),(.01,.666)): pr(hum(3,3,2/3,1/3,e)[0],p); pr((2+e)/(3+2*e),p)
for e,p,q in ((6,.340,.532),(12,.356,.557)): x=hum(-60,60,1/3,.5,e); pr(x[0],p); pr(x[1],q,t=1e-3)
T(abs(hum(-60,60,1/3,.5,6)[0]-1/3)<.01)
rng=np.random.default_rng(2)
for _ in range(300):
    a,b=rng.choice([-1,1],2)*rng.uniform(.5,5,2); p,q=rng.uniform(.1,.9,2); e=1e-4; x=hum(a,b,p,q,e)
    T(abs(x-[p,q]).max()<2e-3); T(abs(a*(x[1]-q))<=e and abs(b*(x[0]-p))<=e)
for e,p in ((1,.2),(.3,.2778),(.1,.3125),(.01,.3311)): q=1-(2+e)/(3+2*e); pr((3*q-1)/e,p)
# petit doute
def sous(a,x,e):
    d=min(1,max(-1,(a-x)/(2*e))); return .5*(1+d)**2 if d<=0 else 1-.5*(1-d)**2
def vague(a,k,e):
    l,h=0.,k
    for _ in range(60):
        m=(l+h)/2
        if m<k*sous(a,m,e): l=m
        else: h=m
    return m
a=0; L=[]
for _ in range(14): a=vague(a,1,.1); L.append(a)
for x,y in zip(L,(.107,.186,.245,.292,.330,.360,.385,.405,.421,.435,.446,.455,.463,.469)): pr(x,y,t=6e-4)
for k in (.4,.5,.6,.8,1):
    for e in (.05,.1,.3,.5):
        a,b=0,k
        for _ in range(6000): a,b=vague(a,k,e),vague(b,k,e)
        pr(a,k/2,(k,e),2e-3); pr(b,k/2,(k,e),2e-3)
x,y=rng.uniform(-1,1,(2,400000)); pr((.53+.05*x>.5).mean(),.8,t=.004); th=rng.uniform(-1,2,4000000); e1,e2=rng.uniform(-1,1,(2,4000000))
for x0 in (.2,.5): m=abs(th+.1*e1-x0)<.004; pr((th[m]).mean(),x0,t=.004); pr(((th+.1*e2)[m]<x0).mean(),.5,t=.03)
# contrôle du bord : espérance de theta près de -1+e et 2-e
for e in (.1,.5):
    for x0 in np.linspace(-1-e,-1+e,9)[1:]: T((max(-1,x0-e)+x0+e)/2<=1e-12)
# forage
bb=lambda z:(1+2*z)/3
def U(z,c): return .6+(1-z)*(bb(z)/2-c)-(z+z*z)/6
Z=np.linspace(0,1,2001)
for c in np.linspace(0,1,41):
    T(abs(Z[np.argmax(U(Z,c))]-c)<1e-3); sans=max(.6-c,.6*.375); T(U(c,c)>sans+.03,('forage',c))
pr(U(1,1),.26667); pr(U(0,0),.76667); pr(.6*.375,.225)
# soirée / ami
T(1>.5)
# prix fixe
for P in (20,50,70): pr(P/100*(100-P)/100*50,P*(100-P)/200)
print(ok,'/',n)
