# Chapitre 7 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np
from math import sqrt
from scipy.optimize import brentq,minimize_scalar
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
def c(n,x,y,t=.0051): v((n,x,y),np.shape(x)==np.shape(y) and bool(np.all(abs(np.asarray(x,float)-np.asarray(y,float))<=t)))
S0=2/7; eq=lambda r,s:np.array(sorted(z.real for z in np.roots([s,-1,1,-r]) if abs(z.imag)<1e-9)); rng=np.random.default_rng(7)
# 7.1 : meme droite, meme equilibre (3 personnes, parts constantes) ; chemin de Balasko
for _ in range(20):
    W=rng.uniform(1,9,(3,2)); a=rng.uniform(.1,.9,3); E=lambda W:brentq(lambda q:(a*(W@[q,1])/q).sum()-W[:,0].sum(),1e-6,1e6); q=E(W); w=W@[q,1]; X=np.c_[a*w/q,(1-a)*w]
    for l in(.3,.7,1): v('balasko',abs(E((1-l)*W+l*X)-q)<1e-8)
# 7.2 : droites et enveloppe
for t in(.5,1,2): c('trois droites',t**3*S0+t-t*t,S0,1e-12)
for t in(.6,.8,1.2,1.5,1.9): s=(2*t-1)/3/t**2; c('tangence',t**3*s+t-t*t,t*(2-t)/3,1e-12); g=lambda u:u*(2-u)/3; h=lambda u:(2*u-1)/3/u**2; c('pente',(g(t+1e-5)-g(t-1e-5))/(h(t+1e-5)-h(t-1e-5)),t**3,1e-4)
def voyage(P):
    t=eq(*P[0])[0]; sauts=0
    for (r0,s0),(r1,s1) in zip(P,P[1:]):
        for u in np.linspace(0,1,2001): e=eq(r0+u*(r1-r0),s0+u*(s1-s0)); x=e[np.argmin(abs(e-t))]; sauts+=abs(x-t)>.05; t=x
    return sauts,t
n,t=voyage([(.25,S0),(.25,.4),(.4,.4),(.4,S0),(.25,S0)]); v('tour sans saut',n==0); c('tour',[t**3,eq(.25,S0)[0]**3,t**3/eq(.25,S0)[0]**3],[6.87,.05,128.7],.05)
# 7.3 : formules contre equilibre recalcule
UA=lambda t,r:10+(r-t)/t**3-.5/t**2; UB=lambda t,s:10+s*t**3-t*t-.5*t*t
for t,a,d,g in((.5,16,16/7,-7),(1,2/3,-1/21,14),(2,1/32,1/224,-7)):
    P=t**3; S=(t**-5+t**-4)/3; D=S-(1/t-S0)/P; c('S,D',[S,D,-S/D],[a,d,g],1e-9)
    h=1e-6; e=eq(S0-h,S0); x=e[np.argmin(abs(e-t))]; c('direct A',(UA(x,S0-h)-UA(t,S0))*P/h,g,.02); c('direct B',(UB(x,S0)+h-UB(t,S0))/h,-g,.02)
P=.343; S=(.7**-5+.7**-4)/3; D=S-(1/.7-S0)/P; c('pli',[S,D,S/D,S0*P-.49+.7,1/.7-S0,1/P],[3.372,.0397,85,.308,1.143,2.915],.001)
# parts constantes a deux (ex. pareils, 06, 08)
for aA,aB,g,D0 in((.5,.5,-1,5),(.8,.2,-1.6,2),(.2,.8,-.4,8)):
    S=10*(aA*(1-aA)+aB*(1-aB)); m=aA*10-10; D=S+m*aA+(aB*10)*aB; c('parts',[-S/D,D],[g,D0],1e-9)
    def U(d): W=np.array([[10,-d],[0,10+d]]); q=(aA*W[0,1]+aB*W[1,1])/((1-aA)*10); w=W@[q,1]; return aA*np.log(aA*w[0]/q)+(1-aA)*np.log((1-aA)*w[0])
    c('parts direct',(U(1e-6)-U(0))/1e-6*10,g,1e-4)
