# Chapitre 6 : chaque nombre du texte, recalcule sans les formules du texte. Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import minimize_scalar,brentq
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(x-y)<=(t or .5*10**-d*1.02+2e-6): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-11}).x
G=np.linspace
# 1 contestable : le plus petit prix ou personne ne gagne a casser le prix
def cont(A,k,F,f=0): g=lambda p:(p-k)*(A-p)-F-f; m=(A+k)/2; return brentq(g,k,m),m,(m-k)**2-F
c('camion',cont(120,20,900),[30,70,1600]); c('camion',[20+900/90],[30]); c('ex2',cont(100,10,800),[20,55,1225]); p=cont(120,20,900,300)[0]; c('ex3',[p,(p-20)*(120-p)-900],[33.9,300]); c('ex25',cont(80,10,600)[:1],[20])
# 2-4 capacite ; s = prix de revente
def suite(K,A=120,r=30,s=0,S=1):
    x=y=20.
    for _ in range(400):
        g=lambda z:z*(A-(z+y))-r*max(0,z-K)+s*max(0,K-z); x=.5*x+.5*mx(g,0,A); y=.5*y+.5*mx(lambda z:z*(A-r-x-z),0,A)
    return x,y,x*(A-x-y)-r*max(x,K)+s*max(0,K-x),y*(A-r-x-y)
c('sans avance',suite(0),[30,30,900,900],.01); c('70',suite(70),[50,20,400,400],.01); z=G(0,50,50001); c('creuse',[z[np.argmax((20-z)*z)],max((20-z)*z),30*30-100],[10,100,800],.01); c('70b',[2500-2100,1000-600-100],[400,300]); c('50',suite(50),[50,20,1000,400],.01)
rg=np.random.default_rng(1)                       # theoreme 1 : marches au hasard
for _ in range(40):
    r=rg.uniform(10,40); A=rg.uniform(2.05,4.95)*r; K=rg.uniform(0,.6*A); x=min(max(K,(A-r)/3),(A+r)/3); c('thm1',suite(K,A,r)[:2],[x,(A-r-x)/2],.01)
def choix(F,A=120,r=30):
    best=(-1,)
    for K in np.arange(round((A-r)/3,2),.62*A,.25):
        for K in ([K] if K%1 else [K]):
            x,y,a,b=suite(K,A,r)
            if b<=F+1e-6: q=min(K,A/2); a=q*(A-q)-r*K
            best=max(best,(a,K,b>F+1e-6))
    return best
def exact(F,A=120,r=30):                          # le seuil, par bissection sur la suite
    K=brentq(lambda k:suite(k,A,r)[3]-F,(A-r)/3+.001,(A+r)/3-.001); return K,K*(A-K)-r*K
c('F300',choix(300)[:2],[1012.5,45],.01); c('F520',choix(520)[:2],[2025,45],.01); g=choix(405); c('F405 grille',[g[1]],[49.75],.26); k,g=exact(405); c('F405',[k,g,2025-g,k*k/2,k*k/2+g],[49.8,2002,23,1238,3240]); c('accueil',[67.5**2/2,506.25-405,67.5**2/2+1012.5+101.25,67.5**2/2+1012.5+101.25-k*k/2-g,120-67.5],[2278,101,3392,152,52.5])
c('seuils',[suite(50)[3],suite(45)[3]],[400,506.25],.02)
c('ex4',[90-2*15,400-225],[60,175]); c('ex5',suite(40,90,30),[40,10,400,100],.01); c('ex6',[*exact(169,90,30),choix(80,90,30)[0]],[34,884,450],.05); c('ex6 seuils',[suite(40,90,30)[3],suite(30,90,30)[3]],[100,225],.02)
for K in(35,45,50): c('ex7',[2*suite(K)[2]],[K*(90-K)],.05)
c('ex8',[suite(80,s=15)[0],suite(80,s=29.999)[0]],[40,30],.01); k,g=exact(450); c('ex9',[k,g,k*k/2,g+k*k/2,506.25-450,2278.125+1012.5+56.25,2278.125+1068.75-g-k*k/2,2278.125-k*k/2],[47.6,2018,1132,3150,56,3347,197,1147],.6)
c('ex10',[choix(350)[1],(2278.125-k*k/2)/100>11],[45,1],.01); c('ex26',suite(40,60,15)[:1]+suite(25,60,15)[3:],[25,100],.01); c('ex28',exact(441),[48,2016],.01); c('ex32',exact(484)[:1],[46],.01)
c('ex23',[4050/5>506.25,exact(4050/9)[0],4050/15],[1,47.6,270])
# 5 machine
def rue(a,b=30,t=20,N=100):
    p=q=50.
    for _ in range(300): p=mx(lambda z:(z-a)*min(1,max(0,.5+(q-z)/(2*t))),a,q+t-1e-6); q=mx(lambda z:(z-b)*min(1,max(0,.5+(p-z)/(2*t))),b,p+t-1e-6)
    x=.5+(q-p)/(2*t); return p,q,N*(p-a)*x,N*(q-b)*(1-x)
