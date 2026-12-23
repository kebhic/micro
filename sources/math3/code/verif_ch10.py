"""Mathématiques 3, chapitre 10 : contrôle indépendant des nombres du texte."""
import numpy as np
from math import exp, log, sqrt, pi, cos
n_ok = 0
def ok(a, b, tol=1e-9):
    global n_ok
    a, b = np.ravel(np.array(a, float)), np.ravel(np.array(b, float))
    assert a.shape == b.shape and (abs(a - b) <= tol).all(), (a, b)
    n_ok += a.size
def suivre(f, x, T, h=1e-3):
    x = np.array(x, float); n = max(1, round(T/h)); h = T/n
    for _ in range(n):
        a = f(x); b = f(x+h/2*a); c = f(x+h/2*b); d = f(x+h*c)
        x = x + h/6*(a+2*b+2*c+d)
    return x
vp = lambda A: np.sort_complex(np.linalg.eigvals(np.array(A, float)))
def spectre(A, l): ok(vp(A).real, np.sort_complex(np.array(l, complex)).real, 1e-7); ok(vp(A).imag, np.sort_complex(np.array(l, complex)).imag, 1e-7)
# prix sans formule
z = lambda p: 100/p - p - p*p/10
ok([suivre(z, 5, t) for t in (.2, .25, .5, 1, 9)], [6.53, 6.73, 7.27, 7.52, 7.5488], .005)
ps = suivre(z, 5, 30); ok(ps, 7.5488, 5e-5); ok([-100/ps**2, -ps/5, -100/ps**2-1-ps/5, log(2)/4.265], [-1.755, -1.510, -4.265, .16], .004)
ok([z(5), 5+.1*z(5), z(6.25), 6.25+.1*z(6.25)], [12.5, 6.25, 5.84, 6.83], .005)
# Solow
k = lambda t: (3-2*exp(-t/20))**2
ok(20*log(2), 14, .2)
ok([round(k(10), 2), round(k(20), 2), round(k(50), 2)], [3.19, 5.13, 8.04])
ok(suivre(lambda k: .3*np.sqrt(k)-.1*k, 1, 20), k(20), 1e-6)
ok([exp(1), exp(5)], [2.7, 148], .5)
# matrices de l'exposé et des exercices
spectre([[-2, 1], [1, -2]], [-1, -3]); spectre([[-1, -2], [2, -1]], [-1+2j, -1-2j]); spectre([[0, 1], [2, 1]], [2, -1])
spectre([[-1, -1], [1, 0]], [-.5+sqrt(3)/2*1j, -.5-sqrt(3)/2*1j]); spectre([[-2, -1], [-1, -2]], [-1, -3]); spectre([[0, -1], [1, 0]], [1j, -1j])
spectre([[-3, 1], [1, -3]], [-2, -4]); spectre([[-1, 2], [2, -1]], [1, -3]); spectre([[-1, 3], [-3, -1]], [-1+3j, -1-3j]); spectre([[0, 2], [-2, 0]], [2j, -2j]); spectre([[-2, 4], [4, -2]], [2, -6])
A = np.array([[-1, 4], [0, -1.]]); P = np.array([[.5, 1], [1, 4.5]]); ok(A.T@P+P@A, -np.eye(2)); ok(np.array([1, 1])@A@[1, 1], 2)
A = np.diag([-1., -2]); P = np.diag([.5, .25]); ok(A.T@P+P@A, -np.eye(2))
ok(exp(-pi), .04, .005)
# Lyapunov : dérivées le long du mouvement, contrôlées numériquement
g = np.random.default_rng(1)
def pente(V, f, x, h=1e-5): return (V(suivre(f, x, h, h)) - V(np.array(x, float)))/h
entree = lambda x: np.array([100/x[0]-x[1], x[1]*(x[0]-10)/10])
V = lambda x: (x[0]-10)**2/20 + x[1]-10-10*log(x[1]/10)
for x in g.uniform(6, 14, (20, 2)): ok(pente(V, entree, x), -(x[0]-10)**2/x[0], 1e-3)
ok(suivre(entree, [16, 8], 60), [10, 10], 1e-6)
lv = lambda x: np.array([x[0]*(1-x[1]), x[1]*(x[0]-1)]); W = lambda x: x[0]-log(x[0])+x[1]-log(x[1])
ok(W(suivre(lv, [2, .8], 20)), W([2, .8]), 1e-8)
ok(suivre(lambda x: np.array([20-2*x[0]-x[1], 30-2*x[1]-x[0]]), [0, 0], 40), [10/3, 40/3], 1e-8); ok(60/4.5, 40/3)
# quatre biens
M = np.array([[5, 4, 3, 2], [2, 3, 4, 5], [2, 2, 2, 2], [1, 1, 1, 1]])/10; e = np.array([.4, .3, .2, .1])
q = lambda p: 10*(M@p/p-1)
for t, l in ((0, [.25]*4+[.625, 2.5]), (.01, [.283, .278, .233, .195, .709, 1.952]), (.05, [.342, .292, .195, .098, .856, .978]), (.2, [.365, .274, .183, .091, .912, .914])):
    p = suivre(q, [.25]*4, t, 1e-4) if t else np.full(4, .25); ok(list(p)+[(p/e).min(), (p/e).max()], l, .00051); ok(p@p, .25, 1e-9); ok(p@q(p), 0, 1e-9)
