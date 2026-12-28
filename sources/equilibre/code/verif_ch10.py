# Chapitre 10 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np
from math import log,sqrt,pi
from scipy.optimize import brentq
ok=ko=0
def c(n,x,y,t=.0051):
    global ok,ko
    if np.shape(x)==np.shape(y) and bool(np.all(abs(np.asarray(x,float)-np.asarray(y,float))<=t)): ok+=1
    else: ko+=1; print('ECART',n,x,y)
def v(n,b): c(n,float(bool(b)),1.)
T=np.arange(6000)
c('taux',[1/.8-1,.8/.6-1],[.25,.33]); c('champ',[(1.05**-T[1:]).sum(),(1.05**-T[1:101]).sum(),20*1.05**-100,20*(1-1.05**-40)],[20,19.85,.15,17.16])
x=2.1*.945**T; c('impatient',[x[0],x[10],x[40]],[2.1,1.19,.22]); v('14',x[13]>1>x[14]); c('budget',(x*1.05**-T).sum(),21,1e-6)
c('freres',[.1/(1-.81),.9*.1/(1-.81),.526/.474],[.526,.474,1.11],.0006)
# prop. meme patience, tirages
rng=np.random.default_rng(3)
for _ in range(20):
    b=rng.uniform(.5,.95); e=rng.dirichlet(np.ones(3),6000); C=(1-b)*(b**T)@e; c('meme',C.sum(),1,1e-6)
# log : poids s(1-beta)
def log_(s,b,W=1.,n=6000):
    s,b=np.array(s,float),np.array(b,float); a=s*(1-b); a/=a.sum(); q=a*b**T[:n,None]; p=np.maximum(q.sum(1)/W,1e-300); return a,q/p[:,None],p
for _ in range(100):
    H=rng.integers(2,6); s=rng.dirichlet(np.ones(H)); b=rng.uniform(.4,.97,H); a,C,p=log_(s,b); c('budget log',p@C,s*p.sum(),1e-9); r=p[:200]/p[1:201]; v('taux baisse',(np.diff(r)<=1e-12).all()); k=min(600,int(-600/np.log(b.max()))); c('limite',p[k]/p[k+1],1/b.max(),6e-2)
a,C,p=log_([.5,.5],[.9,.8],2.); c('poids',a,[1/3,2/3],1e-12); c('A&B',C[:2],[[.667,1.333],[.72,1.28]],.0006)
D=np.cumsum(p*(C[:,1]-1))/p; r=p[:-1]/p[1:]-1; Y=[0,5,10,20,40]
c('B',C[Y,1],[1.33,1.05,.76,.32,.04]); c('A',C[Y,0],[.67,.95,1.24,1.68,1.96]); c('dette',D[Y],[.33,2.16,4.05,6.93,8.77]); c('taux',100*r[Y],[20,18,16,13.1,11.3],.051); c('dette lim',D[150],9,.001); v('date 6',C[5,1]>1>C[6,1]); c('dette vue d ici',p[300]*D[300],0,1e-9)
c('trois',log_([1/3]*3,[.95,.9,.8])[0],[1/7,2/7,4/7],1e-12); c('67',log(2)/log(.97/.96),67,.5); c('11.1',1/.9-1,.111,.0006)
c('ponzi',[10*1.05**10,10*1.05**100],[16.3,1315],.6); q=lambda t:(9*.9**t+8*.8**t)/(.9**t+2*.8**t); c('verger',[q(0),q(10),q(200)],[5.67,7.1,9],.0065); c('verger2',(p[1:]/p[0]).sum(),17/3,1e-9)
c('saint',[10,10*.9**50,10*.9**100,10*.9**20],[10,.052,.0003,1.216],.0005)
P=lambda r,n:1-(1+r)**-n; c('parts',[P(.05,40),P(.03,40),P(.08,40),P(.03,99),P(.05,99),P(.08,99)],[.858,.693,.954,.946,.992,.9995],.0006); v('<1%',1.05**-100<.01)
# existence : utilites puissances, l'application f de la preuve a un zero
for _ in range(6):
    H=3; b=rng.uniform(.7,.95,H); g=rng.uniform(.5,3,H); s=rng.dirichlet(np.ones(H)); t=T[:900,None]
    def part(a):
        lo,hi=np.full(900,-900.),np.full(900,90.); L=np.log(a)+t*np.log(b)
        for _ in range(80): m=(lo+hi)/2; S=np.exp((L-m[:,None])/g).sum(1); lo=np.where(S>1,m,lo); hi=np.where(S>1,hi,m)
        return np.exp(m),np.exp((L-m[:,None])/g)
    a=np.ones(H)/H
    for k in range(3000):
        p_,C_=part(a); q_=s*p_.sum()/(p_@C_); 
        if abs(q_-1).max()<1e-9: break
        a=a*q_**.4; a/=a.sum()
    c('negishi',p_@C_,s*p_.sum(),1e-6); i=b.argmax(); v('patient gagne',C_[899,i]>C_[0].min() and all(C_[899,h]<C_[0,h] or h==i or b[h]>b[i]-.03 for h in range(H)))
