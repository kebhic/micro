# Contrôles numériques du chapitre 12 : python code/verif_ch12.py
import numpy as np
from math import comb, log
from itertools import product
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
p, q = 2/3, 1/3; M = lambda n, p=2/3: sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(n//2+1, n+1)); faux = lambda p: (1-p)**2/(p*p+(1-p)**2); duree = lambda p: 2/(p*p+(1-p)**2)
c("majorite", [M(1),M(3),M(5),M(11),M(3,.6),M(3,.4),M(3,.7)], [.6667,20/27,192/243,.878,.648,.352,.784]); c("cent un", M(101), .9997, 1e-4)
for pp in (.55,.6,2/3,.8):
    for n in (1,3,5,9): m = n//2; assert abs(M(n+2,pp)-M(n,pp)-comb(n,m)*(pp*(1-pp))**(m+1)*(2*pp-1)) < 1e-12
c("journal", [1-1/(2*p), .8*p, .7*p, 1-1/1.2, 1-1/1.5], [.25,.533,.467,1/6,1/3])
c("cascade", [faux(p),duree(p),(4/9)**5,(4/9)**2,faux(.6),faux(.8),faux(.9),duree(.6),faux(.7),duree(.9)], [.2,3.6,.0173,.1975,.308,.059,.012,3.846,.155,2.439])
def foule(N, iso=0, p=2/3, premier=None):          # Bayes complet : on ne suppose pas la règle, on la calcule
    etats = {1.0: [1.0, 1.0]}; bon = []            # poids public -> chances si « + » est bon, si « - » l'est
    for i in range(N):
        a = premier if (premier and i == 0) else p; r = a/(1-a); new = {}; b = 0
        for o, (x, y) in etats.items():
            f = lambda s: s if (i < iso or abs(o*r**s-1) < 1e-9) else (1 if o*r**s > 1 else -1)
            for g in (1, -1):
                hp = sum((a if s > 0 else 1-a) for s in (1,-1) if f(s) == g); hm = sum((1-a if s > 0 else a) for s in (1,-1) if f(s) == g)
                if hp+hm == 0: continue
                if g > 0: b += x*hp
                k = round(o*hp/hm, 9); z = new.setdefault(k, [0,0]); z[0] += x*hp; z[1] += y*hm
        bon.append(b); etats = new
    return np.array(bon), etats
b, e = foule(100); c("rang", b[[0,1,2,4,8,99]], [.6667,.6667,.7407,.7737,.7948,.8]); assert (np.diff(b) > -1e-12).all(); c("poids max", [max(e), min(e)], [4,.25])
T = [foule(100,n)[0].sum() for n in range(100)]; c("isoler", [T[n] for n in (0,5,11,19,31,51)]+[100*p, 11*p+89*M(11), int(np.argmax(T))], [79.52,84.48,88.35,89.70,88.23,82.73,66.67,85.5,19], .05)
c("petite", [foule(10)[0].sum(), max(foule(10,n)[0].sum() for n in range(9)), foule(20)[0].sum(), max(foule(20,n)[0].sum() for n in range(15))], [7.53,7.59,15.52,16.0]); c("exr16", [foule(4,3)[0][3], b[3]], [20/27,20/27]); c("expert", [foule(50,premier=.8)[0][-1], 4/9*.8+4/9*.96+.64/9], [.8,64/75])
def exp3(N=60):                                    # expert en troisième, Bayes complet
    et = {1.0: (1.0,1.0)}
    for i in range(N):
        a = .8 if i == 2 else 2/3; r = a/(1-a); new = {}; b = 0
        for o, (x,y) in et.items():
            f = lambda s: s if abs(o*r**s-1) < 1e-9 else (1 if o*r**s > 1 else -1)
            for g in (1,-1):
                hp = sum((a if s > 0 else 1-a) for s in (1,-1) if f(s) == g); hm = sum((1-a if s > 0 else a) for s in (1,-1) if f(s) == g)
                if hp+hm == 0: continue
                b += x*hp*(g > 0); k = round(o*hp/hm,9); u = new.get(k,(0,0)); new[k] = (u[0]+x*hp, u[1]+y*hm)
        et = new
    return b
c("expert 3e", exp3(), 64/75); c("villages", [16/17, 4/5], [.941,.8])
c("annonces", [4/4, 4/(1.5*2), 4/(2.25*2), 8/9, 4*2/9, 4*2/4], [1,1.333,.889,.889,.889,2]); c("cout", [p-.1, p-.5, 11*.1, M(11)-p, 1/(M(11)-p)], [.567,.1667,1.1,.211,4.74], .01)
c("savants", [.95**10/3, .95**60/3, .95**20/3, .9**10/3, .9**5, .9**4], [.1996,.0154,.1195,.116,.590,.656])
g = np.random.default_rng(5)                       # savants : tirage direct des lois exactes
for eps, n in ((.05,10),(.1,5)):
    S = g.random((400000,n)) < eps; A = g.random(400000) < p; err = (~S.any(1)) & ~A; c("savants tirage", err.mean(), (1-eps)**n/3, 3e-3)
V = lambda o: 80+40*o/(1+o); c("marche", [V(1.125), V(1.5), V(2.25), V(3.375), V(4.5), V(1.5/2.25), V(1/3.375), V(2/2.25)], [101.18,104,107.69,110.86,112.73,96,89.14,98.82])
for _ in range(3000):                              # théorème 4 : A et B encadrent toujours les deux avis
    mu, pp, o = g.uniform(.01,.99), g.uniform(.51,.99), np.exp(g.uniform(-6,6)); h = mu*pp+(1-mu)/2; w = h/(1-h); r = pp/(1-pp); assert o*r > o*w > o > o/w > o/r; assert abs(h-(1+mu*(2*pp-1))/2) < 1e-12
c("hasard", [(2/3+1/6)/(1/3+1/3), (2/9)/(7/9), 5/9+2/9], [1.25,.2857,.7778]); c("reputation", 3/2, 1.5)
c("chef", [.8**4+4*.8**3*.2, 6*.64*.04, .8192+.1536*.9], [.8192,.1536,.957]); B6 = lambda j: comb(6,j)*.7**j*.3**(6-j)
c("reunion", [sum(B6(j) for j in (4,5,6)), B6(3), sum(B6(j) for j in (4,5,6))+B6(3)*.85, .85/.15, (7/3)**2, log(.85/.15)/log(7/3), B6(5)+B6(6), B6(2)+B6(3)+B6(4), B6(5)+B6(6)+.85*(B6(2)+B6(3)+B6(4))], [.744,.185,.902,5.67,5.44,2.047,.420,.569,.904])
t = 0
for s in product((1,-1), repeat=7):
    w = 1; k = v = 0
    for i, x in enumerate(s):
        a = .85 if i == 6 else .7; w *= a if x > 0 else 1-a
        if i < 6: ge = x if abs(k) < 2 else np.sign(k); k += ge*(abs(k) < 2); v += ge
        else: v += x
    t += w*(v > 0)
c("reunion dernier", t, .845); c("compl", [16/(16+4), 4/5], [.8,.8])
print(ok, "bons,", ko, "écarts")