ok(suivre(q, [.25]*4, 5), sqrt(.25/.3)*e, 1e-6); ok(sqrt(.25/.3), .913, .0005); ok(.25/e, [.625, .8333, 1.25, 2.5], 1e-4)
# Scarf
def s(p): r = p/(p+np.roll(p, -1)); return r+np.roll(r, 1)-1
p0 = np.array([1.2, 1.05, .75]); p = suivre(s, p0, 60); ok([p@p, p.prod(), p0@p0, p0.prod()], [3.105, .945, 3.105, .945], 1e-8)
for p in g.uniform(.3, 2, (20, 3)): ok([p@s(p), (s(p)/p).sum(), s(p)[0]], [0, 0, p[2]/(p[0]+p[2])-p[1]/(p[0]+p[1])], 1e-12)
J = np.array([(s(np.ones(3)+1e-6*v)-s(np.ones(3)-1e-6*v))/2e-6 for v in np.eye(3)]).T; ok(sorted(vp(J).imag), [-sqrt(3)/4, 0, sqrt(3)/4], 1e-7); ok(8*pi/sqrt(3), 14.5, .05)
x = p0.copy()
for _ in range(600): x = x + .1*s(x)
ok([x@x, x.prod()], [3.332, .837], .0005); ok(3.332/3.105-1, .07, .005)
ok([.36/4.85, 4+.81+.04, 2*.9*.2], [.074, 4.85, .36], .0005)
# exercices
ok([log(2)/2, log(6)/2, 2*log(10), 2*log(100)], [.35, .90, 4.6, 9.2], .011); ok([.2*.8, .8*.2, .5*.5], [.16, .16, .25])
ok([max((10*v*(1-v), v) for v in np.linspace(0, 1, 101))[i] for i in (0, 1)], [2.5, .5]); ok([.04*40-2, .04*60-2, 2/.04, .04*60], [-.4, .4, 50, 2.4])
for n in (2, 3, 4, 7):
    B = -np.eye(n)/2 - np.ones((n, n))/2; ok([vp(B).real.min(), vp(B).real.max()], [-(n+1)/2, -.5], 1e-9); ok(vp(B+np.eye(n)).real.min(), -(n-1)/2, 1e-9); ok((90-(n-1)*90/(n+1))/2, 90/(n+1))
sel = lambda x: np.array([x[1], x[1]+2*x[0]]); ok(np.linalg.solve([[1, 1], [-1, 2]], [10, -9.9]), [10-1/30, 1/30]); ok(log(300)/2, 2.85, .003)
ok(suivre(sel, [10, -10], 2), [10*exp(-2), -10*exp(-2)], 1e-7); ok(250**(1/3), 6.3, .005)
ok(suivre(lambda x: np.array([x[1]-x[0]**3, -x[0]-x[1]**3]), [1, 1], 2000, .01), [0, 0], .05)
ok(1+1+1/2+1/6+1/24, 2.708, .0005)
# atelier
A = np.array([[2, 1], [1, 2.]]); fix = lambda x: np.r_[[5, 4]-A@x[2:], A@x[:2]-[100, 110]]; fre = lambda x: np.r_[8-.1*x[:2]-A@x[2:], A@x[:2]-[100, 110]]
d, c = [30.5, 40, 2, 1], np.array([30, 40, 2, 1.]); ok(fix(c), [0]*4); ok(fre(c), [0]*4)
ok(suivre(fix, d, 2*pi), d, 1e-6)
for t in (.7, 1.9, 4): x = suivre(fix, d, t); ok([(x-c)@(x-c), x[0]], [.25, 30+.25*(cos(3*t)+cos(t))], 1e-8); y = suivre(fre, d, t); ok(pente(lambda v: (v-c)@(v-c), fre, y), -.2*((y-c)[:2]@(y-c)[:2]), 1e-4)
J = np.block([[-.1*np.eye(2), -A], [A, np.zeros((2, 2))]]); ok(vp(J).real, [-.05]*4, 1e-8); ok(sorted(abs(vp(J).imag)), [.999, .999, 3, 3], .0005); ok(log(2)/.05, 14, .2); ok(14/2/pi, 2.2, .05)
print(n_ok, "nombres contrôlés, aucun écart")
