# Chapitre 8 : les nombres du texte, recalcules sans les formules quand c'est possible.
import numpy as np
from math import erf,exp,pi,sqrt
from scipy.optimize import minimize
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.0061:np.allclose(a,b,atol=d)
rng=np.random.default_rng(8); H=lambda n:sum(1/k for k in range(1,n+1))
def pds(k,A=4.,R=12.,q=0):
    S=np.array([[A+q*min(i,j) for j in range(k)] for i in range(k)]); return np.linalg.solve(S+R*np.eye(k),A+q*np.arange(k))
def eff(T,A=4.,R=12.,q=0,beta=1,n=1):
    """pente exacte, verifiee : effet de chaque resultat sur les salaires suivants"""
    e=np.zeros(T)
    for k in range(1,T):
        p=pds(k,A,R,q)/n
        for j in range(k): e[j]+=p[j]*beta**(k-j)
    return e
b=True
for _ in range(60):
    A,R=rng.uniform(.5,9,2); T=int(rng.integers(2,12)); rho=R/A; e=eff(T,A,R)
    b&=pr(e,[sum(1/(rho+k) for k in range(t,T)) for t in range(1,T+1)],1e-9)
    q=A*A/(A+R); K=A/(A+R); b&=pr(eff(T,A,R,q),[1-(1-K)**(T-t) for t in range(1,T+1)],1e-9)
v('les deux theoremes de carriere, 60 tirages',b)
m=lambda z,A=4,R=12,m=10:m+pds(len(z),A,R)@(np.array(z)-m)
v('croire',pr([m([18]),m([18,8]),m([12,8,16]),m([16,4]),m([4,16]),m([16]),m([4]),m([6]),m([14]*3),m([26],6,12,20)],[12,11.2,11,10,10,11.5,8.5,9,12,22]))
v('cinq ans',pr(eff(5),[.76,.51,.31,.14,0])); v('metiers',pr([eff(5,4,36)[0],eff(5,12,12)[0]],[.35,1.28]))
v('huit, vingt-quatre',pr([eff(7)[0],eff(8)[0],eff(23)[0],eff(24)[0],H(25),H(26)],[.996,1.096,1.983,2.021,3.816,3.854],.0006) and eff(23)[0]<2<eff(24)[0])
e=eff(5); v('repos',pr([e[0]/4,e[0]/5,e[0]/6,e[0]/7,e[0]**2,e[0]**2/2],[.19,.15,.13,.11,.58,.29]))
Ph=lambda x:(1+erf(x/sqrt(2)))/2; ph=lambda x:exp(-x*x/2)/sqrt(2*pi); opt=lambda s,d:s*(ph(d/s)-d/s*(1-Ph(d/s)))
v('essai',pr([opt(1,.5),.5/opt(1,.5),opt(2**.5,.5),.5/opt(2**.5,.5)],[.198,2.53,.349,1.43]))
x=rng.normal(10,2,10**6); z=x+rng.normal(0,12**.5,10**6); v('essai, simulation',pr(np.maximum((30+z)/4-10.5,0).mean(),.198,.002))
v('change',pr(eff(5,4,12,1),[.68,.58,.44,.25,0]) and pr(1-.75**20,.997,.0005)); v('oubli',pr([8/4,8/7,2*.75**3],[2,1.14,.84]) and pr(pds(4,4,12,1)[0]*8,.84))
# equipe : covariance directe avec le total
def equipe(n,k,A=4.,R=12.): return np.linalg.solve(n*A+n*R*np.eye(k),A*np.ones(k))[0]
v('equipe',all(pr(equipe(n,k),1/(n*(3+k)),1e-9) for n in (2,3,4) for k in range(1,6)) and pr(eff(5,n=3),[.25,.17,.10,.05,0]) and pr([equipe(2,1),equipe(4,1)],[.125,.0625],1e-9))
# primes : optimisation directe
def primes(r,A=4.,R=12.):
    K=A/(A+R); b2=minimize(lambda b:-(b[0]-b[0]**2/2-r/2*b[0]**2*(A*R/(A+R)+R)),[.5],tol=1e-12).x[0]
    f=lambda b:-( (b[0]+(1-b2)*K)-(b[0]+(1-b2)*K)**2/2-r/2*((b[0]+(1-b2)*K+b2)**2*A+(b[0]+(1-b2)*K)**2*R)); b1=minimize(f,[.3],tol=1e-12).x[0]; return b1,b2,b1+(1-b2)*K
b=True
for _ in range(60):
    A,R=rng.uniform(.5,9,2); r=rng.uniform(.01,1); rho=R/A; b1,b2,a1=primes(r,A,R); B2=1/(1+r*(R/(1+rho)+R)); A1=(1-r*B2*A)/(1+r*(A+R))
    b&=pr([b2,a1,b1],[B2,A1,A1-(1-B2)/(1+rho)],1e-4) and b1<b2 and a1<b2
v('primes, 60 tirages',b); v('primes, nombres',pr([*primes(1/15),*primes(.2),*primes(.25),primes(.1)[1],13/31],[.294,.5,.419,.003,.25,.19,-.039,.211,.158,.4,.419],.001)); v('primes r=0',pr(primes(0),[1,1,1],1e-4)); v('sans apprendre',pr(1/(1+16/15),.48))
# exercices
v('3-5',pr([1/11,1/10,12/13,12*(H(12)-1.5)],[.0909,.1,.923,19.2],.05) and 12/12==1)
v('6-10',pr(eff(3),[.45,.2,0]) and pr(eff(4,12,12),[1.08,.58,.25,0]) and pr([eff(2,4,1)[0],eff(3,4,1)[0]],[.8,1.24]) and pr(eff(10)[:3],[1.27,1.02,.82]) and pr(eff(3,beta=.9),[.39,.18,0]))
g=e-e**2/2; v('11, 12',pr(g,[.471,.380,.262,.133,0],.0006) and pr([g.sum(),e[1]**2],[1.25,.26])); v('13',pr(eff(6),[.88,.63,.43,.27,.125,0]))
v('14-16',pr(eff(5,4,4,2),[.94,.875,.75,.5,0]) and pr([.75**8,.75**9],[.1001,.0751],.0001)); v('18',pr([.25-.25**2/2,.125-.125**2/2,2*(.21875-.1171875)],[.219,.117,.20]))
v('24',pr(eff(4,6,12),[.78,.45,.2,0]) and pr([eff(5,6,12)[0],eff(6,6,12)[0]],[.95,1.09]) and pr(eff(4,6,12,2),[.70,.56,.33,0]) and pr([12/5,1/(1+.05*14.4)],[2.4,.58]))
v('26-28',pr([1/13,eff(3,1,5)[0],eff(3,1,1)[0],eff(4,1,1)[0]],[.08,.31,.833,1.083]))
print(ok,'bons,',ko,'ecart')
