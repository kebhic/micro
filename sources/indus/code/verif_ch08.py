# Chapitre 8 : chaque nombre du texte, recalcule sans les formules du texte. Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import minimize_scalar,brentq
from scipy.integrate import quad
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(x-y)<=(t or .5*10**-d*1.02+2e-6): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-11}).x
def mono(k,A=100): p=mx(lambda p:(p-k)*(A-p),k,A); return p,(p-k)*(A-p)
def cour(a,b,A=100):                             # gains, quantites, prix
    x=y=10.
    for _ in range(300): x=mx(lambda z:z*(A-a-z-y),0,A); y=mx(lambda z:z*(A-b-z-x),0,A)
    return x*(A-a-x-y),y*(A-b-x-y),x,y,A-x-y
def valeurs(k0,k,A=100):                         # monopole, concurrent (prix au plus k0), societe
    p=mx(lambda p:(p-k)*(A-p),k,k0); return mono(k,A)[1]-mono(k0,A)[1],max((p-k)*(A-p),(k0-k)*(A-k0)),quad(lambda u:A-u,k,k0)[0]
c('prix',[mono(k)[0] for k in(50,30,20,15,10)],[75,65,60,57.5,55]); c('trois',valeurs(60,50),[225,400,450]); c('ex2',valeurs(50,40,80),[175,300,350]); c('ex4',valeurs(60,10),[1625,2025,3250],1e-2); c('62',[2025/3250],[.62]); c('ex26',valeurs(40,30,60),[125,200,250]); c('seuil',[brentq(lambda k:mono(k,120)[0]-80,0,80)],[40],1e-3)
rg=np.random.default_rng(0)                      # ordre d'Arrow, demandes courbes au hasard
for _ in range(30):
    e=rg.uniform(.5,3); D=lambda p:max(0,1-p)**e; k0=rg.uniform(.3,.8); k=rg.uniform(0,k0); pi=lambda k:max((p-k)*D(p) for p in np.linspace(k,1,2001)); G=np.linspace(k,k0,801)
    a,b,s=pi(k)-pi(k0),max((p-k)*D(p) for p in G),quad(D,k,k0)[0]; c('ordre',[a<b<s],[1])
# 2 encheres
z=cour(50,60); c('enchere',[z[0],z[1],z[2],z[3],z[4],625-z[1]],[400,100,20,10,70,525]); z=cour(60,60); c('dort',[z[0],400-z[0]],[178,222]); z=cour(40,50,80); c('ex5',[z[0],z[1],400-z[1],z[2],z[3]],[278,44,356,16.7,6.7]); z=cour(70,60); c('ex6',[z[0],z[1],400-z[1],z[2]],[44,278,122,6.7])
for _ in range(25):
    k0,k=sorted(rg.uniform(5,80,2))[::-1]; z=cour(k,k0); c('thm1',[mono(k)[1]-z[1]>=z[0]-1e-6],[1])
c('ex7',[400/.1-2500,225/.1-2500,300/.1],[1500,-250,3000])
# 3 course, par meilleures reponses numeriques
def course(M0,M,D,E,k):
    x=y=.3
    for _ in range(200): x=mx(lambda u:M0+u*(1-y/2)*(M-M0)-y*(1-u/2)*(M0-D)-k*u*u/2,0,1); y=mx(lambda u:u*(1-x/2)*E-k*u*u/2,0,1)
    return x,y,x*(1-y/2),y*(1-x/2),(1-x)*(1-y)
c('course',course(400,2025,0,2025,3000),[.434,.529,.319,.414,.267]); c('modeste',course(400,625,100,400,1000)[:4],[.238,.352,.196,.31]); r=course(400,1600,0,1600,2000); c('ex8',r,[.478,.609,.333,.463,.204]); c('ex10',[r[3]-r[2]],[.130]); c('ex9',course(0,2025,0,2025,3000)[:2],[.505,.505])
for _ in range(30): M=rg.uniform(500,3000); r=course(rg.uniform(.02,.9)*M,M,0,M,rg.uniform(1.01,5)*M); c('thm2',[r[0]<r[1],abs(r[3]-r[2]-r[1]+r[0])<1e-6],[1,1])
# 4 laboratoires
def libre(V,f,a=1.): return sum(V*(1-(1-a)**n)/n>=f-1e-9 for n in range(1,99))
def utile(S,f,a): W=[S*(1-(1-a)**n)-n*f for n in range(60)]; return int(np.argmax(W))
c('foule',[libre(4000,400),libre(3000,250),libre(2000,300)],[10,12,6]); c('chances',[utile(4500,400,.3),libre(4000,400,.3),utile(4500,600,.5),libre(4000,600,.5)],[4,9,2,6]); c('apports',[4500*.3*.7**n for n in range(5)],[1350,945,662,463,324],.6); c('recu',[4000*(1-.7**n)/n for n in(4,5,9,10)],[760,666,426,389],.6); c('ex12',[4000*(1-.5**6)/6,4000*(1-.5**7)/7],[656,567]); c('ex13',[4000*(1-.7**5)/5-400,4000*(1-.7**4)/4-400],[266,360],.6)
# 5 durees : l'inventeur choisit numeriquement
def W(T,g=20.,r=.1,Q=40.):
    z=1-np.exp(-r*T); b=mx(lambda b:z*b*Q/r-g*b*b/2,0,Q); return (b*Q+(1-z)*b*b/2)/r-g*b*b/2,b
