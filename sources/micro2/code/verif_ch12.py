"""Vérifie les nombres du chapitre 12 de Microéconomie 2 (exemples et exercices)."""
import numpy as np
from scipy.optimize import minimize_scalar
n = 0
def ok(a, b, tol=6e-3):
    global n; n += 1
    assert np.allclose(a, b, atol=tol, rtol=0), (n, a, b)
def mx(g, a, b): r = minimize_scalar(lambda x: -g(x), bounds=(a, b), method='bounded', options={'xatol': 1e-10}); return r.x, -r.fun
def nash(c, a=120):
    q = np.full(len(c), 5.)
    for _ in range(3000):
        for i in range(len(c)): q[i] = max((a-c[i]-(q.sum()-q[i]))/2, 0)
    p = a-q.sum(); return p, q, (p-np.array(c))*q
# Cournot
for k, p, q, pi, tot in ((1, 75, 45, 2025, 2025), (2, 60, 30, 900, 1800), (3, 52.5, 22.5, 506, 1519), (8, 40, 10, 100, 800), (17, 35, 5, 25, 425), (9, 39, 9, 81, 729)): r = nash([30]*k); ok((r[0], r[1][0], r[2][0], r[2].sum()), (p, q, pi, tot), .51)
r = nash([30, 45]); ok(r[0], 65); ok(r[1], (35, 20)); ok(r[2], (1225, 400)); ok(nash([30, 75.01])[1][1], 0); s = r[1]/55; H = (s**2).sum(); ok((H, 1/H), (.54, 1.86)); ok(s*55/65, (7/13, 4/13)); ok((r[0]-np.array([30, 45]))/65, (7/13, 4/13))
ok(np.array([45, 22.5, 33.75, 28.125])[1:], [(90-x)/2 for x in (45, 22.5, 33.75)]); ok((1/16, 39/30), (.0625, 1.3))
W = lambda k, K: 4050*(1-1/(k+1)**2)-k*K; ok([W(k, 100) for k in (3, 4, 8)], (3497, 3488, 3200), .51); ok(max(range(1, 30), key=lambda k: W(k, 100)), 3); ok(3*(506.25-100), 1219, .51); ok((8100/81), 100)
ok([W(k, 225) for k in (1, 2, 3)], (2812.5, 3150, 3122), .51); ok(max(range(1, 30), key=lambda k: W(k, 225)), 2); ok(8100/36, 225)
for c, a, k, p in ((10, 100, 1, 55), (10, 100, 2, 40), (10, 100, 5, 25)): ok(nash([c]*k, a)[0], p)
r = nash([20, 40]); ok((r[0], *r[1], *r[2]), (60, 40, 20, 1600, 400)); r = nash([10, 20, 60]); ok((r[0], *r[1]), (50, 40, 30, 0)); ok(nash([45, 45])[0], 70); ok((.25+.09+.04)/2, .19); ok(nash([30]*29)[0], 33)
c = (150-3*1012.5**.5)/2; ok(c, 27.27); r = nash([c, 30]); ok(r[2][0], 1012.5, .01); ok(1-c/30, .09); ok((506.25*3, 22.5**2/2, 45**2/2), (1518.75, 253.1, 1012.5), .1); r = nash([30]*100); ok((r[0], r[2][0]), (30.9, .79), .02); ok(15/2**8 < .1 < 15/2**7, True)
# Bertrand et capacités
ok(mx(lambda p: (p-30)*(120-p), 30, 120), (75, 2025)); ok((40-30)*80, 800); ok(mx(lambda p: (p-30)*(120-p)/2, 30, 75)[1], 1012.5)
rec = lambda p, k, l: p*max(min(k, 120-l-p), 0)
ok(mx(lambda p: rec(p, 30, 30), 60, 90), (60, 1800), .01); ok(mx(lambda p: rec(p, 50, 50), 20, 70), (35, 1225)); ok(rec(20, 50, 50), 1000); ok((rec(60, 20, 40), rec(60, 40, 20)), (1200, 2400)); ok((rec(30, 50, 40), rec(40, 50, 40)), (1500, 1600)); r = nash([60, 60]); ok((r[0], r[1][0], r[2][0]), (80, 20, 400))
# produits différents
def eqp(al, be, ga, c):
    p = 0.
    for _ in range(400): p = (al+be*c+ga*p)/(2*be)
    return p, (p-c)*(al-(be-ga)*p)
ok(eqp(42, 1, .5, 0), (28, 784)); ok(mx(lambda p: p*(42-p/2), 0, 84), (42, 882)); ok(eqp(60, 2, 1, 0), (20, 800)); ok(mx(lambda p: p*(60-p), 0, 60), (30, 900)); ok(eqp(60, 2, 1, 12)[0], 28); ok(mx(lambda p: (p-12)*(60-p), 12, 60)[0], 36); ok(eqp(42, 1, -.5, 0), (16.8, 282.24)); ok(mx(lambda p: p*(42-1.5*p), 0, 28), (14, 294))
def rue(t, c1, c2):
    p1 = p2 = 0.
    for _ in range(200): p1, p2 = (t+c1+p2)/2, (t+c2+p1)/2
    x = .5+(p2-p1)/(2*t); return p1, p2, 100*x, (p1-c1)*100*x, (p2-c2)*100*(1-x)
ok(rue(10, 30, 30), (40, 40, 50, 500, 500)); ok(rue(20, 30, 36), (52, 54, 55, 1210, 810)); ok(rue(20, 30, 30), (50, 50, 50, 1000, 1000))
# meneur, entente
ok(mx(lambda q: (90-q-(90-q)/2)*q, 0, 90), (45, 1012.5)); ok((120-67.5, 22.5**2), (52.5, 506.25)); ok(mx(lambda q: (90-22.5-q)*q, 0, 67), (33.75, 1139.06)); ok(mx(lambda p: p*(42-p+(21+p/4)/2), 0, 60), (30, 787.5)); ok((21+7.5, 28.5*(42-28.5+15), 42-30+14.25), (28.5, 812.25, 26.25)); ok(mx(lambda q: (90-q)/3*q, 0, 90), (45, 675))
ok((37.5*30, 37.5*22.5), (1125, 843.75))
def seuil(k): E, T, C = 2025/k, (45*(k+1)/(2*k))**2, 8100/(k+1)**2; return (T-E)/(T-C)
ok((seuil(2), seuil(3)), (9/17, 4/7), 1e-9); ok(seuil(2)**.5, .73); ok(17/9-1, 8/9); N = next(k for k in range(2, 999) if seuil(k) > .9); print("seuil > 0,9 à partir de", N)
# ARPCE
s = np.array([23477942, 17758639, 14704505]); ok(s.sum(), 55941086); s = s/s.sum(); ok(s, (.420, .317, .263), 6e-4); ok(((s**2).sum(), 1/(s**2).sum()), (.346, 2.89), 2e-3); ok(.25+3/36, 1/3)
# bus
r = nash([40, 40], 100); ok((r[0], r[1][0], r[2][0]), (60, 20, 400)); ok(mx(lambda q: (60-q)*q, 0, 60), (30, 900)); ok(mx(lambda q: (60-q)/2*q, 0, 60), (30, 450)); ok(15*15, 225)
g = lambda k: (min(50, 100-25-k)-40)*k; ok(mx(g, 0, 35), (25, 250), .01); ok([60*q-q*q/2 for q in (40, 50, 60)], (1600, 1750, 1800))
print(n, "contrôles sans écart")
