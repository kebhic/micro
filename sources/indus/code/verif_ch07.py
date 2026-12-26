# Chapitre 7 : chaque nombre du texte, recalcule sans les formules du texte. Lancer depuis le dossier du volume.
import numpy as np
from itertools import product
from scipy.optimize import minimize_scalar
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(x-y)<=(t or .5*10**-d*1.02+2e-6): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-11}).x
def cour(a,b,A=120):
    x=y=20.
    for _ in range(200): x=mx(lambda z:z*(A-a-z-y),0,A); y=mx(lambda z:z*(A-b-z-x),0,A)
    return x,y,A-x-y,x*(A-a-x-y),y*(A-b-x-y)
# 1 guerre
D=cour(30,30)[3]-200; q=mx(lambda z:z*(90-z),0,90); M=q*(90-q)-200; c('base',[D,M],[700,1825])
def guerre(T,d=.8,D=700,M=1825,l=200,n=6000): a=np.arange(n); return np.sum(d**a*np.where(a<T,-l,M))-np.sum(d**a*D)
def duree(**k): return sum(guerre(T,**k)>=0 for T in range(1,120))
c('trois',[guerre(T) for T in range(1,7)],[3600,1980,684,-353,-1182,-1846]); c('t',[900/2025,.8**3,.8**4,duree(),duree(d=.9),duree(l=700),duree(d=.95),duree(d=.97)],[.444,.512,.410,3,7,2,15,26])
c('ex3',[50*10+200,1400/2525,.9**7,.9**8],[700,.554,.478,.430])
for A,k,f in((100,40,100),(80,20,0),(300,10,900)): x=cour(k,k,A); q=mx(lambda z:z*(A-k-z),0,A); c('4/9',[x[3]/(q*(A-k-q))],[4/9],1e-5)
V=lambda x,d=.8:x/(1-d); c('rachat',[-200+.8*V(M),V(M),V(M)-500,V(D),V(M)-(-200+.8*V(M)),V(M)-V(D),3500-2025],[7100,9125,8625,3500,2025,5625,1475]); c('oncle',[-200+.8*V(D),(9125-3500)/(9125-2600)],[2600,.86]); c('ex26',[V(500,.9)],[5000])
for T in range(1,9): c('accord',[2*(-200)*(1-.8**T)/.2+.8**T*V(M)<V(M)],[1])
# 2 bourse : arbre complet, reserve finie
def arbre(n):                                    # gain (chasseur, proie) depuis une annee, par recurrence sur la reserve
    if n==0: part=True
    else: part=0>=-200+arbre(n-1)[1]
    g=(V(M),0) if part else (-200+.8*arbre(n-1)[0],-200+.8*arbre(n-1)[1]); return g
for n in(0,1,3,5,50): c('bourse',arbre(n),[9125,0])
# 3 preteur, par enumeration des sorts
def pret(bh,bl,R,pi=1000,th=.5,I=100): return -I+(1-th)*(R-bh*I)-th*bl*I
def meilleur(pi,th,I,dmax=1.,n=601):
    g=np.linspace(0,1,n); best=(-1e9,)
    for bh in g[::1] if n<700 else g:
        bl=g[(bh-g<=dmax+1e-9)&(g<=bh)]; R=np.minimum((bh-bl)*(1-th)*pi,pi); v=pret(bh,bl,R,pi,th,I); k=v.argmax(); best=max(best,(v[k],bh,bl[k],R[k]))
    return best
c('dur',meilleur(1000,.5,100),[100,1,0,500],1e-6); c('ecart',meilleur(1000,.5,100,2/3),[33.3,.67,0,333],None); c('souple',[pret(1,1/3,1000/3),.5+.5/3,.5*2/3],[0,.667,.333],.001); c('attaque',[.3*1000-200,200/300],[100,2/3],1e-9)
c('ex7',meilleur(800,.4,150),[48,1,0,480],1e-6); c('ex8',[.3*600,meilleur(800,.4,150,5/6)[0],pret(1,1/6,400,800,.4,150)],[180,15,-10],.02); c('ex10',[pret(1,0,1000/3),.5/3*100],[17,17]); c('ex27',meilleur(600,.5,50)[:1],[75],1e-6); c('ex28',[100/(.2*800)],[.625])
rg=np.random.default_rng(3)                      # veracite : simulation du choix de l'emprunteur
for _ in range(20): bh,bl=rg.random(2); R=rg.random()*600; c('vrai',[(1000-R+bh*500>=1000+bl*500)==(R<=(bh-bl)*500)],[1])
# 4 juger
x=cour(30,40); c('moins',[*x,x[4]-200,10*80-200,30+200/80,60*0+75],[33.3,23.3,63.3,1111,544,344,600,32.5,75]); c('trois prix',[18+32-30,25+.4*20-30,20-30],[20,3,-10]); x=cour(30,45); c('ex13',[*x[:3],15*75-200,x[3]-200],[35,20,65,925,1025]); c('ex12',[90-100+40],[30])
# 5 lier : prix du lot P, clients un par un
u=(np.arange(20000)+.5)/20000
def lie(a,t=20.,k=30.,vA=50.):
    P,q=60.,40.; cA=vA-a
    f=lambda P,q:(P-vA-q+2*t*u-t<=0).mean()
    for _ in range(80): P=.5*P+.5*mx(lambda z:(z-cA-k)*min(1,max(0,.5+(q-z+vA)/(2*t))),0,q+vA+t); q=.5*q+.5*mx(lambda z:(z-k)*min(1,max(0,.5-(z-P+vA)/(2*t))),k,max(k+1e-6,P-vA+t))
    s=f(P,q); return P,q,100*(P-cA-k)*s,100*(q-k)*(1-s),1-s
