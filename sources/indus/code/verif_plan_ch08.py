# Nombres du plan du chapitre 8, recalcules sans les formules du texte
import numpy as np
from scipy.optimize import minimize_scalar,brentq
ok=ko=0
def c(n,v,a,t=.004):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        if abs(x-y)<=t*max(1,abs(y)): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}).x
def mono(k,A=100): p=mx(lambda p:(p-k)*(A-p),k,A); return p,(p-k)*(A-p),(A-p)**2/2
def cour(a,b,A=100):
    x=y=10.
    for _ in range(300): x=max(0,mx(lambda z:z*(A-a-z-y),0,A)); y=max(0,mx(lambda z:z*(A-b-z-x),0,A))
    return x*(A-a-x-y),y*(A-b-x-y),x+y
# demande 100-Q, cout 60 -> 50
W=lambda p,k:(100-p)**2/2+(p-k)*(100-p)
m60,m50=mono(60),mono(50); d=cour(50,60); print(d)
c('valeurs',[m50[1]-m60[1],10*40,W(50,50)-W(60,60),d[0],d[1],m50[1]-d[1],d[0]],[225,400,450,400,100,525,400])
# radicale ou non : cout c' tel que le prix de monopole passe sous 60
c('radicale',[2*60-100],[20])
# course a un an : chances x et y, cout k*x^2/2, tirage au sort si les deux trouvent
def course(M0,M1,D,E,k):
    x=y=.3
    for _ in range(3000):
        x=.5*x+.5*mx(lambda z:M0+z*(1-y/2)*(M1-M0)-y*(1-z/2)*(M0-D)-k*z*z/2,0,1); y=.5*y+.5*mx(lambda z:z*(1-x/2)*E-k*z*z/2,0,1)
    return x,y
m10=mono(10); c('radical',[m10[0],m10[1]],[55,2025]); c('course radicale',course(400,2025,0,2025,3000),[.434,.529],.002); c('course modeste',course(400,625,100,400,1000),[.238,.352],.002)
for k in(1100,1500,2500,6000): x,y=course(400,2025,0,2025,k); c('theoreme',[x<y],[1])
# brevet qui dort : la technique nouvelle a le meme cout que l'ancienne
d=cour(60,60); c('dort',[d[0],m60[1]-d[0]],[177.8,222.2])
# trop de chercheurs : prix V, laboratoire f
c('foule',[int(4000/400),4000-400],[10,3600])
# duree : cout 60-b, prix 60 pendant T ans ; recherche g*b^2/2 ; r=.1, g=20
def bien(T,g=20.,r=.1,Q=40):
    z=1-np.exp(-r*T); b=mx(lambda b:z*Q*b/r-g*b*b/2,0,39.9); return (Q*b+(1-z)*b*b/2)/r-g*b*b/2,b
def duree(g,r=.1): T=np.arange(0,90,.05); B=[bien(t,g,r) for t in T]; i=int(np.argmax([x[0] for x in B])); return T[i],B[i][1],B[i][0]
a=duree(20.); e=duree(40.); print('duree',a,e,duree(80.),duree(20.,.05),[round(bien(t)[0]) for t in(5,10,20.3,40,200)]); c('duree',[a[0],a[1],e[0]],[20.3,17.4,24.6],.01)
# Algerie, OMPI
c('ompi',[471+647,1084+329,1311+617,100*1311/1928,100*471/1118,100*(1311/1084-1),100*(617/329-1)],[1118,1413,1928,68,42.1,20.9,87.5],.003)
print(ok,'bons,',ko,'ecarts')
