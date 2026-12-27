# Chapitre 5 : chaque nombre du texte, recalcule. Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import minimize_scalar,brentq
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(x-y)<=(t or .5*10**-d*1.02+1e-9): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-11}).x
def dates(T,d,V=100,N=100):                      # recurrence arriere, sans les formules
    b,A=1.,0.
    for _ in range(T): f=lambda x:(1-x)*b*x+d*A*x*x; x=mx(f,0,1); A,pr=f(x),b*x; b=1-d+d*pr
    return V*pr,N*V*A,x
c('demain',[(50-.8*25)/.2],[150]); D=dates(2,.8); c('deux',[D[2]*100,D[0],D[2]*50,D[1],100-37.5],[75,45,37.5,2250,62.5]); c('parts',[45*25,.8*37.5**2],[1125,1125])
c('tentation',[25*25,.8*625],[625,500]); I=dates(400,.8); c('coase',[I[0],I[0]*I[2],I[0]*I[2]**2,I[1],I[1]/2500],[30.9,21.4,14.8,1545,.62]); F=dates(4000,.99); c('vite',[F[0],F[1],F[2]**20,1-F[1]/2500],[9.1,455,.15,.82],.6 if 0 else None); c('fig',[dates(T,.8)[0] for T in(3,5,10)],[41.3,36.4,32.0]); c('vingt',[.8**(1/20)],[.99],.002)
# equilibre de Coase : ecarts du vendeur face a des clients qui acceptent p <= beta v, prix tires au hasard sur 60 dates
rg=np.random.default_rng(2)
for d in(.5,.8,.95):
    b=(1-d)**.5; best=0
    for _ in range(20000):
        w=100.;g=0
        for k in range(40):
            z=w*rg.uniform(.3,1) if rg.random()<.8 else w/(1+b); g+=d**k*(w-z)*b*z; w=z
        best=max(best,g)
    c('ecarts vendeur',[best<=5000*b/(1+b)+1e-6],[1])
    v=np.linspace(.05,100,4000); pr=100*b/(1+b)**np.arange(1,400); G=d**np.arange(399)*(v[:,None]-pr); k=G.argmax(1); seuil=100/(1+b)**(k+1); c('clients',[np.mean((v>=seuil-1e-6)&(v<=seuil*(1+b)+1e-6))],[1],1e-9)
# engagement : suites de prix au hasard, clients optimaux
best=0; v=np.linspace(0,100,2001)
for _ in range(4000):
    p=rg.uniform(20,100,5); G=.8**np.arange(5)*(v[:,None]-p); k=G.argmax(1); best=max(best,100*np.mean(np.where(G.max(1)>0,.8**k*p[k],0)))
c('engagement',[best<=2501],[1])
c('louer',[mx(lambda p:p*(100-5*p),0,20),500/.2],[10,2500],1e-4); c('rembourser',[max((50-q)*q-50*(50-q) for q in np.arange(0,50,.5))<=0,10*40,50*10],[1,400,500])
def rue(t,k,mu,N=100,lo=None):                   # equilibre par reponses, marge totale z-k+mu
    p=q=k+t-mu+7.; lo=k-mu if lo is None else lo
    for _ in range(500):
        f=lambda z,o:(z-k+mu)*min(1,max(0,.5+(o-z)/(2*t))); p=.6*p+.4*mx(lambda z:f(z,q),lo,lo+3*t); q=.6*q+.4*mx(lambda z:f(z,p),lo,lo+3*t)
    return p,N/2*(p-k+mu)
c('cartouche',rue(20,30,32),[18,1000],.01); c('total',[18+.8*70,50+.8*30,50+.8*50,1000*1.8],[74,74,90,1800])
def club(k,s,t,W=None):                          # grille fine, valeur W, ecarts globaux
    g=np.arange(.05,(W or 400),.05); m=n=t/(1-k)
    dem=lambda z,o,s:k*s*(np.clip((W-z)/t,0,1) if W else 1)+(1-k)*np.clip(.5+(o-z)/(2*t),0,1 if not W else np.clip((W-z)/t,0,1))
    for _ in range(300):
        a=g[np.argmax(g*dem(g,n,s))]; b=g[np.argmax(g*dem(g,m,1-s))]; m,n=.5*m+.5*a,.5*n+.5*b
    x=.5+(n-m)/(2*t); return m,n,x,k*s+(1-k)*x
