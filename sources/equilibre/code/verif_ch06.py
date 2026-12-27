# Chapitre 6 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np
from math import sqrt
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
def c(n,x,y,t=.0051): v((n,x,y),np.shape(x)==np.shape(y) and bool(np.all(abs(np.asarray(x,float)-np.asarray(y,float))<=t)))
eq=lambda r,s:np.array(sorted(z.real for z in np.roots([s,-1,1,-r]) if abs(z.imag)<1e-9))
S=2/7; pente=lambda t,s:3*s*t*t-2*t+1; R=lambda t,s:s*t**3-t*t+t
def U(t,r,s,K=10): P=t**3; return K+(r-t)/P-.5/t**2, K+s*P-t*t-.5*t*t      # utilites de A et B
def z2(t,r,s,K=10): P=t**3; a=np.minimum(t,K*P+r); b=np.minimum(1/t,(K+s*P)/P); return a+(K+s*P-P*b)-(K+r)
c('trois',eq(S,S),[.5,1,2],1e-6); c('U',[U(t,S,S) for t in(.5,1,2)],[[6.29,9.66],[8.79,8.79],[9.66,6.29]])
# choix de A et B retrouves par recherche directe
for t in(.4,1,1.8):
    P=t**3; y=np.linspace(.01,5,200001); v('choix A',abs(y[np.argmax((10+(S-y)/P)-.5/y**2)]-t)<1e-4); v('choix B',abs(y[np.argmax((10+S*P-P*y)-.5/y**2)]-1/t)<1e-4)
for P in(.1,1,7): c('infini',P/(1+P)+1/(1+P),1,1e-12)
c('pentes',[pente(t,S) for t in(.5,1,2)],[3/14,-1/7,3/7],1e-12); c('1/pente',[1/pente(t,S) for t in(.5,1,2)],[4.67,-7,2.33])
e=eq(S+.01,S); c('prevu',[.5+.01*14/3,1-.07,2+.07/3],[.547,.930,2.023],.0006); c('exact',e,[.554,.923,2.023],.0006); c('P exact',e**3,[.170,.787,8.27],.0051)
t1,t2=sorted(np.roots([3*S,-2,1]).real); c('t1t2',[t1,t2],[.726,1.608],.0006); c('seuils',[R(t1,S),R(t2,S),t1*(2-t1)/3,t2*(2-t2)/3],[.308,.210,.308,.210],.0006)
c('saut',[t1**3,3.5-2*t1,(3.5-2*t1)**3,(3.5-2*t1)**3/t1**3],[.38,2.049,8.60,22.5],.06); c('U saut',[U(t1,.3082,S),U(3.5-2*t1,.3082,S)],[[7.96,9.32],[9.68,6.16]]); c('bas .25',[eq(.25,S)[0],eq(.25,S)[0]**3,eq(.3,S)[0]**3],[.376,.053,.20],.0009)
c('retour',[eq(.25,S)[2],eq(.25,S)[2]**3,eq(.25,S)[2]**3/eq(.25,S)[0]**3],[1.901,6.87,128.7],.05); c('retour2',[t2**3,(3.5-2*t2)**3],[4.15,.02],.0055)
# carte : comptage direct (coins compris) contre proposition
T=np.exp(np.linspace(-6,6.001,60000)); rng=np.random.default_rng(6)
for _ in range(200):
    r,s=rng.uniform(.13,.6,2); n=len(eq(r,s)); Z=z2(T,r,s); v('direct',(np.sign(Z[1:])!=np.sign(Z[:-1])).sum()==n)
    if s>=1/3: v('carte',n==1)
    else: a,b=sorted(np.roots([3*s,-2,1]).real); v('carte',n==(3 if b*(2-b)/3<r<a*(2-a)/3 else 1))
t=np.linspace(.5001,1.9999,50); r,s=t*(2-t)/3,(2*t-1)/3/t**2; v('ligne',np.allclose(R(t,s),r) and np.allclose(pente(t,s),0))
t=np.linspace(.5,2,200001); r,s=t*(2-t)/3,(2*t-1)/3/t**2; c('longueur',np.hypot(np.diff(r),np.diff(s)).sum(),.69); c('bande',.02*.6925,.014,.0006)
g=(np.arange(2000)+.5)/2000; A,B=np.meshgrid(g,g); c('aire',(18*A*B-4*A-4*B+1-27*A*A*B*B>0).mean(),.076,.0005)
# economie simple : indice +1, G, arcs
for n in(2,3,5):
    a=rng.uniform(.5,2,n); q=a[-1]/a[:-1]; za=lambda q,a:(np.r_[q,1]@a)/(n*q)-a[:-1]; v('eq simple',np.allclose(za(q,a),0))
    J=np.array([(za(q+1e-6*np.eye(n-1)[j],a)-za(q-1e-6*np.eye(n-1)[j],a))/2e-6 for j in range(n-1)]).T; v('indice +',np.linalg.det(-J)>0); v('formule J',np.allclose(-J,a[-1]*(np.diag(1/q**2)-np.outer(1/q,1/q)/n),atol=1e-5))
    p=np.r_[rng.uniform(.5,2,n-1),1]; y=rng.normal(size=n); y[-1]=-p[:-1]@y[:-1]; zz=lambda a:(p@a)/(n*p)-a; v('G',np.allclose(zz(-y+1.7/p),y))