c('07',(.2-.8)/2,-.3,1e-9)
# 7.4 : trois personnes
k=np.array([1,1/9,1.5]); W=np.array([[3,7],[2,8],[7,3.]]); Z=lambda q,W,k:(k*(W@[q,1])/(q*k+1)).sum()-W[:,0].sum()
def val(W,k): L=np.exp(np.linspace(-9,9,6000))*1.0001; z=np.array([Z(x,W,k) for x in L]); i=np.where(np.sign(z[1:])!=np.sign(z[:-1]))[0]; assert len(i)==1; q=brentq(Z,L[i[0]],L[i[0]+1],args=(W,k)); y=(W@[q,1])/(q*k+1); return q,k*y,y,(1+k)*y
T=np.array([[0,-1],[0,1],[0,0]])
q,x,y,V=val(W,k); c('avant',[q,*x,*y],[1,5,1,6,5,9,4],1e-9); q,x,y,V=val(W+.3*T,k); c('apres',[q,*V,*x,*y,V.sum()],[.555,10.76,9.85,9.39,5.38,.98,5.64,5.38,8.86,3.76,30],.0051); q,x,y,V=val(W+.1*T,k); c('petit',[q,V[0],x[0],3*q+6.9],[.863,10.19,5.09,9.49])
cc=k/(1+k); m=10*cc-W[:,0]; D=cc@m; c('D',[D,*cc,*m],[.3,.5,.1,.6,2,-1,-1],1e-9); dW=lambda S,D,cA,cB,cC,mC:[-(S+mC*(cC-cB))/D,(S+mC*(cC-cA))/D]; c('formule',dW(0,.3,.5,.1,.6,-1),[5/3,-1/3],1e-9)
h=1e-6; c('direct 3',(val(W+h*T,k)[3]-10)/h,[5/3,-1/3,-4/3],1e-3); c('approx',np.array([5/3,-1/3,-4/3])*.3,[.5,-.1,-.4],1e-9)
k2=np.array([1.5,1/9,1]); W2=np.array([[4,6],[2,8],[6,4.]]); q,x,y,V=val(W2,k2); c('ent0',[q,*x,*y],[1,6,1,5,4,9,5],1e-9); c('ent',val(W2+.5*T,k2)[3],[10.40,10.10,9.49],.0055); c('ent f',dW(0,.6,.6,.1,.5,-1),[2/3,1/6],1e-9); c('ent d',(val(W2+h*T,k2)[3]-10)/h,[2/3,1/6,-5/6],1e-3)
c('13',[*dW(.2,.5,.5,.1,.6,-1),*dW(1,1.3,.5,.1,.6,-1)],[.6,.2,-.385,.692],.001)
c('22',[-2/3,4/3,1/3],(val(W+h*np.array([[0,0],[0,1],[0,0]]),k)[3]-10)/h,1e-3); c('28',[1-.5+.6-.8,-(1-2*(.4-.2))/.3],[.3,-2],1e-9)
# theoreme 3 sur tirages (elasticite constante, N=4) : formule contre calcul direct
for _ in range(25):
    N=4; W=rng.uniform(1,9,(N,2)); K=rng.uniform(.2,.8,N); e=rng.uniform(.3,1.5); s=lambda q:K/(K+(1-K)*q**(e-1)); zz=lambda q,W:(s(q)*(W@[q,1])/q).sum()-W[:,0].sum(); r0=brentq(zz,1e-3,1e3,args=(W,)); w=W@[r0,1]; cs=s(r0)/r0; m=cs*w-W[:,0]; S=(e*s(r0)*(1-s(r0))*w).sum()/r0**2; D=S+cs@m
    J=[2,3]; f=[-(S+sum(m[j]*(cs[j]-cs[1]) for j in J))/D,(S+sum(m[j]*(cs[j]-cs[0]) for j in J))/D]; h=1e-5; G=[]
    for sg in(1,-1): V=W.copy(); V[0,1]-=sg*h; V[1,1]+=sg*h; q=brentq(zz,r0*.9,r0*1.1,args=(V,),xtol=1e-14); G.append((q,V@[q,1]))
    dq=(G[0][0]-G[1][0])/2/h; c('gen',[-1-m[0]*dq,1-m[1]*dq],f,1e-4)
# 7.5
I=lambda a,b=10:sqrt(2)*a*b**3/(a*a+b*b)**1.5; IB=lambda a,b=10:sqrt(2)*b*a**3/(a*a+b*b)**1.5
c('I',[I(x) for x in(5,50**.5,10,12,15,8,20,7)],[5.06,5.44,5,4.45,3.62,5.39,2.53,5.44]); c('prix',[(10/x)**3 for x in(5,50**.5,10,12,15,7,8)],[8,2.83,1,.58,.30,2.92,1.95],.0055); c('IB',[IB(x) for x in(50**.5,10,12,15,7)],[2.72,5,6.41,8.15,2.67])
o=minimize_scalar(lambda a:-I(a),bounds=(1,20),method='bounded'); c('opt',[o.x,-o.fun,10-o.x,12-o.x,(12-o.x)/12*100],[7.07,5.44,2.93,4.93,41.1],.03)
for a in(8,10,12):   # equilibre refait par le marche
    f=lambda q:q*a/(q+q**(1/3))+10/(q+q**(1/3))-a; q=brentq(f,1e-6,1e6); x=q*a/(q+q**(1/3)); y=x*q**(1/3); c('marche',[q,sqrt(2)/sqrt(1/x**2+1/y**2)],[(10/a)**3,I(a)],1e-6); xb=a-x; yb=10-y; c('marche B',sqrt(2)/sqrt(1/xb**2+1/yb**2),IB(a),1e-6)
c('8',[800/164,1000/164],[4.88,6.10]); D=5/3; c('cond',[5*.5,D,(D-2.5)/D],[2.5,1.67,-.5]); c('direct .5',(I(10.0001)-I(10))/1e-4*2,-.5,1e-3); c('seul',[.5/D],[.3],1e-9)
q=(10/12)**3; sh=(10/12)**2/(1+(10/12)**2); vv=12-12*sh; Sg=(1/3)*sh*(1-sh)*(12*q+10)/q**2; c('24',[q,vv,1-sh,Sg,(1-sh)/Sg,vv/100*(1-sh)/Sg,vv/2*(1-sh)/Sg],[.58,7.08,.59,4.08,.145,.010,.51],.0055); c('24b',[I(12,12),IB(12,12),(5.443-4.453)/5.443*100],[6,6,18],.2)
c('18',[sqrt(2.5*10),sqrt(2.5*12)],[5,5.48]); c('19',.75/2*8,3,1e-9); c('31',minimize_scalar(lambda a:-I(a,13),bounds=(1,30),method='bounded').x,13/sqrt(2),1e-3)
c('exos',[1/3*3.375*0+3.375*.2963+1.5-2.25,*(.3*t**3+t-t*t for t in(.469,1.185,1.680))],[.25,.28,.28,.28],.002)
c('chemin',[10+(S0-.5)*8,1/.5,10+S0/8-.25,10+(S0-2)/8,.5,10+S0*8-4],[8.29,2,9.79,9.79,.5,8.29]); c('pli2',[3.5-2*.7257,(3.5-2*.7257)**3,.7257**3],[2.049,8.60,.38]); c('double',[sqrt(50),I(20)],[7.07,2.53])
print(ok,'bons',ko,'ecarts')
