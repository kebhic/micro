# Contrôles numériques des annexes A et B : python code/verif_annexes.py
import numpy as np
from math import exp, sqrt, log
from scipy.stats import binom
from scipy.integrate import quad
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
c("rapports", [2*2/2/(1+2), 1.5/2.5], [2/3, .6]); c("taux", [exp(-.5), 1/.55, .5/.55], [.61, 1.818, .909]); c("sacs", [sqrt(800), sqrt(1600)], [28.3, 40], .05)
c("prudence", 100-.005*6400, 68); c("tcheb", .09/(3600*.0025), .01)
h, K = .7, 5; l = sqrt((1-h)/h); rho = 2*sqrt(h*(1-h)); c("marche", h*l+(1-h)/l, rho, 1e-12)
for n in (10, 30, 60):                      # la borne de la proposition sur la marche tient
    p = binom.cdf((n+K)//2, n, h); assert p <= l**(-K)*rho**n + 1e-12
def arret(h, K):                            # loi exacte : durée et position moyennes à la sortie
    x = np.zeros(2*K+1); x[K] = 1; T = pos = 0
    for t in range(1, 4000):
        y = np.zeros_like(x); y[1:] += h*x[:-1]; y[:-1] += (1-h)*x[1:]
        T += t*(y[0]+y[-1]); pos += K*(y[-1]-y[0]); y[0] = y[-1] = 0; x = y
    return T, pos
for h, K in ((.8,3),(.6,8),(2/3,2),(.55,4)): T, pos = arret(h, K); assert abs(pos-(2*h-1)*T) < 1e-9
c("wald", [arret(.8,3)[0], arret(.6,8)[0], arret(2/3,2)[0]], [4.846, 36.99, 3.6])
f = lambda x, m, s: exp(-(x-m)**2/(2*s*s))/(s*sqrt(2*np.pi)); a, m, s = .7, 1.3, .9
c("somme sûre", -log(quad(lambda w: exp(-a*w)*f(w,m,s), -20, 20)[0])/a, m-a*s*s/2, 1e-6)
v, S, n, z = 50., 4., 2., 60.; g = lambda t: f(t,v,S)*f(z-t,0,n); D = quad(g, 20, 90)[0]; mo = quad(lambda t: t*g(t), 20, 90)[0]/D; va = quad(lambda t: (t-mo)**2*g(t), 20, 90)[0]/D
c("moyenne révisée", [mo, va], [58, 3.2], 1e-6); c("vue", [10+.5*2, 10+.25*2], [11, 10.5])
P = lambda n: binom.cdf(n*100/115-1e-9, n, .9); c("banque", [P(10), P(100), .2+10*P(10), .2+10*P(100), .2+10*P(1000)], [.264,.124,2.84,1.44,.21])
for n in (50, 100, 1000): assert P(n) <= .09/(n*(.9-100/115)**2)
print(ok, "bons,", ko, "écarts")
