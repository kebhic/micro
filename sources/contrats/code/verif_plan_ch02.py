# Nombres du plan du chapitre 2. Lancer depuis le dossier du volume.
import numpy as np
from scipy.optimize import minimize, linprog
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
r=round
def opt(P,c,k,U,mono=False,qui=None):
    P=np.array(P,float); best=None; J=[j for j in range(len(c)) if j!=k] if qui is None else qui
    for s in range(8):
        x0=np.random.default_rng(s).uniform(0,2*(U+c[k])+1,P.shape[1])
        C=[{'type':'ineq','fun':lambda u:P[k]@u-c[k]-U}]+[{'type':'ineq','fun':lambda u,j=j:(P[k]-P[j])@u-c[k]+c[j]} for j in J]
        if mono: C.append({'type':'ineq','fun':lambda u:np.diff(u)})
        z=minimize(lambda u:P[k]@u**2,x0,constraints=C,bounds=[(0,None)]*P.shape[1],method='SLSQP',options={'ftol':1e-14,'maxiter':900})
        if z.success and all((P[k]-P[j])@z.x-c[k]+c[j]>-1e-6 for j in J) and (not mono or min(np.diff(z.x))>-1e-6) and (best is None or z.fun<best.fun): best=z
    return best
mlr=lambda P:all(np.all(np.diff(np.array(P[i+1])/np.array(P[i]))>-1e-12) for i in range(len(P)-1))
if __name__=='__main__':
    # huile fine : pas de bon ordre, et le contrat croissant n'existe pas
    T=[[.8,.1,.1],[.5,.4,.1],[.2,.4,.4]]; v('fine non ordonnee',not mlr(T)); v('fine, croissant impossible',opt(T,[0,3,4],1,4,True) is None)
    A=[[.8,.1,.1],[.6,.2,.2],[.2,.3,.5]]; z=opt(A,[0,1,2],1,4); v('bon ordre, et il descend',mlr(A) and np.allclose(z.x,[3,13,3],atol=1e-3) and r(z.fun,1)==41 and opt(A,[0,1,2],1,4,True) is None)
    # bon ordre et efforts de moins en moins utiles : seule la voisine paresseuse compte
    B=[[.6,.3,.1],[.4,.35,.25],[.3,.35,.35]]; F=lambda P:np.cumsum(P,1)[:,:2]
    c=[0,1,2]; cv=np.all(F(np.array(B))[1]<=.5*(F(np.array(B))[0]+F(np.array(B))[2])+1e-12); a=opt(B,c,1,4); b=opt(B,c,1,4,qui=[0]); v('convexe',mlr(B) and cv and min(np.diff(a.x))>=0 and abs(a.fun-b.fun)<1e-6); print('  ',a.x.round(2),(a.x**2).round(1),r(a.fun,2),'plus grand effort',opt(B,c,2,4).x.round(2),opt(B,c,2,4,qui=[1]).fun-opt(B,c,2,4).fun)
    # sans peur du risque, sans argent : tout sur le meilleur signe
    p,q=np.array([.2,.3,.5]),np.array([.5,.3,.2]); s=linprog(p,A_ub=[-(p-q)],b_ub=[-3],bounds=[(0,None)]*3); v('prime au sommet',np.allclose(s.x,[0,0,10]) and r(s.fun,6)==5); x=np.array([0,50,100]); v('part',r(3/((p-q)@x),3)==.1 and r(.1*(p@x),2)==6.5)
    # dette, part, tout ou rien : resultats 20, 60, 120
    G,H,x=np.array([.1,.3,.6]),np.array([.5,.3,.2]),np.array([20,60,120.])
    e=lambda D:min(1,max(0,(G-H)@(x-D)/50)); pr=lambda D:(e(D)*G+(1-e(D))*H)@D; tot=lambda D:(e(D)*G+(1-e(D))*H)@x-25*e(D)**2
    from scipy.optimize import brentq
    d=brentq(lambda t:pr(np.minimum(x,t))-44,25,80); u=brentq(lambda t:pr(t*x)-44,.3,.9); w=brentq(lambda t:pr(np.array([20,60,t]))-44,20,80)
    D1,D2,D3=np.minimum(x,d),u*x,np.array([20,60,w]); v('dette 53,7',r(d,1)==53.7 and r(e(D1),2)==.53 and r(tot(D1),1)==66.2); v('part 72 %',r(u,2)==.72 and r(e(D2),2)==.22 and r(tot(D2),1)==59.6); v('tout ou rien',47.8<=w<=47.9 and r(e(D3),2)==.58); v('ideal',r((G-H)@x/50,9)==.8 and r(tot(np.zeros(3)),6)==68)
    v('100 ou 20',r((1-.4)*40+.4*20,9)==32)
    print(ok,'bons',ko,'ecarts')
