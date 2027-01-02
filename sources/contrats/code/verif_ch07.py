# Chapitre 7 : les nombres du texte, recalcules. Le contrat est optimise sans la formule.
import numpy as np, itertools
from math import log
from scipy.optimize import minimize, brentq
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d)
rng=np.random.default_rng(7); H=lambda T:sum(1/k for k in range(1,T+1))
def contrat(T,p=.5,g=4,ub=5):
    h=[x for t in range(1,T+1) for x in itertools.product((1,0),repeat=t)]
    ch=lambda x:p**sum(x)*(1-p)**(len(x)-sum(x)); q=np.array([ch(x) for x in h])
    A=[q]; b=[T*ub]
    for s in [()]+[x for x in h if len(x)<T]:
        l=np.zeros(len(h))
        for r,sg in((1,1),(0,-1)):
            d=s+(r,)
            for j,x in enumerate(h):
                if x[:len(d)]==d: l[j]+=sg*q[j]/ch(d)
        A.append(l); b.append(g)
    A=np.array(A); b=np.array(b); M=A.T/q[:,None]; u=M@np.linalg.solve(A@M,b); lam=np.linalg.solve(A@M,b)
    return dict(zip(h,u)),float(q@u**2),lam
def niveau(x,p,g,ub):
    T=len(x); n=ub; L=[]
    for t,r in enumerate(x): n+=((1-p)*g if r else -p*g)/(T-t); L.append(n)
    return L
bon=True
for _ in range(40):
    T=int(rng.integers(1,6)); p=rng.uniform(.1,.9); g=rng.uniform(.5,5); ub=p*g*H(T)+rng.uniform(.05,5)
    u,c,lam=contrat(T,p,g,ub); bon&=pr(c,T*ub**2+p*(1-p)*g*g*H(T),1e-6) and min(u.values())>-1e-9 and (lam>0).all()
    for x in itertools.product((1,0),repeat=T): bon&=pr([u[x[:k+1]] for k in range(T)],niveau(x,p,g,ub),1e-6) and pr(sum(niveau(x,p,g,ub)),T*ub+sum(x)*(1-p)*g-(T-sum(x))*p*g,1e-8)
v('theoreme harmonique, 40 tirages, multiplicateurs positifs, niveaux, compte',bon)
sq=lambda T,*a:{k:round(z*z,2) for k,z in contrat(T,*a)[0].items()}
v('deux jours',sq(2)=={(1,):36,(0,):16,(1,1):64,(1,0):16,(0,1):36,(0,0):4} and pr(contrat(2)[1],56))
v('secrets',pr([4*H(T) for T in range(1,7)],[4,6,7.33,8.33,9.13,9.8]) and pr([H(6),H(7),2*H(7),4/6],[2.45,2.593,5.186,.667]))
v('trois jours',pr(np.square(niveau((0,0,0),.5,4,5)),[18.8,11.1,1.8],.06) and pr(np.square(niveau((1,1,1),.5,4,5)),[32.1,44.4,75.1],.06))
v('porte',6**2+4==40 and 4-1==3 and 6-1==5)
s_=np.sqrt; v('boite',pr([s_(32)+(s_(68)+s_(20))/2-1,s_(68)-s_(20),s_(32)+(s_(68)+3*s_(20))/4],[11.016,3.774,11.073],.0006))
# etaler : optimisation directe
def eta(T,M,g,p):
    f=lambda z:sum(p*z[:T]**2+(1-p)*z[T:]**2); c=[{'type':'eq','fun':lambda z:p*z[:T].sum()+(1-p)*z[T:].sum()-M},{'type':'ineq','fun':lambda z:z[:T].sum()-z[T:].sum()-g}]
    return minimize(f,np.full(2*T,M/T),constraints=c,bounds=[(0,None)]*2*T,tol=1e-12).fun
v('etaler',all(pr(eta(T,20,4,.5),400/T+4/T,1e-4) for T in(1,2,4,10)) and pr(eta(4,20,4,.5),101,1e-4) and 2*25+2*26==102)
# regle de l'inverse, utilite ln, deux dates, sans la formule
def deux(phi,u,p,g,ub):
    f=lambda z:p*phi(z[0])+(1-p)*phi(z[1])+p*(p*phi(z[2])+(1-p)*phi(z[3]))+(1-p)*(p*phi(z[4])+(1-p)*phi(z[5]))
    t=lambda z:(z[0]+p*z[2]+(1-p)*z[3],z[1]+p*z[4]+(1-p)*z[5])
    c=[{'type':'ineq','fun':lambda z:z[2]-z[3]-g},{'type':'ineq','fun':lambda z:z[4]-z[5]-g},{'type':'ineq','fun':lambda z:t(z)[0]-t(z)[1]-g},{'type':'ineq','fun':lambda z:p*t(z)[0]+(1-p)*t(z)[1]-2*ub}]
    return minimize(f,[ub+g/2,ub-g/2,ub+g/2,ub-g/2,ub+g/2,ub-g/2],constraints=c,tol=1e-13,options={'maxiter':500}).x