def sig(t): A=.025*(.343-t**3); return A/(A+R(t,S)-S)
t=np.linspace(.5,.7,50); v('arc1',abs(sig(.5)-1)<1e-9 and abs(sig(.7))<1e-9 and (np.diff(sig(t))<0).all()); t=np.linspace(1,2,50)[1:-1]; v('arc2',0<sig(t).min()<1 and sig(t).max()<1)
c('3 biens',[np.linalg.det([[2,-1],[-1,2]]),np.linalg.det([[1,-2],[-2,1]])],[3,-3]); c('achats',np.array([.5,1,2])-S,[.21,.71,1.71]); v('.4 et 1',len(eq(.4,.4))==1 and len(eq(1,1))==1)
# exercices
t=eq(.25,.4)[0]; c('e1',[t,t**3,pente(t,.4),R(.36,.4)-.25,R(.37,.4)-.25],[.362,.0475,.43,-.0009,.0034],.0036); c('e2',[3/5.5,-3/(3/5.5)**2],[.545,-10.1],.02)
z=lambda P,d:(P-1)**2*(4-P)+d; P=np.linspace(.5,5,400001); n=lambda d:(np.sign(z(P,d))[1:]!=np.sign(z(P,d))[:-1]).sum(); v('e3',n(.01)==1 and n(-.01)==3); w=P[:-1][np.sign(z(P,-.01))[1:]!=np.sign(z(P,-.01))[:-1]]; c('e3b',w[:2],[.94,1.06],.0055)
c('e5',[-x**3/pente(x,S) for x in(.5,1,2)],[-.583,7,-18.7],.04); c('e5p',np.array([.5,1,2])+.002*np.array([-.5833,7,-18.667]),[.4988,1.0140,1.9627],.0001); c('e5x',eq(S,S+.002),[.4988,1.0144,1.9624],.0001)
e=eq(.3,S); c('e6',[*e,*e**3,*pente(e,S)],[.585,.883,2.032,.20,.69,8.39,.12,-.10,.47]); c('e7',[3*x*x/pente(x,S)*S/x**3 for x in(.5,2)],[8,1],1e-9)
for K,b in((10,.122),(2,.272)): r=b; t=np.linspace(.02,5,400001); c('e8',[2/sqrt(27*K),(K+(r-t)/t**3).min()],[b,0],.05)
def sauts(s): a,b=sorted(np.roots([3*s,-2,1]).real); return a,b,R(a,s),R(b,s),a**3,(1/s-2*a)**3,b**3,(1/s-2*b)**3
c('e9',sauts(.3),[.760,1.463,.314,.262,.44,5.97,3.13,.07],.006); c('e10',sauts(.2)[:6],[.613,2.721,.283,-.654,.23,53.8],.02); c('e29',[sauts(.25)[2],*sauts(.25)[4:6]],[.296,.30,18.96])
e=np.array([eq(r,.4)[0] for r in(.25,.28,.308,.32)]); c('e11',[*e,*e**3],[.362,.439,.528,.573,.05,.08,.15,.19]); e=np.array([eq(r,S)[0] for r in(.25,.28,.30,.308)]); c('e12',e,[.376,.475,.585,.700],.0006); c('e12b',1/pente(e,S),[2.7,4.1,8.1,50],.06)
c('e14',[2.5+2.5-3,5+5-4,2*2+6],[2,6,10]); c('e16',[(R(t1,S)-S)/S*100,(S-R(t2,S))/S*100],[8,26],.5)
# e23 : les deux chemins
def voyage(pts,t=None):
    n=0
    for (r0,s0),(r1,s1) in zip(pts,pts[1:]):
        for u in np.linspace(0,1,2001):
            e=eq(r0+u*(r1-r0),s0+u*(s1-s0)); x=e[0] if t is None else e[np.argmin(abs(e-t))]; n+=t is not None and abs(x-t)>.5; t=x
    return n,t
a=voyage([(.2,.4),(.4,.4),(.4,.2)]); b=voyage([(.2,.4),(.2,.2),(.4,.2)]); v('e23',a[0]==0 and b[0]==1 and abs(a[1]-b[1])<1e-9)
e=eq(.28,.3); c('e24',[*e,*e**3,*pente(e,.3)],[.469,1.185,1.680,.10,1.66,4.74,.26,-.11,.18]); c('e24U',[U(e[0],.28,.3),U(e[2],.28,.3)],[[5.90,9.70],[9.53,7.19]]); c('e24r',[eq(.25,.3)[0],eq(.25,.3)[0]**3,eq(.32,.3)[0],eq(.32,.3)[0]**3],[.375,.05,1.831,6.14]); v('e24n',len(eq(.25,.3))==len(eq(.32,.3))==1)
v('e25',len(eq(.3,.3))==3 and len(eq(.2,.3))==1); c('e27',[1.5*.5/3,2/6.75],[.25,.296]); e=eq(.3,.3); c('e32',[*e,e[0]*e[2]],[.566,1,1.768,1],.0006)
print(ok,'bons',ko,'ecarts')