r=lie(50); c('lie',r,[66.7,33.3,3361,28,.08],None); c('p1',[r[0]-50,50-33.3],[16.7,16.7]); c('a30',lie(30)[2:4],[2250,250],1); c('a12',lie(12)[3:4],[640],1); c('a25',lie(25)[2:4],[2007,340],.8)
for a in(5,15,27,45,58): z=lie(a); c('moins',[z[2]<100*a+1000,z[3]<1000],[1,1])
c('seuil',[lie(27.0)[3]>300,lie(27.3)[3]<300],[1,1]); p=np.arange(30,90,.01); g=100*(p-30)*np.clip((90-p)/20,0,1); c('seul',[p[g.argmax()],g.max()+5000],[70,9000],.02)
c('chicago',[max(P-50 for P in range(300) if 190-P>=90-30),max(P-35 for P in range(300) if 60-P+99>=99-25)],[80,50])
c('ex17',[1000-300,28-300],[700,-272]); tr=20*np.minimum(u,1-u).mean(); c('ex18',[tr,20*u.mean(),(20+5)*100,3000-2500-700],[5,10,2500,-200],.01)
# 6 contrats
def client(A,k): p=mx(lambda z:(z-k)*(A-z),k,A); return p,(p-k)*(A-p),(A-k)**2/2-(A-p)**2/2
c('client',client(100,40),[70,900,1350],1e-3); c('ex19',client(80,40),[60,400,600],1e-3); c('ex30',client(60,20)[1:],[400,600],1e-3); c('cs',[60**2/2,30**2/2,10*60],[1800,450,600])
besoin=min(k for k in range(1,9) if 600*k>1700)
def acheter(N,m): return min(k for k in range(N+1) if N-k<m)
c('quatre',[besoin,acheter(4,3),2*1350,3600-2700,acheter(6,4),3*1350,5400-4050,acheter(5,3)],[3,2,2700,900,3,4050,1350,3])
def g(s,i,m=3): return 1800 if (s.count(0)>=m and s[i]==0) else 450
eq=sorted(sum(s) for s in product((0,1),repeat=4) if all(g(s,i)>=g(s[:i]+(1-s[i],)+s[i+1:],i) for i in range(4))); c('equilibres',eq,[0,3,3,3,3,4])
def seq(manque,reste,x=1350,gain=3600):          # paiement total, offres successives ; None : pas d'exclusion
    if manque==0: return 0
    if reste<manque: return None
    refus=seq(manque,reste-1)
    prix=0 if refus is not None else x           # s'il refuse, exclusion quand meme ?
    suite=seq(manque-1,reste-1); tot=None if suite is None else prix+suite
    ch=[z for z in(tot,refus) if z is not None and z<gain]; return min(ch) if ch else None
c('ex21',[seq(2,4),seq(1,1),seq(2,2)],[0,1350,2700])
for k in(2,3): L=(0,)*k+(1,)*(4-k); c('ex22',[g(L,0)>450],[k==3])
# 24 huile
c('huile',[500*20-4000,-500*10-4000,1000*50-4000,15000/55000,duree(d=.98,D=6000,M=46000,l=9000),27000/9000,np.log(15/55)/np.log(.98)],[6000,-9000,46000,.273,64,3,64.3]); m=np.arange(0,80); c('huile m',[m[1000*(m-10)>=500*(m+20)][0]],[40]); c('huile cl',[30*1000*3],[90000])
print(ok,'bons,',ko,'ecarts')