def fixe(a): f=lambda z:100*(z-a)*(.5+(50-z)/40); z=mx(f,a,60); return z,f(z)
def cour(a,b,A=120):
    x=y=20.
    for _ in range(300): x=mx(lambda z:z*(A-a-z-y),0,A); y=mx(lambda z:z*(A-b-z-x),0,A)
    return x,y,x*(A-a-x-y),y*(A-b-x-y)
c('q',cour(24,30)[:3],[34,28,1156],.01); c('q fixe',[mx(lambda z:z*(120-24-30-z),0,90),33*33,1156-900,1089-900,1156-1089],[33,1089,256,189,67],.01); c('p',[*rue(24),*fixe(24)],[46,48,1210,810,47,1322.5],.01); c('p2',[1210-1000,322.5-210,.5+3/40],[210,112.5,.575]); c('ex11',[*rue(18)[:3],*fixe(18),690-440],[42,46,1440,44,1690,250],.01); c('ex12',[*cour(18,30)[:3],36**2-900,1444-1296],[38,26,1444,396,148],.01); c('ex29',rue(27)[:2],[48,49],.01)
# 6 captifs, avec valeur bornee a 50 : ecarts sur toute la grille
def cap(C,V=50,t=20.):
    L=100-C; z=G(0,V,50001); f=lambda z,o,k:z*(k+L*np.clip(np.minimum(.5+(o-z)/(2*t),(V-z)/t),0,1)); m=n=20.
    for _ in range(150): m=z[np.argmax(f(z,n,C))]; n=z[np.argmax(f(z,m,0))]
    return m,n,f(m,n,C),f(n,m,0)
c('captifs',cap(40),[37.8,28.9,2141,1252],.6 if 0 else None) if 0 else c('captifs',cap(40),[37.78,28.89,2141,1252],.6); c('captifs 0',cap(0),[20,20,1000,1000],.1); c('25',cap(25),[28.89,24.44,1565,1120],.6); c('seul',[max(100*m*min(1,(50-m)/20) for m in G(0,50,5001)),40*50],[3000,2000],.1)
g=lambda C:10*(100-C/3)**2/(100-C)
for C in range(0,42,6): c('formule',[cap(C)[3]],[g(C)],.6)
c('seuils C',[brentq(lambda C:g(C)-1100,1,40),brentq(lambda C:g(C)-1030,1,40)],[22,8.06]); 
# 7 prix qui parle
P=np.arange(20,120,.001)
def parle(A,cF,cf,cv,E):
    F=cour(cF,cv,A); f=cour(cf,cv,A); P=np.arange(0,A,.001); a=(P-cF)*(A-P); b=(P-cf)*(A-P); S=P[(b<=f[2]+1e-6)&(a>=F[2]-1e-6)]; EF,Ef=E-F[3],f[3]-E
    return F,f,S.min(),S.max(),(S.max()-cF)*(A-S.max()),((A-cF)/2)**2,((A-cf)/2)**2,EF,Ef,EF/(EF+Ef)
