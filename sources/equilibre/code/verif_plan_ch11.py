"""Contrôles du plan du chapitre 11 « Quand il manque des titres »."""
import numpy as np
from fractions import Fraction as F
from scipy.optimize import brentq, minimize_scalar, fsolve
ok=0
def v(nom,a,b,t=1e-9):
    global ok; assert abs(a-b)<=t,(nom,a,b); ok+=1
# 1. économie « deux paniers » : totaux (4,4), A met 3/4 dans le blé, B 1/4 ; A a w paniers
sig=lambda w,a=F(3,4),b=F(1,4),T=4:(a*w+b*(T-w))/T
p=lambda w:sig(w)/(1-sig(w))
v("p1",p(F(3)),F(5,3)); v("p2",p(F(1)),F(3,5)); v("p AD",p(F(2)),1)
# 2. avec une limite K sur chaque titre
for K in (0,1,4,10,100,1000):
    K=F(K); w1=2+4/(4+K); p1=(5+K)/(3+K); p2=1/p1; w2=4-w1
    v("w1",3-K*(p1-1)/(p1+1),w1); v("prix",p(w1),p1); v("w2",1+K*(1-p2)/(1+p2),w2); v("prix2",p(w2),p2)
    # à la limite, A voudrait encore échanger ; et B aussi
    u=(p1-1)/(p1+1); assert u/w2-u/w1>0; ok+=1
# meilleur réponse de A aux prix : utilité concave en k, dérivée >0 jusqu'à K
for K in (1.,10.,100.):
    p1=(5+K)/(3+K); u=(p1-1)/(p1+1)
    f=lambda k:.5*np.log(3-k*u)+.5*np.log(1+k*u)
    ks=np.linspace(0,K,2001); assert np.argmax(f(ks))==2000; ok+=1
# 3. un peu plus d'huile dans l'état 2 : l'équilibre revient, avec d'énormes portefeuilles
def proche(eps):
    # A : (3,3) puis (1,1+eps) ; B : (1,1) puis (3,3). Équilibre à tous les titres contingents (Negishi)
    e=np.array([[[3,3],[1,1+eps]],[[1,1],[3,3]]],float); T=e.sum(0); s=np.array([[.75,.25],[.25,.75]])
    def pr(al): return np.array([[.5*(al*s[0,j]+(1-al)*s[1,j])/T[i,j] for j in(0,1)] for i in(0,1)])
    g=lambda al:(pr(al)*e[0]).sum()-al
    al=brentq(g,.05,.95,xtol=1e-15); P=pr(al); need=al*.5-(P*e[0]).sum(1)  # transferts par état (valeur d'aujourd'hui)
    th=np.linalg.solve(P,need); return P[:,0]/P[:,1],th
for eps in (.4,.1,.04,.01,.001): print("eps",eps,"prix",proche(eps)[0].round(4),"titres de A",proche(eps)[1].round(1))
# 4. la famille : probabilités pi, parts w_s, goûts a,b
def famille(pi,w,a,b):
    pi=np.array(pi,float); w=np.array(w,float); s=a*w+b*(1-w)
    rho=(pi/(1-w)).sum()/(pi/w).sum()
    D=(pi*(w-rho*(1-w))/(s*(1-s))).sum()
    return rho,D*(a-b)**2
def V(pi,w,a,b):
    pi=np.array(pi);w=np.array(w);s=a*w+b*(1-w)
    return (pi*(np.log(w)-a*np.log(s)-(1-a)*np.log(1-s))).sum(),(pi*(np.log(1-w)-b*np.log(s)-(1-b)*np.log(1-s))).sum()
rng=np.random.default_rng(0)
for _ in range(300):
    q=rng.uniform(.1,.9);w=rng.uniform(.1,.9,2);a,b=rng.uniform(.05,.95,2);pi=np.array([q,1-q])
    rho,D=famille(pi,w,a,b);h=1e-5
    Vp,Vm=V(pi,w+h,a,b),V(pi,w-h,a,b); dA=(Vp[0]-Vm[0])/2/h; dB=(Vp[1]-Vm[1])/2/h
    v("D",dA+dB/rho,D/rho,1e-4*(1+abs(D/rho)))   # mu_A=1, mu_B=rho
