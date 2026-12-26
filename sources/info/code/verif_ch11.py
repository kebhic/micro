# Contrôles numériques du chapitre 11 : python code/verif_ch11.py
import numpy as np
from math import sqrt, exp, log
from scipy.optimize import brentq, minimize
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
D = lambda p: np.array([35-p/2, 40-p/2, 45-p]); B = lambda x: 70*x[0]-x[0]**2+80*x[1]-x[1]**2+45*x[2]-x[2]**2/2
c("etain", [*D(30), *D(40)], [20,25,15,15,20,5]); best = minimize(lambda y: -B([y[0],y[1],40-y[0]-y[1]]), [10,10]); c("optimum", [-best.fun, *best.x], [2237.5,15,20], .01)
c("prorata", [B(D(30)*2/3), B(D(40))-B(D(30)*2/3)], [2211.11,26.39])
sel = lambda m, v: m*v+(1-m)*100; g = lambda q, v, p: q*(v-p)-q*q/2
c("naif", [sel(.5,120), sel(.5,80), g(10,120,110), g(-10,120,110)], [110,90,50,-150])
c("criquets", [(110+110)/2,(110+90)/2,(90+90)/2], [110,100,90])
def AB(mu, pi=.5, lo=80, hi=120, b=.5):          # Bayes, client par client
    h, l = mu+(1-mu)*b, (1-mu)*b; f = lambda x, y: lo+(hi-lo)*pi*x/(pi*x+(1-pi)*y); return f(h,l), f(1-h,1-l)
c("prix", [*AB(.6),*AB(0),*AB(.9),*AB(1-1e-12),*AB(.3),*AB(.75),*AB(.4),*AB(.6,b=.75),*AB(.5,.75)], [112,88,100,100,118,82,120,80,106,94,115,85,108,92,110,85,116,100])
rg = np.random.default_rng(1)
for _ in range(2000):                            # formules de l'écart, martingale, gains nuls
    m, p = rg.uniform(.01,.99,2); A, Bd = AB(m,p); a1 = 80+40*p*(1+m)/(p*(1+m)+(1-p)*(1-m)); b1 = 80+40*p*(1-m)/(p*(1-m)+(1-p)*(1+m)); assert abs(A-a1)+abs(Bd-b1) < 1e-9
    pa = p*(1+m)/2+(1-p)*(1-m)/2; assert abs(pa*A+(1-pa)*Bd-(80+40*p)) < 1e-9
    gi = p*(120-A)+(1-p)*(Bd-80); E = 80+40*p; gp = .5*(E-A)+.5*(Bd-E); assert abs(m*gi+(1-m)*gp) < 1e-9
    if p > .02: assert abs(gi - 80*p*(1-p)*(1-m)/(1-m*m*(2*p-1)**2)) < 1e-9