c('club',club(.5,.5,20,70)[:2],[40,40],.11); c('inegal',club(.5,.7,20,70),[42.7,37.3,.367,.533],.11); c('sans',club(0,.5,20,70)[:1],[20],.11)
def suite(s,k,n):
    out=[]
    for _ in range(n): e=2*k*(2*s-1)/(3*(1-k))/2; s=k*s+(1-k)*(.5-e); out.append(100*s)
    return out
c('parts',suite(.7,.5,3),[53.33,50.56,50.09]); c('depart',[20/.8,15*100],[25,1500])
c('ex1',[80-50,.9*50,(50-27)/.1],[30,45,230]); c('ex2',[(45-30)/.2],[75]); D=dates(2,.5); c('ex3',[D[2]*100,D[0],D[2]*50,D[1],dates(2,2/3)[1],mx(lambda d:-dates(2,d)[1],.3,.95)],[60,45,30,2250,2222,.667],.6 if 0 else None); D=dates(2,.8,60,300); c('ex4',[D[2]*60,D[0],D[2]*30,D[1]],[45,27,22.5,4050]); D=dates(3,.8); c('ex5',[D[2]*100,D[0],D[1]],[73.7,41.3,2063])
c('ex6',[(60-32)/.2,.8*40*60],[140,1920]); c('ex7',[brentq(lambda d:dates(900,d)[1]-1250,.7,.95)],[.889]); D=dates(300,.75); c('ex8',[D[0],D[0]*D[2],D[1],D[2]**3],[33.3,22.2,1667,.296]); D=dates(900,.96); c('ex9',[D[0],D[1]],[16.7,833]); c('ex9b',[5000*(1/19)/(20/19)/50,1-1/361],[5,.997])
g=dates(400,.8)[2]; b=.2**.5; c('ex10',[100*g**k for k in(1,2,3,4,5)]+[b*100*g**5],[69.1,47.7,33.0,22.8,15.8,7.05],.06); c('ex11',[2500-1545],[955]); c('ex12',[mx(lambda p:p*(200-10*p),0,20),5/.1],[10,50],1e-4)
c('ex13',[98**2/100*dates(400,.8)[1]/100,mx(lambda p:(p-2)*(100-5*p),2,20),9*45,405/.2],[1484,11,405,2025],.6); c('ex14',[mx(lambda q:(50-q)*q-25*(50-q),0,50),12.5**2],[37.5,156],.3)
c('ex15',rue(15,20,25),[10,750],.01); c('ex16',[rue(30,100,120)[0],rue(30,100,24)[0]],[10,106],.01); g0=np.arange(0,25,.01); c('ex17',[g0[np.argmax((g0+20)*np.clip(.5-g0/20,0,1))],50*20],[0,1000]); c('ex19',[20/.8,20/.25],[25,80]); c('ex20',club(.4,.8,12,40),[21.6,18.4,.367,.54],.06); c('ex21',[x-50 for x in suite(.7,.5,2)],[3.3,.6]); c('ex22',[50*40,50*25],[2000,1250]); c('ex23',[.5*20+.5*50],[35])
# logiciel : surplus des clients avec la vente sans promesse, client par client
v=(np.arange(200000)+.5)/1000; pr=200*b/(1+b)**np.arange(1,80); G=np.array([(.8**k*(v-pr[k])) for k in range(79)]).max(0); S=1000*np.maximum(G,0).mean(); D=dates(400,.8,200,1000)
c('ex24',[D[0],D[1],S,S+D[1],1000*np.maximum(v-100,0).mean(),50000-D[1],S-25000],[61.8,30902,53647,84549,25000,19098,28647],.6); c('ex26',[dates(500,.91)[0]],[23.1]); c('ex30',[suite(.7,.6,1)[0]],[54],1e-6); c('ex31',[dates(300,.75)[2]**6,dates(300,.75)[2]**5>.1],[.088,1]); c('ex32',[dates(1000,.96)[0]],[16.7]); c('compl',[rue(10,40,25)[0],12/(2/3)],[25,18],.01)
w=np.linspace(60,100,40001); g=(w-.8*(w-60))*(100-w)+.8*60*(w-60); c('stock',[g.max(),w[g.argmax()],50*50],[2400,60,2500]); c('captifs',[20/(1-k) for k in(0,.25,.5)],[20,26.7,40]); c('trois',[dates(3,.8)[1]],[2063])
print(ok,'bons,',ko,'ecarts')