# exercices
c('1',[1/.95-1,.95/.93-1,.93/.92-1],[.053,.022,.011],.0006); c('2',[1/.04,1/.04+1],[25,26],1e-9); c('3',(1.02**(T[1:]-1)/1.05**T[1:]).sum(),33.3,.05); c('4',pi**2/6,1.64)
c('5',(.9**T*2*(8/9)**T).sum(),10,1e-9); c('6',[1/1.05,.95*1.05],[.952,.9975],.0005); c('7',.1*21,2.1,1e-9); c('8',np.array([1,.9,.81])/2.71,[.369,.332,.299],.0006); c('10',[.9*(2/3)/.72,.8*(4/3)/1.28,1/1.2],[.833]*3,.0006)
c('11',log_([.75,.25],[.9,.8])[0],[.6,.4],1e-12); c('12',log_([2/3,1/3],[.9,.8])[0],[.5,.5],1e-12); TA=lambda a:10*a-(10*a+5*(1-a))/2; c('13',[TA(0),TA(1/3)],[-2.5,0],1e-12); c('14',log(13.5)/log(.9/.85),45.5,.05); v('14b',log_([.5,.5],[.9,.85])[1][45,1]>.1>log_([.5,.5],[.9,.85])[1][46,1])
c('15',log_([.5,.25,.25],[.9,.9,.8])[1][400],[2/3,1/3,0],1e-9); c('16',[sqrt(8/9),(8/9)**10,(8/9)**20],[.943,.31,.095],.0025); C17=log_([.01,.99],[.9,.8])[1]; v('17',C17[44,1]>.5>C17[45,1]); c('17b',log(198)/log(1.125),44.9,.05)
c('18',[(1-2/3)*1.2,.4+.28],[.4,.68],1e-9); c('20',[5*1.05**100,20+5*1.05**100],[657.5,677.5],.06); c('22',log(200)/-log(.95),103.3,.05); v('22',20*.95**104<.1<20*.95**103)
A=lambda n:(1-1.04**-n)/.04; c('24.1',[A(10),A(30),A(40)],[8.11,17.29,19.79]); G=lambda n:2.5*(A(n)-A(10))-8; c('24.2',[2.5*(25-A(10))-8,2.5*(25-A(10))-33],[34.2,9.2],.05); c('24.3',[G(40),G(40)-A(40),G(30)],[21.2,1.4,14.95],.02); v('24.4',G(35)<A(35) and G(36)>A(36)); m=A(30)-G(30); R=1.5*A(40)/1.04**30; c('24.5',[m,R,m/R],[2.34,9.15,.26]); c('24.6',m*1.04**30,7.6,.05); c('24.4b',[2.5*A(10)+8,(2.5*A(10)+8)/1.5,1-.04*18.85],[28.28,18.85,.246])
c('comp',[1.05**-10,1/.96-1,25/.05,(8/9)**30,2*9],[.61,.042,500,.029,18])
c('credit',[log(.98)+.9*log(1.0236),log(1.02)+.8*log(.9764)],[.0008,.0007],6e-5); c('carre',[(1/9)/(5/9),(4/9)/(5/9)],[.2,.8],1e-12)
print(ok,'bons',ko,'ecarts')
