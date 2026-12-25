"""Vérification des nombres du chapitre 10. Lancer : python3 code/verif_ch10.py"""
import itertools, math
import numpy as np
ok=n_=0
def T(c,m=''):
    global ok,n_; n_+=1; ok+=bool(c)
    if not c: print('ECHEC',m)
def pr(a,b,m='',t=6e-4): T(abs(a-b)<=t,f'{m} {a} {b}')
# nouveau venu et équipement : équilibres de Nash sans hasard
def nash(G):   # G[(i,j)]=(g1,g2)
    I=sorted({k[0] for k in G}); J=sorted({k[1] for k in G})
    return {k for k in G if all(G[k][0]>=G[i,k[1]][0] for i in I) and all(G[k][1]>=G[k[0],j][1] for j in J)}
E={('D','p'):(0,8),('D','c'):(0,8),('B','p'):(3,3),('B','c'):(-2,1),('M','p'):(1,4),('M','c'):(-3,2)}
T(nash(E)=={('D','c'),('B','p')})
E2=dict(E); E2['M','c']=(-3,5); T(nash(E2)=={('D','c'),('B','p')})
for mu in np.linspace(0,1,101):
    T(3*mu+4*(1-mu)>mu+2*(1-mu)); d=(mu+5*(1-mu))-(3*mu+4*(1-mu))
    if abs(mu-1/3)>1e-9: T((d>0)==(mu<1/3))
pr(.2/.3,2/3); pr(.25*1+.75*5,4); pr(.25*3+.75*4,3.75)
# cheval de Selten
def cheval(p,q,l):  # p,q = prob. de descendre ; l = gauche
    g=np.array; return p*(l*g([3,3,2]))+(1-p)*(q*(l*g([4,4,0])+(1-l)*g([0,0,1]))+(1-q)*g([1,1,1]))
S=[s for s in itertools.product((0,1),repeat=3) if all(cheval(*s)[i]>=cheval(*[1-x if j==i else x for j,x in enumerate(s)])[i] for i in range(3))]
T(set(S)=={(1,0,1),(0,0,0)},S)
def croit(e1,e2): return e1/(e1+(1-e1)*e2)
e=1e-6; pr(croit(e,3*e),.25); pr(croit(e,2*e),1/3); pr(croit(e,e*e),1); pr(croit(e,4*e),.2)
for l in (.1,.25,.3): T((max(3*l,4*l)<=1)==(l<=.25))
# diplôme
def separe(e,yB,yH,cB,cH): return yB>=yH-cB*e-1e-9 and yH-cH*e>=yB-1e-9
for (yB,yH,cB,cH),(a,b) in {(40,80,20,10):(2,4),(30,70,25,8):(1.6,5),(0,30,15,5):(2,6),(40,80,15,10):(8/3,4)}.items():
    g=np.linspace(0,8,8001); s=[x for x in g if separe(x,yB,yH,cB,cH)]; pr(s[0],a,t=2e-3); pr(s[-1],b,t=2e-3)
for lam,w,m in ((.5,60,1),(.75,70,1.5),(.99,79.6,1.98)): pr(40+40*lam,w); pr((w-40)/20,m)
pr(80-10*40/15,53.333); pr(70-8*1.6,57.2)
# critère intuitif : force brute sur une grille de gestes
def echoue(g_B,g_H,uses,yB=40,yH=80,cB=20,cH=10):
    out=[]
    for m in np.arange(0,6.001,.05):
        if any(abs(m-u)<1e-9 for u in uses): continue
        inutB=yH-cB*m<g_B-1e-9; inutH=yH-cH*m<g_H-1e-9
        rest=[t for t,i in (('B',inutB),('H',inutH)) if not i]
        if not rest: continue
        bas=yB if 'B' in rest else yH
        if bas-cB*m>g_B+1e-9 or bas-cH*m>g_H+1e-9: out.append(round(m,2))
    return out
