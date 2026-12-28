# Chapitre 1 : les nombres du texte, recalcules. Lancer depuis le dossier du volume.
import numpy as np
from math import exp, log, sqrt
from scipy.optimize import minimize
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
r=round
def V(P,c,u): return [float(np.dot(p,u)-x) for p,x in zip(P,c)]
def B(p): return [[1-q,q] for q in p]            # echec, succes
def opt(P,c,k,U):                                 # directement, sans formule
    P=np.array(P); best=None
    for s in range(6):
        x0=np.random.default_rng(s).uniform(0,2*(U+c[k])+1,P.shape[1])
        z=minimize(lambda u:P[k]@u**2,x0,constraints=[{'type':'ineq','fun':lambda u:P[k]@u-c[k]-U}]+[{'type':'ineq','fun':lambda u,j=j:(P[k]-P[j])@u-c[k]+c[j]} for j in range(len(c)) if j!=k],bounds=[(0,None)]*P.shape[1],method='SLSQP',options={'ftol':1e-14,'maxiter':800})
        if z.success and min((P[k]-P[j])@z.x-c[k]+c[j] for j in range(len(c)) if j!=k)>-1e-6 and (best is None or z.fun<best.fun): best=z
    return best
p=[.2,.5,.8]; c=[0,1,3]; P=B(p)
v('pressoir',np.allclose(V(P,c,[4,8]),[4.8,5,4.2])); v('moitie',np.allclose(V(P,c,[3,8]),[4,4.5,4]))
C=[opt(P,c,k,4) for k in range(3)]; v('couts',[r(z.fun,1) for z in C]==[16,27.8,56.1]); v('sal presser',[r(x**2,1) for x in C[1].x]==[11.1,44.4]); v('sal trier',[r(x**2,1) for x in C[2].x]==[2.8,69.4]); v('secret',r(C[1].fun-25,1)==2.8 and r(C[2].fun-49,1)==7.1)
C6=[opt(P,c,k,6).fun for k in(1,2)]; v('ailleurs',[r(x,1) for x in C6]==[51.8,88.1])
d=[0,3,4]; v('introuvable',opt(P,d,1,4) is None and opt(P,d,2,4) is not None)
q4=[.2,.4,.6,.8]; e4=[0,1,3,4]; v('quatre',[opt(B(q4),e4,k,4) is not None for k in range(4)]==[True,True,False,True]); z=opt(B(q4),e4,1,4); v('ex10',r(z.fun,3)==31 and np.allclose(z.x,[3,8],atol=1e-3))
T=[[.8,.1,.1],[.5,.4,.1],[.2,.4,.4]]; z=opt(T,d,1,4); v('fine',np.allclose(z.x,[8/3,38/3,6],atol=1e-3) and r(z.fun,1)==71.3 and [r(x**2,1) for x in z.x]==[7.1,160.4,36]); y=opt(T,d,2,4); v('fine trier',r(y.fun,1)==71.1 and z.fun>y.fun); v('ex32',r(opt(T,[0,3,6],1,4).fun,1)==71.2)
n=lambda s:[s+(1-2*s)*x for x in p]; v('palais',np.allclose(n(.1),[.26,.5,.74]) and r(opt(B(n(.1)),c,1,4).fun,1)==29.3 and r(opt(B(n(.1)),c,1,4).fun-C[1].fun,1)==1.6); v('ex11',np.allclose(n(.2),[.32,.5,.68]) and r(opt(B(n(.2)),c,1,4).fun,1)==32.7 and r(opt(B(n(.2)),c,1,4).fun-C[1].fun,1)==4.9)
z=opt(B(n(.1)),c,2,4); v('ex31',r(z.x[1]-z.x[0],2)==8.33 and r(z.x[0],2)==.83)
v('seuils',r((C[1].fun-16)/.3,1)==39.3 and r((C[2].fun-C[1].fun)/.3,1)==94.4 and r(9/.3)==30 and r(24/.3)==80)
q=[.2,.7,.8]; f=[0,3.4,4]; g=[67*a-(2+b)**2 for a,b in zip(q,f)]; h=opt(B(q),f,2,2).fun; v('trop',np.allclose(g,[9.4,17.74,17.6]) and opt(B(q),f,1,2) is None and r(h,1)==43.1 and r(53.6-h,1)==10.5 and 53.6-h>9.4); v('ex14',r((36-29.16)/.1,1)==68.4 and r((29.16-4)/.5,1)==50.3 and r((h-4)/.6,1)==65.2)
G=1/(.01-.0001); v('feu',r(G)==101 and r(1e-4*G,4)==.0101 and r(exp(1+1e-4*G),3)==2.746 and r(exp(1),3)==2.718 and r(100*(exp(1e-4*G)-1))==1 and 1e-44<exp(1+1e-4*G-G)<1e-43 and 1000*250/10000==25); v('plafond',10200<=G**2<10210)
v('tiers',r(C[1].x[1]**2,1)==44.4 and r(C[2].x[1]**2,1)==69.4); w=C[2].x**2; v('ex19',r(w[1]-w[0],1)==66.7 and r(.2*(w[1]-w[0]),1)==13.3 and r(w[1]-C[2].fun,1)==13.3)
z=opt(B([.3,.6]),[0,1.5],1,5); v('ex1',np.allclose(z.x,[3.5,8.5],atol=1e-3) and r(z.fun,2)==48.25 and 6.5**2==42.25 and z.x[1]**2-72.25<1e-2)
v('ex2',(64+16)/2==40 and (49+9)/2==29); v('ex4',(36+64)/2-49==1)
S=[[.6,.3,.1],[.4,.3,.3],[.2,.3,.5]]; v('ex7',np.allclose((np.array(S[0])+S[2])/2,S[1]) and opt(S,d,1,4) is None)
D=[opt(P,c,k,3).fun for k in range(3)]; v('ex13',[r(x,1) for x in D]==[9,18.8,43.1] and r((D[1]-D[0])/.3,1)==32.6 and r((D[2]-D[1])/.3,1)==81.1 and r(7/.3,1)==23.3 and r(20/.3,1)==66.7)
v('ex16',r(.001/.049,4)==.0204 and r(100*(exp(.001/.049)-1),1)==2.1 and r(.002/.098,4)==.0204); v('ex17',500*250*.001==125); v('ex18',r(log(100),1)==4.6 and r(1/log(100),2)==.22)
K=[opt(B([.5,.8,.9]),[0,1,2],k,8) for k in range(3)]; H=[z.fun for z in K]; v('froid',[r(x,1) for x in H]==[64,82.8,109] and r(K[1].x[0],2)==6.33 and r(K[1].x[1],2)==9.67 and np.allclose(K[2].x,[1,11],atol=1e-3)); v('froid seuils',r((H[1]-64)/.3,1)==62.6 and r((H[2]-H[1])/.1)==262 and r(17/.3,1)==56.7 and r(19/.1)==190); val=lambda R,co:max(a*R-b for a,b in zip([.5,.8,.9],co)); vu=[64,81,100]; v('horloge',r(val(300,vu)-val(300,H),1)==9 and r(val(220,vu)-val(220,H),1)==4.8 and r(.8*220-H[1],1)==93.2 and r(.9*220-100,1)==98)
z=opt(P,c,2,2); v('ex23',np.allclose(z.x,[0,20/3],atol=1e-3) and r(z.fun,1)==35.6 and r(.8*20/3-3,2)==2.33)
l,m,nu=np.linalg.solve([[1,-.6,.6],[1,.75,0],[1,0,-3]],[16/3,76/3,12]); v('ex24',np.allclose([l,m,nu],[14,15.1111,.6667],atol=1e-3))
v('ex25',np.allclose(V(P,c,[2,10]),[3.6,5,5.4])); v('ex26',r(opt(P,c,2,5).fun,1)==71.1); v('ex27',opt(B([.1,.5,.9]),[0,2,5],1,9) is not None); v('ex28',opt(P,[0,1.49,3],1,9) is not None and opt(P,[0,1.51,3],1,9) is None)
print(ok,'bons',ko,'ecarts')
assert round(C[1].x[1]**2,1)==44.4 and round((2*C[1].x[1])**2,1)==177.8 and round((2*C[1].x[1])**2/2,1)==88.9 and round(30-C[1].fun,1)==2.2 and 12-16==-4
