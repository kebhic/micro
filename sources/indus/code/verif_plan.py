# Nombres du plan de D2, recalcules numeriquement (balayage), et non par les formules du texte
import numpy as np
from scipy.optimize import minimize_scalar as M
def mx(f,a,b): r=M(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}); return r.x,-r.fun
ok=ko=0
def c(n,v,a,t=.06):
    global ok,ko
    for x,y in zip(v,a):
        if abs(x-y)<=t: ok+=1
        else: ko+=1; print("ECART",n,x,y)
# 1 perte critique : marge 40, prix 100, hausse 5
L=[l for l in np.linspace(0,1,100001) if 45*(1-l)>=40]; c("perte",[100*max(L)],[11.1])
# 1bis deux produits : q = 120 - 2p + p', cout 30
q=lambda x,y:120-2*x+y
x=30.
for _ in range(200): x=mx(lambda z:(z-30)*q(z,x),30,150)[0]
c("prix",[x,q(x,x),(x-30)*q(x,x)],[60,60,1800])
c("test",[33*q(63,60),33*q(63,63),100*(1-q(63,60)/60),100*(1-q(63,63)/60),100*5/55],[1782,1881,10,5,9.09])
J=mx(lambda z:(z-30)*q(z,z),30,119); c("cellophane",[*J,(78.75-30)*q(78.75,78.75)],[75,2025,2010.9])
s=[43.70,30.86,25.44]; c("hhi",[sum(s),sum(x*x for x in s)],[100,3509],1)
# 2 rue circulaire : 100 clients, t=40, F=40, meilleures reponses
def prix(n,t=40):
    p=1.
    for _ in range(300): p=mx(lambda x:x*(1/n+(p-x)/t),0,p+t/n)[0]
    return p
c("cercle",[prix(10),100*prix(10)/10],[4,40]); cout=[n*40+100*40/(4*n) for n in range(1,30)]; c("opt",[1+int(np.argmin(cout))],[5])
# 3 deux qualites 2 et 1, gouts de 0 a 100
a=b=10.
for _ in range(400):
    a=mx(lambda p:p*(100-(p-b)),0,200)[0]; b=mx(lambda p:p*((a-p)-p),0,a/2)[0]
c("qual",[a,b,a*(100-a+b)/(b*(a-2*b))],[57.1,14.3,8])
# 4 publicite : q = 100 p^-2 A^.1, c=10
from scipy.optimize import minimize
r=minimize(lambda z:-((np.exp(z[0])-10)*1e5*np.exp(-2*z[0]+.1*z[1])-np.exp(z[1])),[3,3],method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-10,maxiter=9999))
p,A=np.exp(r.x); c("pub",[p,100*A/(p*1e5*p**-2*A**.1)],[20,5],.01)
# 5 bien durable, d=.8
def pi(r):
    p2=mx(lambda p:p*(r-p),0,r)[0]; p1=r-.8*(r-p2); return p1*(100-r)+.8*p2*(r-p2)
r,v=mx(pi,0,100); c("coase",[r,r-.8*(r/2),r/2,v,mx(lambda p:p*(100-p),0,100)[1]],[75,45,37.5,2250,2500])
# 6 capacite, demande 120-Q
f=lambda K:mx(lambda q:q*(120-K-q),0,120)[1]
c("entree",[f(80),80*40,*mx(lambda K:K*(120-K-mx(lambda q:q*(120-K-q),0,120)[0]),0,119)],[400,3200,60,1800],.1)
# 8 innovation 60->50, demande 100-Q
m=lambda k:mx(lambda p:(p-k)*(100-p),k,100)[1]
qe,qi=20.,10.
for _ in range(200): qe=mx(lambda q:q*(50-q-qi),0,50)[0]; qi=mx(lambda q:q*(40-q-qe),0,40)[0]
c("innov",[m(50)-m(60),10*40,m(50)-qi*qi],[225,400,525],.1)
# 9 entente : demande simple ou double
c("cycle",[min(d for d in np.linspace(.4,.9,50001) if 2/2<=d/(1-d)*1.5/2)],[.571],.001)
# 10 fusion : 120-Q, couts 30
def P(cs):
    q=[10.]*len(cs)
    for _ in range(600): q=[mx(lambda x:x*(120-k-x-sum(q)+q[i]),0,120)[0] if False else max(0,(q[i]+(120-k-sum(q)+q[i])/2)/2) for i,k in enumerate(cs)]
    return 120-sum(q)
c("fusion",[P([30]*3),P([30]*2),P([7.5,30])],[52.5,60,52.5],.01)
# 11 deux marges : demande 100-p, cout 20
rep=lambda w:mx(lambda p:(p-w)*(100-p),w,100)[0]
w,g=mx(lambda w:(w-20)*(100-rep(w)),20,99); p=rep(w)
c("deux marges",[w,p,g,(p-w)*(100-p),m(20),(100-p)**2/2,40**2/2],[60,80,800,400,1600,200,800],.1)
# 12 regulation : couts 20 ou 40, une chance sur deux ; rente du bon = 20*D(pH)
S=lambda p:(100-p)**2/2
pH=mx(lambda p:.5*(S(p)+(p-40)*(100-p))-.5*20*(100-p),40,100)[0]; c("regul",[pH],[60])
c("pme",[1286140+80531-19179+12088],[1359580])
print(ok,"bons,",ko,"ecarts")