for w in (.2,.5,.8): v("sans risque",famille([.3,.7],[w,w],.75,.25)[1],0)
v("memes gouts",famille([.3,.7],[.2,.9],.4,.4)[1],0); v("symetrique",famille([.5,.5],[.75,.25],.75,.25)[1],0)
def gain(pi,w,a,b,c0B=1.):
    rho,D=famille(pi,w,a,b); w=np.array(w); mA,mB=1.,rho  # aujourd'hui : ln c, c0=1/mu
    V0=V(pi,w,a,b)
    # déplacer t paniers (part), chacun garde son bien-être, reste de sacs d'aujourd'hui
    def reste(t):
        V1=V(pi,w+t,a,b); return (1/mA)*(1-np.exp(V0[0]-V1[0]))+(1/mB)*(1-np.exp(V0[1]-V1[1]))
    lo,hi=-w.min()+1e-3,1-w.max()-1e-3
    r=minimize_scalar(lambda t:-reste(t),bounds=(lo,hi),method="bounded",options=dict(xatol=1e-10)); return rho,D,r.x,reste(r.x),reste(r.x)/(1/mA+1/mB)
for pi,w,a,b in [((.9,.1),(.75,.25),.75,.25),((.1,.9),(.75,.25),.75,.25),((.8,.2),(.75,.25),.75,.25),((.8,.2),(.75,.25),.9,.1),((.8,.2),(.8,.2),.9,.1),((.9,.1),(.8,.1),.9,.1),((.8,.2),(.75,.25),1,0),((.75,.25),(.75,.25),.75,.25),((.5,.5),(.9,.3),.9,.1),((.5,.5),(.75,.5),.75,.25),((.5,.5),(.75,.5),1,0),((.9,.1),(.9,.1),.9,.1)]:
    print(pi,w,a,b,[round(float(x),5) for x in gain(pi,w,a,b)])
# théorème à deux états : D non nul si et seulement si h(w1) != h(w2) et w1 != w2
for _ in range(500):
    q=rng.uniform(.1,.9);w=rng.uniform(.05,.95,2);a,b=rng.uniform(.05,.95,2);pi=np.array([q,1-q])
    rho,D=famille(pi,w,a,b);s=a*w+b*(1-w);h=w*(1-w)/s/(1-s);g=1/(1-w)-rho/w
    v("esp g",(pi*g).sum(),0,1e-9*max(1,abs(g).max())); v("cov",(pi*g*h).sum()*(a-b)**2,D,1e-8)
    assert np.sign(round(D,9))==np.sign(round((h[1]-h[0])*(w[1]-w[0])*(a-b)**2,9)); ok+=1
res=[]
for q in (.5,.75,.25,.8,.2,.9,.1):
    for w1 in (.1,.2,.25,.3,.4,.5,.6,.7,.75,.8,.9):
        for w2 in (.1,.2,.25,.3,.4,.5,.6,.7,.75,.8,.9):
            if w1>w2:
                for a in (.75,.8,.9):
                    r=gain((q,1-q),(w1,w2),a,1-a); res.append((r[4],q,w1,w2,a,r[0],r[1],r[2]))
res.sort(reverse=True)
for r in res[:8]+[x for x in res if x[1]==.5 and x[4]<=.8][:8]: print([round(float(x),5) for x in r])
print(ok,"bons")
# échelle : ce que rapporterait un marché complet, dans l'exemple central (0,9 ; 0,3), a=0,9, b=0,1
pi,w,a,b=(.5,.5),(.9,.3),.9,.1; rho=famille(pi,w,a,b)[0]; V0=V(pi,w,a,b)
def comp(x): V1=V(pi,np.array([x,x]),a,b); return (1-np.exp(V0[0]-V1[0]))+(1-np.exp(V0[1]-V1[1]))/rho
r=minimize_scalar(lambda x:-comp(x),bounds=(.05,.95),method="bounded")
print("complet : part",r.x,"gain relatif",comp(r.x)/(1+1/rho),"titre seul",gain(pi,w,a,b)[4])
g=gain(pi,w,a,b); s=np.array(w)*.8+.1; print("rho",g[0],18/7,"D",g[1],"t",g[2],"parts du ble",s,"prix",s/(1-s))
s=(np.array(w)+g[2])*.8+.1; print("prix apres",s/(1-s))
