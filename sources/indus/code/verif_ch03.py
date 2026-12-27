# Chapitre 3 : chaque nombre du texte, recalcule. Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import minimize_scalar, brentq
ok=ko=0
def c(n,v,a,t=None):
    global ok,ko
    for x,y in zip(v,a,strict=True):
        s=repr(y); d=len(s.split('.')[1]) if '.' in s and not s.endswith('.0') else 0
        if abs(x-y)<=(t or .5*10**-d*1.02+1e-9): ok+=1
        else: ko+=1; print('ECART',n,x,y)
mx=lambda f,a,b:minimize_scalar(lambda x:-f(x),bounds=(a,b),method='bounded',options={'xatol':1e-10}).x
def parts(s1,s2,p1,p2,lo=0.,hi=100.,N=100):
    d=(p2-p1)/(s2-s1); e=p1/s1; k=N/(hi-lo)
    if e>=d: return 0.,k*(hi-min(max(p2/s2,lo),hi))
    d=min(max(d,lo),hi); return k*(d-min(max(e,lo),d)),k*(hi-d)
def duo(s1,s2,lo=0.,hi=100.,N=100):
    p1,p2=3.,40.
    for _ in range(300):
        p2=mx(lambda z:z*parts(s1,s2,p1,z,lo,hi,N)[1],0,p1+hi*(s2-s1)); p1=mx(lambda z:z*parts(s1,s2,z,p2,lo,hi,N)[0],0,p2*s1/s2)
    a,b=parts(s1,s2,p1,p2,lo,hi,N); return p1,p2,a,b,p1*a,p2*b
th=(np.arange(200000)+.5)/2000
cs=lambda s1,s2,p1,p2:np.maximum(0,np.maximum(th*s1-p1,th*s2-p2)).mean()*100
c('trois',parts(1,2,20,60),[20,60]); D=duo(1,2); c('huit',D+(D[5]/D[4],),[14.3,57.1,28.6,57.1,408,3265,8],.6); c('huit prix',D[:4],[14.3,57.1,28.6,57.1])
K=duo(1.8,2); c('copie',[K[0],K[2],K[4],K[5]],[5.8,32.3,187,832]); g=np.linspace(1,1.3,31); c('4/7',[g[np.argmax([duo(x,2)[4] for x in g])]],[8/7],.011)
B=duo(8/7,2); c('sept',B,[14.3,50,29.2,58.3,417,2917]); c('fractions',[B[5]/20000,B[4]/20000],[7/48,1/48],1e-5); c('sous',[max(duo(x,8/7)[4] for x in np.linspace(.4,1,13))<2916],[1])
c('surplus',[cs(8/7,2,B[0],B[1]),B[4]+B[5],cs(1,2,99,100),B[2]+B[3]],[5833,3333,2500,87.5],1)
m=max((p1*parts(1,2,p1,p2)[0]+p2*parts(1,2,p1,p2)[1],-p2) for p2 in range(60,141,2) for p1 in range(2,p2)); c('monopole',[m[0],-m[1]],[5000,100])
c('bridee',[100*100,300*30,88*100+28*200,200*28-100*12],[10000,9000,14400,4400]); E=duo(1.5,2); c('norme',E,[11.5,30.8,30.8,61.5,355,1893]); c('norme cs',[cs(1.5,2,E[0],E[1]),E[2]+E[3],B[5]-E[5]],[7337,92.3,1024],1)
def oli(s,lo,hi,N=100,cost=lambda s:0.,it=400):   # s decroissant ; meilleure reponse sur grille puis affinee
    s=np.array(s,float); C=np.array([cost(x) for x in s]); p=C+np.array(s)*hi*.1
    def q(i,z):
        h=min([hi]+[(p[j]-z)/(s[j]-s[i]) for j in range(i)]); b=max([lo,z/s[i]]+[(z-p[j])/(s[i]-s[j]) for j in range(i+1,len(s))]); return max(0.,h-b)*N/(hi-lo)
    for _ in range(it):
        for i in range(len(s)):
            f=lambda z:(z-C[i])*q(i,z); G=np.linspace(C[i],C[i]+hi*s[i],90); z=G[np.argmax([f(x) for x in G])]; w=hi*s[i]/80; z=mx(f,max(C[i],z-w),z+w)
            p[i]=.5*(p[i]+(z if f(z)>1e-7 else C[i]))
    return p,[q(i,p[i]) for i in range(len(s))]
p,q=oli([2,1],60,100); c('donne',[p[0],q[0],q[1]],[60,100,0],.02); p,q=oli([2,1],40,100); c('deux',[p[0],p[1],q[0],q[1],p[0]-p[1]],[53.3,6.7,89,11,46.7])
rg=np.random.default_rng(3); bad=0
for _ in range(6):
    s=np.cumsum(rg.uniform(.2,1,4))[::-1]+.4
    for lo,n in((60,1),(27,2),(13,3)): bad+=(np.array(oli(s,lo,100,it=90)[1])>.02).sum()>n