for ep in (0,.5,1): T(echoue(60-20*ep,60-10*ep,[ep]),ep)
f=echoue(60,60,[0]); T(min(f)==1.05 and max(f)==1.95,f)
for es in (2.5,3,4): T(echoue(40,80-10*es,[0,es]),es)
f=echoue(40,50,[0,3]); T(min(f)==2.05 and max(f)==2.95,f)
T(not echoue(40,60,[0,2])); T(80-20*.03<79.6<80-10*.03)
# petit déjeuner
def dej(t,m,defi): return (m==('cafe' if t=='fort' else 'lait'))*1+2*(not defi)
T(dej('fort','lait',0)==2 and dej('fort','cafe',1)==1 and dej('fragile','lait',0)==3 and dej('fragile','cafe',0)==2)
T(dej('fort','cafe',0)==3 and dej('fragile','lait',1)==1)
r=2/3; pr(.4/(.4+.6*r),.5); T(2*(1-.5)==1 and 1+2*.5==2 and dej('fort','lait',1)==0)
# conseiller
for b,x,a1,a2 in ((.1,.3,.15,.65),(.2,.1,.05,.55),(.05,.4,.2,.7)):
    pr(.5-2*b,x); pr(x/2,a1); pr((1+x)/2,a2)
    for t in np.linspace(0,1,201):
        if abs(t-x)>1e-9: T((abs(a1-t-b)<abs(a2-t-b))==(t<x))
pr((.3**3+.7**3)/12,.0308); pr(1/12,.0833); T(.5-2*.3<0)
# trois portes, quatre portes (simulation exacte par poids)
pr(1/1.5,2/3); pr((1-1/4)/2,3/8)
# garantie, prêt, label
T(80*.5==40 and 400*.1==40); r=2/3; pr(.4/(.4+.6*r),.5); pr(.4+.6*r,.8)
T(1000-500-200*2==100 and 1000-850-50*3==0 and 1000-850-50*2==50)
T((1000+600)/2==800 and .75*1000+.25*600==900 and 1000-500-200==300 and 1000-850-50==100)
# enchère au second prix : (10, 0) est de Nash, 10 est faiblement dominé par 3
def u(a,b,v): return v-b if a>=b else 0
T(all(u(10,0,3)>=u(a,0,3) for a in range(11)) and all((5-10 if b>10 else 0)<=0 for b in range(11)))
T(all(u(3,b,3)>=u(10,b,3) for b in range(11)) and any(u(3,b,3)>u(10,b,3) for b in range(11)))
# les villes, pour un seuil quelconque
def modele(B,p1,p2):
    s=lambda n:B**n
    def dehors(n,m): return .4 if abs(m-s(n))<1e-13 else float(m>s(n))
    def tot(n,m): return m if n==1 else min(1,m/s(n-1))
    def suiv(n,m): return max(m,s(n-1)) if m>0 else 0.
    def V(n,m):
        if n==0: return 0.
        d=dehors(n,m); ent=3*n if (n==1 or m<=s(n-1)+1e-13) else 1+V(n-1,suiv(n,m))
        return d*(8+V(n-1,m) if d else 0)+(1-d)*ent
    return dehors,tot,suiv,V
for B,p1,p2 in ((.6,3,-2),(.5,1,-1)):
    dehors,tot,suiv,V=modele(B,p1,p2)
    for m0 in (.001,.01,.02,.05,.1,.3,.5):
        for n in range(1,21):
            for m in {m0,B**n,B**(n-1) if n>1 else m0}:
                g=p1*(1-tot(n,m))+p2*tot(n,m); d=dehors(n,m)
                T(g<=1e-9 if d==1 else g>=-1e-9 if d==0 else abs(g)<1e-9,(B,m,n))
                c=1+V(n-1,suiv(n,m)) if n>1 else 1; T(c<=3*n+1e-9 if (n==1) else (abs(c-3*n)<1e-9 if m<=B**(n-1)+1e-13 else c>=3*n+3-1e-9),(B,m,n,'c'))
                v=V(n,m); T(abs(v-3*n)<1e-9 if m<B**n-1e-13 else abs(v-3*n-2)<1e-9 if abs(m-B**n)<1e-13 else v>=3*n+5-1e-9)
                if n>1 and 0<m<B**(n-1): pr(m/tot(n,m),B**(n-1))
_,_,_,V=modele(.6,3,-2)
for m,c,g in ((.01,11,115),(.05,15,135),(.001,7,95),(.5,19,155),(.02,13,125)):
    T(sum(m>.6**k for k in range(1,21))==c); pr(V(20,m),g)
T(sum(.01>.6**k for k in range(1,101))==91); T(sum(.01<=.5**k for k in range(1,50))==6)
pr(.01/.6**8,.5954); pr(1/6*.8+.2,1/3); pr(1+.4*8+.6*3,6)
for a,b in ((.6**9,.0101),(.6**10,.0060),(.6**5,.078),(.6**6,.047),(.6**13,.0013),(.6**14,.0008),(.6**7,.028),(.6**8,.017)): pr(a,b,t=5e-4)
print(ok,'/',n_)
