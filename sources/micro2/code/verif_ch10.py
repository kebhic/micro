"""Vérifie les nombres du chapitre 10 de Microéconomie 2 (exemples et exercices)."""
import numpy as np
from scipy.optimize import minimize_scalar
n = 0
def ok(a, b, tol=6e-3):
    global n; n += 1
    assert np.allclose(a, b, atol=tol, rtol=0), (n, a, b)
def mx(g, a, b): r = minimize_scalar(lambda x: -g(x), bounds=(a, b), method='bounded', options={'xatol': 1e-10}); return r.x, -r.fun
S = np.sqrt; f = lambda L: 2*S(L); fp = lambda L: 1/S(L)
ok(mx(lambda L: f(L)*(12-L), 0, 12), (4, 32)); ok((8/4, 1/fp(4)), (2, 2)); ok((11/2, 1/fp(1), 2*11), (5.5, 1, 22)); ok((3/6, 1/fp(9), 18), (.5, 3, 18))
ok(mx(lambda y: 10*y-y*y/2, 0, 30)[0], 10); ok(mx(lambda y: 10*y-y*y/2-4*y, 0, 30), (6, 18)); ok(100-50-40, 10)
a = np.array([[.6, .2, .2], [.4, .4, .2], [.4, .2, .4]]); Om = np.array([100, 50, 25])
def tr(m): v = a.T@m; return v/Om, m-v
p, T = tr(np.ones(3)); ok(p, (.014, .016, .032), 1e-6); ok(T, (-.4, .2, .2)); ok(p/p[0], (1, 1.14, 2.29)); p, T = tr(np.array([1, 1, 2])); ok(p, (.018, .02, .048), 1e-6); ok(T, (-.8, 0, .8))
T = np.array([-100, 50, 50])/3; m = np.ones(3)*200/3
for _ in range(500): m = a.T@m+T
ok(m, (58.3, 70.8, 70.8), .05)
uA = lambda x, y: 2*x+y; uB = lambda x, y: x+2*y
ok((uA(1, 0), uB(5, 0), uA(0, 5), uB(0, 1)), (2, 5, 5, 2)); ok((uA(0, 3), uB(0, 3), uA(3, 0), uB(3, 0)), (3, 6, 6, 3))
ok((9**.75*3**.25, 3**.75*9**.25), (6.84, 3.95)); ok(9**3*3, 2187); ok(6**4, 1296); ok((20**(2/3)*10**(1/3), 10**(2/3)*20**(1/3)), (15.9, 12.6), .05)
ok((100-50, 400-200), (50, 200)); ok(mx(lambda x: S(x)+2*S(100-x), 0, 100)[0], 20, .01); ok(mx(lambda x: min(S(x), 2*S(100-x)), 0, 100)[0], 80, .01)
for x, r in ((20, (4.5, 17.9, 22.4)), (80, (8.9, 8.9, 17.9)), (50, (7.1, 14.1, 21.2))): u = S(x), 2*S(100-x); ok((*u, sum(u)), r, .051)
at = lambda y, e: 1-(np.exp(np.mean(np.log(y))) if e == 1 else np.mean(np.array(y, float)**(1-e))**(1/(1-e)))/np.mean(y)
ok((at([10, 40], 1), at([10, 40], 2), at([4, 16], 1), at([4, 16], 2)), (.2, .36, .2, .36), 1e-9)
def V(t, w=np.array([10, 20.])): L = (1-t)*w; return (1-t)*w*L-L*L/2+t*np.mean(w*L)
for t, r in ((0, (50, 200)), (.2, (72, 168)), (.375, (78.1, 136.7)), (.6, (68, 92))): ok(V(t), r, .051); ok(sum(V(t)), 250-250*t*t)
ok(mx(lambda t: V(t)[0], 0, 1)[0], .375); ok(mx(lambda t: V(t).sum(), 0, 1)[0], 0); ok((V(1e-6)-V(0))/1e-6, (150, -150), .01); ok(150/50-150/200, 2.25); ok(mx(lambda t: np.log(V(t)).sum(), 0, 1)[0], .195, 6e-4); ok(mx(lambda t: t*(1-t), 0, 1)[0], .5)
w = np.array([10, 20, 30.]); ok(np.mean(w**2), 466.67); ok(mx(lambda t: V(t, w)[1], 0, 1)[0], .125, 1e-3); ok((.8*10*8+40, .8*20*16+40, 296-128), (104, 296, 168))
ok((200+100, 112.5+225), (300, 337.5)); ok((.5*15+7.5, .5*5+5, .5*5+2.5, .5*15+5), (15, 7.5, 5, 12.5)); ok(mx(lambda x: S(x)+3*S(100-x), 0, 100)[0], 10, .01)
ok((40**-1/10**-1, 40**-2/10**-2), (.25, .0625), 1e-9)
uM = lambda x, y: S(x*y); uR = lambda x, y: x**.25*y**.75
ok((200/5, 400/5, 5*120), (40, 80, 600)); ok((uM(40, 200), uM(35, 350)), (89.4, 110.7), .05); ok((uR(80, 1200), uR(47.5, 1425)), (609.8, 608.9), .06)
g = (400*(2**.5-1), 1600*(2**.25-1)); ok(g, (165.7, 302.7), .05); ok((sum(g), 600-sum(g)), (468.4, 131.6), .06); ok(uM(565.685/20, 565.685/2), uM(40, 200)); ok(uR(1902.73/40, 1902.73*.75), uR(80, 1200), .01)
# exemples ajoutés à la relecture
ok((3+3-8, 9+9-16), (-2, 2)); ok(mx(lambda x: S(x)+S(100-x), 0, 100)[0], 50, .01); ok(mx(lambda x: S(x)+2*S(100-x), 0, 100)[0], 20, .01); ok((at([15, 35], 1), at([40, 10], 1)), (.083, .2), 6e-4)
print(n, "contrôles sans écart")