n = lambda c_, N, H=20: (1-c_/H, N*(H-c_)/c_, N*(H-c_)); c("part", [*n(8,100),*n(8,1000)[:2],*n(5,40),n(12,1)[0],n(4,30)[1],*n(10,60,40)], [.6,150,1200,.6,1500,.75,120,600,.4,120,.75,180,1800])
P = lambda k, r: r**k/(1+r**k); c("ordres", [80+40*P(k,4) for k in (1,2,3,4)]+[P(1,4),P(2,4),P(3,4)], [112,117.647,119.385,119.844,.8,.9412,.9846])
c("clients", [3*(2*P(3,4)-1), 3*(2*P(3,4)-1)/.6, 8*(2*P(8,1.5)-1)/.2, 1.5**8, P(7,1.5), P(8,1.5)], [2.908,4.846,36.99,25.63,.9447,.9624])
I = lambda l, a=1, sx=1: log(1+1-l*l/(l*l+a*a*sx))/(2*a); f = lambda c_, a=1: 1-(exp(2*a*c_)-1); L = lambda c_, a=1, sx=1: a*sqrt(sx)*sqrt(f(c_,a)/(1-f(c_,a)))
c("normale", [I(0),I(1),f(.25),L(.25),L(.25,sx=.5),I(L(.25)),I(L(.25,sx=.5),1,.5),f(.3),L(.3),f(.1,2),L(.1,2),I(1,2),1/5], [.347,.203,.351,.736,.520,.25,.25,.178,.465,.508,2.033,.147,.2], 2e-3)
l = L(.25); ph = f(.25); V = 2-ph; z = 11-.5/l; E = 10+ph*(z-10); w = (1-l)/V; p = (l*z+w*E)/(l+w); c("journee", [z,E,V,w,p,11-p,(E-p)/V,l*(11-p)+(1-l)*(E-p)/V], [10.32,10.113,1.649,.160,10.283,.717,-.103,.5])
def dec(mu, G, Lo): f0 = (G-Lo)/2; h = (1+mu)/2; return .5*max(0,h*G-(1-h)*Lo)+.5*max(0,(1-h)*G-h*Lo)-f0
c("moulin", [dec(.6,50,30),dec(1,50,30),dec(.25,50,30),dec(.2,50,30),dec(.6,40,20),dec(.75,90,60),.8*50-.2*30,.2*50-.8*30], [7,15,0,0,4,20.625,34,-14])
for _ in range(2000):
    m = rg.uniform(); Lo = rg.uniform(1,50); G = Lo+rg.uniform(.1,60); assert abs(dec(m,G,Lo)-max(0,((1+m)*Lo-(1-m)*G)/4)) < 1e-9
c("trop", [7-12, 70-12, 1800/20.625], [-5,58,87.27])
# silence : recherche de tous les équilibres, en essayant tous les regroupements des quatre situations
def equilibres(h, m=.5):
    S = [(120,h),(120,-h),(80,h),(80,-h)]; out = []
    def parts(xs):
        if not xs: yield []; return
        for q in parts(xs[1:]):
            yield [[xs[0]]]+q
            for i in range(len(q)): yield q[:i]+[[xs[0]]+q[i]]+q[i+1:]
    for q in parts(S):
        prix = {}; bon = True; vus = []
        for bloc in q:
            Eb = np.mean([v for v,_ in bloc]); ps = [m*v+(1-m)*Eb+x for v,x in bloc]
            if max(ps)-min(ps) > 1e-9: bon = False; break
            vus.append(ps[0]); prix.update({s: ps[0] for s in bloc})
        if bon and len({round(a,9) for a in vus}) == len(q): out.append([prix[s] for s in S])
    return out
c("silence", [len(equilibres(h)) for h in (3,10,20,33)], [1,2,0,1]); e = sorted(equilibres(10)); c("silence10", e[0]+e[1], [130,100,100,70,130,110,90,70]); c("silence quart", [len(equilibres(5,.25)), min(len(equilibres(4,.25)),len(equilibres(6,.25)))], [2,1])
c("e1", [80-1.5*20, 80-1.5*30, 95-1.5*30], [50,35,50]); b2 = lambda x, y: 50*x-x*x/2+60*y-y*y; c("e2", b2(20,15)-b2(22.5,12.5), 9.375)
c("e4-5", [sel(.25,120),sel(.25,80),g(15,120,105),g(-5,120,105)], [105,95,112.5,-87.5]); c("e8-9", [.5*30**2,.25*.5*30**2+.75*.5*10**2,.5*100], [450,150,50])
c("e20", 10-2*.5, 9); c("e23", [60+50-20,40+50+20], [90,110]); mu = brentq(lambda m: 30*(1-m)/(1-m*m/4)-10, 0, .99); c("e24", [mu, 60*mu/(1-mu), 600*mu/(1-mu), *AB(.75,lo=200,hi=280), 200+80*P(2,7), .5*40**2], [.7085,145.8,1458.3,270,210,278.4,800], .05)
A, Bd = AB(mu,.75,200,280); c("e24 radio", [.75*(280-A)+.25*(Bd-200), 60*(.5*(A-260)+.5*(260-Bd))], [10,1458.3], .05); c("compl", [50-2*15, 80+40*P(3,3)], [20,118.57])
print(ok, "bons,", ko, "écarts")
