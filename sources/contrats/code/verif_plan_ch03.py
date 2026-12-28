# Plan du chapitre 3 : nombres annonces
import numpy as np
from math import exp,log,sqrt
from scipy.optimize import linprog, minimize, brentq
ok=ko=0
def v(n,b,*x):
    global ok,ko
    ok+=bool(b); ko+=not b; print('' if b else 'ECART',n,*x)
# 1. seuil : T jours, p avec/sans effort, prime B si >=K succes, neutre au risque
T,K,p1,p0,c=10,6,.6,.3,3.
def seuil(B):
    V=np.zeros((T+1,T+2)); E=np.zeros((T,T+2),int)
    for n in range(T+2): V[T,n]=B*(n>=K)
    for t in range(T-1,-1,-1):
        for n in range(t+1):
            a=p1*V[t+1,n+1]+(1-p1)*V[t+1,n]-c; b=p0*V[t+1,n+1]+(1-p0)*V[t+1,n]; V[t,n]=max(a,b); E[t,n]=a>=b
    d=np.zeros(T+2); d[0]=1; j=0; pay=0
    for t in range(T):
        e=np.zeros(T+2)
        for n in range(t+1):
            p=p1 if E[t,n] else p0; j+=d[n]*E[t,n]; e[n+1]+=d[n]*p; e[n]+=d[n]*(1-p)
        d=e
    return j,sum(d[K:])*B,V[0,0],E,d@np.arange(T+2)
print('part : 10 par succes, cout moyen',10*p1*T,'effort',T)
for B in(40,60,80,100,150): r=seuil(B); print(B,round(r[0],2),'jours, cout',round(r[1],1),'succes',round(r[4],2),'cout/succes',round(r[1]/r[4],2)); 
E=seuil(100)[3]; print(E[:, :8])
# 2. CARA jour par jour : meilleur contrat sur 2 jours = deux fois le meilleur d'un jour
a_=.1; pH,pL,k=.6,.3,3.
def jour():
    # u=-exp(-a(w-c)); neutre en revenu ; z_S,z_F = exp(-a w)
    # participation E z e^{ak}=1 ; incitation e^{ak}E_H z = E_L z
    A=np.array([[pH,1-pH],[pL,1-pL]]); z=np.linalg.solve(A,[exp(-a_*k),1]); return -np.log(z)/a_
w=jour(); v('un jour',True,w.round(3),'cout',round(pH*w[0]+(1-pH)*w[1],3),'prime',round(w[0]-w[1],3))
# deux jours, contrat libre w_{ij}, effort au 2e jour selon le 1er resultat : minimisation directe
def deux():
    def cost(x): return pH*pH*x[0]+pH*(1-pH)*(x[1]+x[2])+(1-pH)**2*x[3]
    z=lambda x:np.exp(-a_*np.array(x)); e=exp(a_*k)
    def ap(x,i,h): p=pH if h else pL; q=z(x)[2*i:2*i+2]; return (p*q[0]+(1-p)*q[1])*(e if h else 1)
    C=[{'type':'ineq','fun':lambda x,i=i:ap(x,i,0)-ap(x,i,1)} for i in(0,1)]
    C+=[{'type':'ineq','fun':lambda x:1-e*(pH*ap(x,0,1)+(1-pH)*ap(x,1,1))},{'type':'ineq','fun':lambda x:pL*ap(x,0,1)+(1-pL)*ap(x,1,1)-e*(pH*ap(x,0,1)+(1-pH)*ap(x,1,1))}]
    return minimize(cost,[20,8,8,0],constraints=C,method='SLSQP',options={'ftol':1e-13,'maxiter':800})
s=deux(); v('deux jours lineaire',np.allclose(s.x,[2*w[0],w.sum(),w.sum(),2*w[1]],atol=1e-2),s.x.round(2),round(s.fun,3))
# 3. garantie (Carroll) : y=0..100, action connue moyenne 100? moyennes m=50,c=2
y=np.array([0.,50,100])
def garantie(w,A):                      # A : liste (p,c)
    U=max(np.dot(p,w)-c for p,c in A); r=linprog(y-w,A_ub=[-w],b_ub=[-U],A_eq=[np.ones(3)],b_eq=[1]); return r.fun,U
P=np.array([.2,.6,.2]); c=2.; m=P@y; al=sqrt(c/m); print('m',m,'part',al,'garantie',(sqrt(m)-sqrt(c))**2,garantie(al*y,[(P,c)]))
for w in([0,0,20],[0,10,10],[0,0,50],[0,15,20],[0,10,40],[0,5,30]): print(w,garantie(np.array(w,float),[(P,c)]))
rng=np.random.default_rng(0); best=max(garantie(np.r_[0,rng.uniform(0,60,2)],[(P,c)])[0] for _ in range(4000)); v('aucun contrat ne garantit plus',best<=(sqrt(m)-sqrt(c))**2+1e-6,round(best,3))
G=lambda A:max((sqrt(m)-sqrt(c))**2 for m,c in A); print('un cinquieme : c/m =1/25; garantie',(sqrt(50)-sqrt(2))**2)
# plusieurs actions connues
for A in([(50,2),(70,8)],[(50,2),(80,10)],[(50,2),(60,2.4)]): print(A,[(round(sqrt(c/m),3),round((sqrt(m)-sqrt(c))**2,2)) for m,c in A])
# 4. l'employe peut parier : prime (0,0,10) vecue (0,5,10)
pa,pb=np.array([.2,.3,.5]),np.array([.5,.3,.2]); h=np.array([0,5,10.]); v('pari',abs(pa@h-6.5)<1e-9 and abs((pa-pb)@h-3)<1e-9)
# 5. trois onziemes ; une part de coutume
v('3/11',abs(45/5/(45-12)-3/11)<1e-9); f=lambda a,m,c:(1-a)*(m-c/a); v('coutume',abs(f(.3,50,4.5)-24.5)<1e-9 and abs(f(.2,50,4.5)-22)<1e-9)
v('garantie prime',abs(garantie(np.array([0,0,20.]),[(P,2)])[0]-8)<1e-6 and abs(garantie(.2*y,[(P,2)])[0]-32)<1e-6)
c=3.; r=seuil(100); v('seuil',abs(r[0]-8.21)<.01 and abs(r[1]-62.9)<.06 and abs(r[4]-5.46)<.01)
print(ok,'bons',ko,'ecarts')
