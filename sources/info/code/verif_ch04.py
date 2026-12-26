# Contrôles numériques du chapitre 4 : python code/verif_ch04.py
import numpy as np
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
N = 200000; T = (np.arange(N)+.5)/N*100; S = 100*np.sqrt(T/100)
def A(p, t, v): k = t <= p; return v[k].mean() if k.any() else 0.
def eq(t, v, p=400.):
    t, v = np.array(t, float), np.array(v, float)
    for _ in range(3000):
        q = A(p, t, v)
        if abs(q-p) < 1e-10: break
        p = q
    return p
def bil(t, v): p = eq(t, v); k = t <= p; return [p, k.mean(), ((v-t)*k).mean()]
c("soixante", [A(60,T,T+20), (T+20).mean(), A(80,T,T+20)], [50,70,60]); c("quarante", bil(T,T+20), [40,.4,8], .01)
c("descente", [70/2+20, 55/2+20, 47.5/2+20, 43.75/2+20], [55,47.5,43.75,41.875])
c("repartition", [eq(T,1.6*T), eq(S,1.6*S), 1.6*2/3], [0,106.67,1.0667], .01)
u = lambda m, M: m+(M-m)*T/100
c("plancher", bil(u(50,100),u(50,100)+20), [90,.8,16], .01); q3, v3 = [20,50,90], [40,80,110]
c("trois", [eq(q3,v3), eq(q3,v3,20), eq(q3,v3,90)], [60,40,60]); c("gains3", [20/3,50/3,230/3,90-230/3], [6.667,16.667,76.667,13.333])
def seuil(x, a): # le vendeur sait seulement de quel cote de x
    g = np.where(T <= x, T[T<=x].mean(), T[T>x].mean()); p = eq(g, T+a); k = g <= p+1e-6; return [p, k.mean(), a*k.mean()]
c("s60", seuil(60,20), [50,.6,12], .01); c("s40", seuil(39.99,20), [70,1,20], .02); c("s50", seuil(50,20), [45,.5,10], .01); c("s30", seuil(30,20), [70,1,20], .01); c("s80a40", seuil(79.9,40)[1], 1); c("s81a40", seuil(81,40)[1] < 1, 1)
def cat(co, a):
    b = [0]+co+[100]; return sum((M-m)/100*np.array(bil(u(m,M),u(m,M)+a)[1:]) for m, M in zip(b,b[1:]))
c("cat", [cat([],20)[0],cat([40],20)[0],cat([40,80],20)[0],cat([50],20)[0]], [.4,.8,1,.8]); c("cat10", [cat([20,40,60,80],10)[0], cat([25,50,75],10)[0] < 1, cat([50],25)[0], cat([50],24)[0] < 1], [1,1,1,1])
# deux dates, par recherche de celui qui hesite
def dates(d):
    x = max(0, 40-80*d); p1, p2 = x/2+20, x+40; t = T; g1, g2 = p1-t, d*(p2-t)
    if d < .5: un = (g1 >= g2)&(g1 >= 0); deux = ~un&(g2 >= 0)
    else: un = np.zeros(N, bool); deux = g2 >= 0; assert (g2 >= 20-t)[t <= 40].all()
    c("dates prix", [t[deux].mean()+20]+([t[un].mean()+20] if un.any() else []), [p2]+([p1] if un.any() else []), .01)
    return [x, p1, p2, (un|deux).mean(), 20*(un.mean()+d*deux.mean())]
c("d25", dates(.25), [20,30,60,.6,6], .01); c("d4", dates(.4), [8,24,48,.48,4.8], .01); c("d9", dates(.9)[3:], [.4,7.2], .01)
for d in np.linspace(.03,.99,33): c("formule", dates(d)[4], 8*(1-d) if d <= .5 else 8*d, .01)
c("e18", [40-100/3, 15-25/3, .25*(60-50), .25*30], [6.667,6.667,2.5,7.5])
# rachat, prime
def rach(x, a=20):
    r = T[T >= x]; p = eq(r, r+a); return [p, a*(T <= p).mean(), (p-(T[T<x]+a)).sum()/N, np.maximum(0,p-T).mean()-np.maximum(0,2*a-T).mean()]
c("r20", rach(20), [60,12,6,10], .01); c("r10", rach(10), [50,10,2.5,4.5], .01); c("r40", rach(40)[:3], [80,16,16], .01)
z = np.linspace(0,60,6001); w = (10*z-z*z/4)/100; c("e20", [z[w.argmax()], w.max()], [20,1]); c("prime", [bil(T,T+30)[0], bil(T,T+30)[1]*10], [60,6], .01)
# intervention : balayage de (s, b), aucune amelioration
def essai(t, v):
    t, v = np.array(t,float), np.array(v,float); p = eq(t,v); base = np.maximum(0,p-t); n = 0
    for b in np.linspace(-5,40,91):
        for s in np.linspace(0,150,301):
            k = s-t >= b; g = np.where(k,s-t,b)
            if (g >= base-1e-9).all() and (v*k).mean() >= (s*k+b*~k).mean()-1e-9 and (g > base+1e-6).any(): n += 1
    return n
h = np.random.default_rng(0)
c("theoreme", [essai(q3,v3)]+[essai(q, q+h.uniform(0,30,6)) for q in (np.sort(h.uniform(0,100,6)) for _ in range(1))], [0,0]); c("vide", essai(np.arange(0,101,10.)[1:]*1., np.arange(0,101,10.)[1:]*1.0), 0)
# assurance
X = T/100
def ass(w):
    P = 0.
    for _ in range(3000): P = 100*X[w >= P].mean()
    return [P, (w >= P).mean()]
c("ass", ass(150*X)+ass(100*X+10)+ass(200*X)+ass(100*X+20), [75,.5,90,.2,66.67,.667,80,.4], .02); c("e23", [50*(1-.25)/2, 25], [18.75,25])
# exercices
c("e1", bil(T,T+10), [20,.2,2], .01); c("e3", bil(S,S+20), [60,.36,7.2], .02); c("e4", bil(u(40,100),u(40,100)+20)[:2], [80,.6667], .01); c("e5", [bil(T,T+50)[1], bil(T,T+49)[1] < 1], [1,1], .01)
c("e6", bil(T,1.2*T+15)+[7.03/25], [37.5,.375,7.03,.281], .01); q4 = [10,30,50,70]; v4 = [25,45,65,85]; c("e7", [eq(q4,v4,85), eq(q4,v4,10)], [35,25]); c("e8", 25+20 < 50, 1); c("e9", [eq([20,50,70],[40,80,90]), 70/3], [70,23.33])
c("e24", bil(T,T+30)+[cat([50],30)[0], cat([40],30)[0], cat([60],30)[0]], [60,.6,18,1,1,1], .01)
k = np.linspace(0,30,3001); r1 = k*(60-2*k)/100; r2 = k*np.minimum(1, 4*(30-k)/100); c("e24c", [k[r1.argmax()], r1.max(), k[r2.argmax()], r2.max(), cat([50],15)[0], cat([50],25)[0]], [15,4.5,15,9,.6,1], .01)
c("c", bil(T,T+15)[:2]+bil(T,T+60)[:2]+bil(u(20,100),u(20,100)+20)[:2]+bil(S,S+30)[:2], [30,.3,110,1,60,.5,90,.81], .02)
print(ok, "contrôles bons,", ko, "écarts")