b=True
for _ in range(15):
    p,g,ub=rng.uniform(.2,.8),rng.uniform(.2,.8),rng.uniform(1,2); w=np.exp(deux(np.exp,log,p,g,ub))
    b&=pr(w[0],p*w[2]+(1-p)*w[3],.01) and pr(w[1],p*w[4]+(1-p)*w[5],.01) and w[3]<w[0]<w[2] and w[5]<w[1]<w[4] and 1/w[0]<p/w[2]+(1-p)/w[3]
v('inverse, echec, boite avec ln',b)
v('regle, nombres',pr([2*30-42,(20-.2*12)/.8,(2*5-3)**2,(49+9)/2,(200-196)**.5,(14+2)/2,2*50-70,(8-6)**2],[18,22,49,29,2,8,30,4]))
# plancher
def pl(m1,m,q):
    m=np.array(m,float);q=np.array(q);return brentq(lambda w:w+q@np.maximum(w,m)-m1-q@m,-99,99)
h=[.5,.5]; v('plancher',pr([pl(10,[16,4],h),pl(20,[30,10],h),pl(12,[6,12,18],[1/3]*3),pl(12,[20,4],h)],[8,16.667,10.5,9.333]))
b=True
for _ in range(25):
    m1=rng.uniform(8,15);m=rng.uniform(3,20,3);q=rng.dirichlet([1,1,1]);w=pl(m1,m,q)
    U=lambda a,z:a**.5+q@np.sqrt(z); best=U(w,np.maximum(w,m)) if w>0 else 0
    for _ in range(300):
        z=m+rng.exponential(2,3)*(rng.random(3)<.5); a=m1+q@m-q@z
        if a>0: b&=U(a,z)<=best+1e-9
v('plancher, le meilleur',b); v('libre',pr([2*10**.5,8**.5+(4+8**.5)/2,10**.5+3],[6.32,6.24,6.16]))
v('bonus',pr([1.25*.95**5,1.25*.95**4],[.967,1.018],.001))
v('memes, annee, montee',pr([niveau((1,1,0,1,0,1),.5,4,5)[-1]-niveau((0,1,0,0,1,1),.5,4,5)[-1],H(52),4*H(52)/52,10-2*H(52)],[0,4.54,.35,.92]) and pr(pl(10,[16,12],h),10))
# exercices
v('1',pr([16,16/4,16/8],[16,4,2])); v('4',sq(2,.5,4,6)=={(1,):49,(0,):25,(1,1):81,(1,0):25,(0,1):49,(0,0):9} and pr(contrat(2,.5,4,6)[1],78))
v('5',pr(list(contrat(2,.5,2,5)[0].values()),[5.5,4.5,6.5,4.5,5.5,3.5]) and pr(contrat(2,.5,2,5)[1],51.5)); v('6',pr(list(contrat(2,.8,2.5,4)[0].values()),[4.25,3,4.75,2.25,3.5,1]) and pr(contrat(2,.8,2.5,4)[1],33.5))
v('7',pr(niveau((1,0,0),.5,4,5),[5.67,4.67,2.67]) and pr(niveau((0,1,0),.5,4,5),[4.33,5.33,3.33])); v('9',pr([4*H(4),5-2*H(4)],[8.33,.83]))
v('10',pr([4*H(12)/12,4*H(13)/13,2*H(13)],[1.03,.98,6.36])); mx=lambda r:max(T for T in range(1,40) if H(T)<=r); v('11, 24.6, 31',(mx(2.5),mx(3),mx(8/3),mx(2))==(6,10,7,3) and pr([H(10),H(11),H(8)],[2.93,3.02,2.72]))
v('12',30+8-4==34); v('14',.25*50==12.5 and 56-32==24)
v('19',pr([s_(45)+(s_(53)+s_(13))/2,s_(53)-s_(13),(1/14+1/6)/2],[12.15,3.67,.119])); v('20',pr([log(28)+(log(44)+log(20))/2,log(30)+(log(42)+log(18))/2,log(42/18),log(2.2)],[6.722,6.715,.847,.788],.0006)); v('21',pr([s_(15)+(s_(37)+s_(5))/2,(1/12+1/4)/2],[8.03,.167]))
v('24',pr(contrat(1,.75,4,8)[1],67) and pr(contrat(3,.75,4,8)[1],197.5) and pr(np.square(niveau((1,1,1),.75,4,8)),[69.4,78,96.7],.06) and pr(np.square(niveau((0,0,0),.75,4,8)),[49,30.25,6.25]))
z=niveau((1,1,0),.75,4,8)[-1]**2; v('24 boite',pr([z,s_(96.69+6)-s_(z+6),1-.75**3,3*H(7)/7,3*H(3)/3,3*H(2)/2],[34.03,3.81,.578,1.111,1.833,2.25]))
v('25-27',pr([9/3,98+6,4*H(5)],[3,104,9.13])); x=contrat(3,.8,2.5,4); v('32',pr([x[1]-48,min(x[0].values())],[1.833,.333]))
print(ok,'bons,',ko,'ecart')