c('theoreme 2',[bad],[0]); p,q=oli([5,4,3,2],14,100); c('14-100',q,[66.4,33.2,.3,0],.06)
C=lambda s:s*s/2; p,q=oli([20,10],10,20,cost=C); c('repas',list(p)+q,[250,100,50,50],.05); p,q=oli([20,10],10,20); c('repas gratuit',[q[1]],[0],1e-6); p,q=oli([18,12],10,20,cost=C); c('ex18',[p[1],p[0],(p[0]-162)*q[0]],[102,192,1500],.3)
p,q=oli([20,17,14,11],10,20,cost=C); c('chacun a des clients',[min(q)>1],[1])
def cour(U,S,c0=1.):                               # quantites par meilleures reponses
    U=np.array(U,float); n=len(U); x=np.ones(n)*S*.1/U
    for _ in range(6000):
        for i in range(n): R=U@x-U[i]*x[i]; x[i]=.9*x[i]+.1*max(0,(np.sqrt(S*U[i]*R/c0)-R)/U[i])
    return U*x/(U@x),S*U*x/(U@x)-c0*x
F=lambda u,n:1-(n-1)/(u[0]*sum(1/x for x in u))
A=cour([1.7,1,1.2,.9],1000); c('prop recette',[A[0][0],A[1][0]],[F([1.7,1,1.2,.9],4),1000*F([1.7,1,1.2,.9],4)**2],1e-3); A=cour([2,1],900); c('ex20',list(A[0])+list(A[1]),[.667,.333,400,100]); c('ex30',cour([1,1,1],900)[1],[100]*3,.01)
for u in(5.,9.5,30.): c('ex21',[cour([u,1,1],1000)[0][1]],[1/(2*u+1)],1e-3)
c('ex21b',[cour([u,u,1],1000)[0][2] for u in(1.5,2,4)],[.5/3.5,0,0],2e-3)
nb=lambda b:brentq(lambda n:2*(n-1)**2-b*n,1.01,60); c('beta',[nb(b) for b in(1,8/3,4.5,6.4,12.25)],[2,3,4,5,8],1e-6)
W=np.linspace(.3,20,200001); P=lambda S:S*np.where(W>2/3,(3*W-2)/(3*W+1),0)**2-S/16*W**4.5; c('pas mieux',[P(1600).max()<1e-6,W[P(1600).argmax()]],[1,1],2e-3)
A=cour([1.3,1,1,1],1000); c('part w',[A[0][0]],[(3*1.3-2)/(3*1.3+1)],1e-4)
c('quatre',[1600/16,16000/16,10**(1/4.5),160**.5],[100,1000,1.67,12.6]); c('cinq',[2*16000*16/(125*4.5),16000/25,16000/25-2*16000*16/(125*4.5)],[910,640,-270])
c('ex2',parts(1,2,30,50),[0,75]); c('ex3',[parts(1,2,20,50)[0],50*parts(1,2,20,50)[1],60*60],[10,3500,3600]); c('ex4',[D[1]/D[0],duo(1.3,2.9)[1]/duo(1.3,2.9)[0]],[4,2*2.9/1.3],1e-3)
D3=duo(1,3); c('ex5',D3,[18.2,109.1,27.3,54.5,496,5950]); D4=duo(1,4); c('ex6',D4,[20,160,26.7,53.3,533,8533]); D7=duo(12/7,3); c('ex7',[D7[4],D7[5],12/7],[625,4375,1.71])
c('ex9',[50*200,150*60,170*50+100*50],[10000,9000,13500]); c('ex10',[50*28,100*42],[1400,4200]); c('ex11',[max(10000-100*(a-28)+5600 for a in range(28,41))],[15600]); G=duo(1.6,2); c('ex12',G,[10,25,31.25,62.5,312.5,1562.5]); c('ex12b',[G[2]+G[3]],[93.75])
c('ex13',[B[4]-360,E[4]-360],[57,-5]); p,q=oli([2,1],50,100); c('ex14',[p[0],q[0],p[0]*q[0]],[50,100,5000],3); p,q=oli([2,1],20,100); c('ex15',list(p)+q,[60,20,75,25],.05)
c('ex16',[np.ceil(np.log2(30)),np.ceil(np.log2(1000))],[5,10]); p,q=oli([2,1],60,80); c('ex17',[p[0],q[0],140-160/3,80],[60,100,86.7,80],.05)
c('ex19',[25,50,25],[25,50,25]); c('ex22',[900/9,2**.375],[100,1.30]); c('ex23',[4*100,8*100,6400/16,4*400],[400,800,400,1600])
p,q=oli([2,1],40,100,600); c('ex24-2',list(q)+[p[0]*q[0],p[1]*q[1]],[533,67,28444,444],1.5); p,q=oli([2,1.5,1],40,100,600); c('ex24-3',list(p)+list(q)+[p[0]*q[0],p[1]*q[1]],[26.7,3.3,0,533,67,0,14222,222],1.5)
c('ex24-5',[max(p*10*min(60,100-p/2) for p in range(60,160)),80*600],[50000,48000]); c('compl',list(parts(1,2,30,80))+[4*3.5/7,max(p*(100-p/3) for p in range(300)),duo(1.9,2)[5]],[20,50,2,7500,430])
pr=np.arange(0,200.01,.01); f=pr*(100-pr/2); m=pr[f.argmax()]; q=np.linspace(m/2,100,200001); g=np.mean(2*q-m)*(100-m/2); c('aide',[360-355,g,7337-g],[5,2500,4837])
print(ok,'bons,',ko,'ecarts')