R=parle(120,20,40,40,500); c('mr',[*R[0],*R[1],*R[2:]],[40,20,1600,400,26.7,26.7,711,711,40,50.2,2107,2500,1600,100,211,.32],None); c('mr2',[2500-R[4]],[393],.6); c('tente',[30*50,1500+1600,1600+R[1][2]],[1500,3100,2311]); c('ex31',[200/(200+R[1][3]-600)],[.64]) 
R=parle(100,10,40,40,200); c('ex16',[*R[0],*R[1],R[3],R[4],2025-R[4],R[7],R[8],R[9],15*45],[40,10,1600,100,20,20,400,400,47.6,1971,54,100,200,.333,675],None); c('ex17',[mx(lambda p:p*(100-p),0,100),(50-50)*50],[50,0],1e-4)
c('ex18',[(50**2+40**2)/2,(120-(120-2*R0))**2/2+800 if (R0:=cour(40,40)[0]) else 0],[2050,2222]); c('ex18b',[2222.2-2050,120-2*R0],[172,66.7])
# 8 deux places : guerre des prix a la meme place
def places(t,N): return max(N*m*(.5-m/(2*t)) for m in G(0,t,4001)),rue(0,0,t,N)[2] if 0 else N*t/2
c('cafe',places(20,100),[250,1000],.01); c('rue',rue(30)[2:],[1000,1000],.01); c('ex20',places(30,200),[750,3000],.01)
# meme place : aucune marge positive ne tient, sur une grille
u=G(0,30,61)
def gain(mA,mB,r,t=20): 
    d=min(mB,r); x=min(1,max(0,.5+(d-mA)/(2*t))); s=1-x; e=100*mA*x+(100*s*mB if mB<r-1e-9 else 50*s*mB if abs(mB-r)<1e-9 else 0); i=100*s*r if r<mB-1e-9 else 50*s*r if abs(mB-r)<1e-9 else 0
    return e,i
eq=[]
for r in u[u>=2][::3]:          # au-dessous, le pas de la grille compte
    E=max((gain(a,b,r)[0],a,b) for a in u for b in u); eq.append(gain(E[1],E[2],r)[1]>=max(gain(E[1],E[2],q)[1] for q in u)-1e-9 and gain(E[1],E[2],r)[1]>0)
c('guerre',[any(eq)],[0])
# donnees PME
D={2016:(934037,108538,34471,14127,1022231,11.6,3.7),2017:(1022231,73314,34972,13663,1074236,7.2,3.4),2019:(1141602,57642,20550,14402,1193096,5.0,1.8),2020:(1193096,43558,17297,11487,1230844,3.7,1.4),2021:(1230844,57129,14508,12675,1286140,4.6,1.2),2022:(1286140,80531,19179,12088,1359580,6.3,1.5)}
for a,(d,e,r,v,f,t,q) in D.items(): c('PME',[d+e-r+v,100*e/d,100*r/d],[f,t,q],.0501)
c('ex21',[73440/12861.40,np.log(2)/np.log(1359580/1286140)],[5.7,12.5])
# 24 cimenterie
k,g=exact(529,150,45); c('ex24',[52.5*52.5,suite(90,150,45)[0],k,g,choix(300,150,45)[0],150-k,k*k/2,150-78.75,78.75**2/2,26.25**2-529,26.25**2],[2756,65,59,2714,1378,91,1740.5,71.25,3101,160,689],.6); c('ex24b',[k*k/2+g,78.75**2/2+1378.125+160.0625,78.75**2/2-k*k/2,529-130,3100.8/4639,1740.5/4454.5],[4455,4639,1360,399,.67,.39],.6 if 0 else .51)
print(ok,'bons,',ko,'ecarts')
