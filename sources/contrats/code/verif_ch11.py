# Chapitre 11 : nombres du texte ; enonces testes par recherche directe sur des cas tires au hasard.
import numpy as np
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.006:np.allclose(a,b,atol=d); rng=np.random.default_rng(11)
X=np.linspace(0,40,400001); mx=lambda f:X[np.argmax(f-X**2/2)]; T=lambda a,x:a*x-x*x/2
b=True
for _ in range(60):
    a=rng.uniform(1,20); be,s,th,q,pi=rng.uniform(0,1,5); m=rng.uniform(0,a); n=rng.uniform(0,9); A,B=rng.uniform(5,90,2); R=rng.uniform(0,a*a); wL=rng.uniform(0,3)
    b&=pr(mx(be*a*X),be*a,2e-4) and pr(T(a,be*a),be*(2-be)*a*a/2)
    b&=pr(mx(m*X+be*(a*X-m*X-wL)),m+be*(a-m),2e-4) and pr(mx(n*X+be*(-n*X)),(1-be)*n,2e-4)
    g=np.linspace(0,1,100001); G=A*g*(2-g)+B*(1-g*g); b&=pr(g[G.argmax()],A/(A+B),2e-5) and pr(G.max(),A+B-A*B/(A+B))
    b&=pr(mx(be*(1-q)*(3+a*X)),be*(1-q)*a,2e-4) and pr(mx(s*a*X+th*(1-s)*a*X),(s+th*(1-s))*a,2e-4)
    b&=pr(mx(pi*a*X),pi*a,2e-4) and pr(T(pi*a,pi*a)-(pi*a*a-a*a/2),(1-pi)**2*a*a/2)
    b&=pr(g[(g*(2-g)*a*a/2-R*g).argmax()],1-R/a**2,2e-5)
    vv=rng.uniform(20,90); C=rng.uniform(0,vv); P=rng.uniform(C,C+2*vv); r=be*(vv+a*X-C); rec=np.where(P-C<=r,P-C,r); b&=mx(rec)<=be*a+2e-4
v('enonces, 60 tirages',b)
# droit de livrer : couts quelconques, loi qui depend du soin
b=True
for _ in range(200):
    vv=rng.uniform(10,90); C0=rng.uniform(0,120,8); k=rng.uniform(.5,8); x=np.linspace(0,15,1501); w=rng.dirichlet(np.ones(8)); base=rng.uniform(.3,1,8)
    C=np.maximum(C0[:,None]-k*base[:,None]*x,0); p0=rng.uniform(-50,50); liv=p0+vv-C>p0; kam=(w[:,None]*np.where(liv,p0+vv-C,p0)).sum(0)-x**2/2; tot=(w[:,None]*np.maximum(vv-C,0)).sum(0)-x**2/2
    b&=pr(tot[kam.argmax()],tot.max(),1e-9) and bool((liv==(C<vv)).all())
v('droit de livrer, 200 tirages',b)
v('moule',T(10,10)==50 and T(10,5)==37.5 and 25-12.5==12.5 and 100-70==30 and 70-50==20)
v('deux',pr([100-25,100-50*25*75/(50*100)*1],[75,81.25]) and pr(100-1600/100,84) and 80/4+20/4==25)
v('ailleurs',T(10,7)==45.5 and 28+21-24.5==24.5 and 70-49==21 and T(10,8)==48 and pr(T(10,6.84)/50,.9,.001))
v('vitrine',.5*6*3==9 and 9-4.5==4.5 and 4**2/2==8 and pr(1.6**2/2,1.28))
v('livrer',50+50-12.5==87.5 and 50-12.5==37.5 and 150-50==100)
y=np.linspace(0,1,100001); my=lambda f:y[np.argmax(f-20*y*y)]; g=lambda z:20*z-20*z*z
v('chance',pr([my(20*y),my(10*y),my(30*y)],[.5,.25,.75],1e-4) and [g(.5),g(.25),g(.75)]==[5,3.75,3.75])
v('rien',pr([T(10,5),T(10,2.5),T(10,1)],[37.5,21.875,9.5]))
ac=lambda P:mx(np.minimum(P-50,25+5*X)); v('acheter',pr([ac(90),ac(80),ac(110),ac(100)],[3,1,5,5],2e-4) and 60-24.5==35.5)
v('soin des deux',pr([mx((4*q+5*(1-q))*X) for q in (0,1)],[5,4]) and pr(mx(7*X),7) and T(10,7)==45.5)
v('expert',T(10,6)==42 and T(10,4)==32)
v('autre mouleur',12.5-10==2.5 and 12.5-15<0)
v('bail',pr([T(10,7.5),T(10,9.5),T(10,2.5)],[46.875,49.875,21.875]))
v('trop',6*6-18==18 and 60-50==10 and 25-12.5==12.5 and 50-50==0)
v('duree',pr([1-20/100,1-20/25,1-40/100,1-40/400],[.8,.2,.6,.9]) and pr(.6*1.4*50-24,18))
v('oliviers',T(20,8)==128 and 64-32==32 and .6*160==96 and pr(T(20,14),182) and 112+84-98==98 and .6*280==168 and 98-32==66 and pr(.8*1.2*200-64,128) and 182-32==150 and 200-32==168 and 128-32==96 and pr(200*.3**2,18) and .3*20==6)
v('divers',T(6,3)==13.5 and 4/50==.08 and 300-70==230 and pr(1-.1**.5,.684,.001))
print(ok,'bons,',ko,'ecart')