def best(g,r=.1): T=mx(lambda T:W(T,g,r)[0],5,120); return T,W(T,g,r)[1]
c('vingt',best(20),[20.3,17.4]); c('autres',[best(40)[0],best(40,.05)[0],best(30)[0],best(30)[1],best(50)[0],best(100)[0]],[24.65,40.6,22.7,12.0,26.2,31.7],.051); c('W',[W(T)[0] for T in(5,10,20.3,40,2000)],[2716,3753,4129,4034,4000]); c('pertes',[1-2716/4129>1/3,1-4000/4129],[1,.03],.005); c('ex17',[W(13)[0],1-np.exp(-1.3),brentq(lambda T:W(T)[0]-4000,8,20)],[3991,.727,13.1],.6)
c('min',[best(10.0001)[0],best(5.0001,.2)[0]],[16.95,8.47],.02); c('z',[1-np.exp(-2.029),-np.log(.1)/.1],[.869,23.0])
# etendue
def etroit(R,q=50): return brentq(lambda m:m*(q-m)-R,0,q/2)
m=etroit((1-np.exp(-1))*400); c('etendue',[(1-np.exp(-1))*400,(1-np.exp(-1))*50,m,m*m/2],[253,31.6,5.7,16.3]); m=etroit(200); c('ex18',[m,m*m/2],[4.4,9.6])
b=np.linspace(0,60,600001)
def prime(g,r=.1,Q=40): w=(b*Q+b*b/2)/r-g*b*b/2; i=w.argmax(); return b[i],(b[i]*Q+b[i]**2/2)/r,g*b[i]**2/2,w[i]
c('prime',prime(20),[40,24000,16000,8000],1e-3); c('ex19',prime(25),[26.7,14222,8889,5333]); c('rachat',[4500/4000-1,450*np.exp(-2)/.1],[.125,609]); c('secret',[quad(lambda t:100*np.exp(-.2*t),0,400)[0],quad(lambda t:100*np.exp(-.1*t),0,20)[0],quad(lambda t:100*np.exp(-.11*t),0,900)[0],1/((1-np.exp(-2))/.1)-.1],[500,865,909,.0157])
# donnees
c('ompi',[471+647,1084+329,1311+617,47100/1118,108400/1413,131100/1928,1311/471,100*((1311/471)**(1/3)-1),610/159],[1118,1413,1928,42,77,68,2.78,40.7,3.8]); c('2023',[1413/(1-.297)],[2010],3)
# 24
z=cour(60,80,140); c('ex24',[mono(60,140)[0],*valeurs(80,60,140)[::2],mono(60,140)[1],z[0],z[1],1600-z[1],z[4],1600-z[1]-z[0],(z[2]+z[3])**2/2,(z[2]+z[3])**2/2-800,80**2/2],[100,700,1400,1600,1111,178,1422,93.3,311,1089,289,3200]); c('ex24t',[800+1600,(z[2]+z[3])**2/2+z[0]+z[1]],[2400,2378]); c('ex23',[400-300,400-0,300-0,0],[100,400,300,0])
import numpy as np
b=np.arange(0,60.001,.001)
def pr(t): f=t*10*(40*b+b*b/2)-10*b*b; x=b[f.argmax()]; return x,10*(40*x+x*x/2)-10*x*x
c('prime',[pr(.5)[0],pr(.5)[1],pr(.4)[0],pr(.4)[1],pr(1)[1],pr(1.2)[1],pr(.2)[1]],[13.3,4444,10,3500,8000,6000,1679],.6)
print(ok,'bons,',ko,'ecarts')
