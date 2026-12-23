"""Recalcul des exercices de Mathématiques 2, à partir des énoncés.

Chaque appel v(...) donne l'exercice, le nombre recalculé, le nombre imprimé.
La tolérance est d'une unité du dernier chiffre imprimé.
"""
import numpy as np
import sympy as sp
from scipy.optimize import brentq, minimize, minimize_scalar, linprog
from scipy.integrate import quad, dblquad

n_ok, faux, vus = 0, [], set()


def v(ex, calcul, imprime):
    """Compare ; imprime est une chaîne, pour connaître ses décimales."""
    global n_ok
    vus.add(ex)
    A = np.ravel(np.array(calcul, dtype=float))
    B = str(imprime).split()
    assert len(A) == len(B), (ex, A, B)
    for a, b in zip(A, B):
        d = len(b.split(".")[1]) if "." in b else 0
        tol = 10.0**-d if d else 1e-3 * max(1, abs(float(b)))
        if abs(a - float(b)) <= tol + 1e-12:
            n_ok += 1
        else:
            faux.append((ex, a, b))


def maxi(f, x0, bornes=None, cont=()):
    r = minimize(lambda x: -f(x), x0, bounds=bornes, constraints=cont,
                 method="SLSQP", options={"ftol": 1e-14, "maxiter": 900})
    return r.x, f(r.x)


def ineq(f):
    return {"type": "ineq", "fun": f}


def egal(f):
    return {"type": "eq", "fun": f}


def d1(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def d2(f, x, h=1e-3):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h**2


def suite(f, x, n):
    L = [x]
    for _ in range(n):
        x = f(x)
        L.append(x)
    return L


# ---------- Chapitre 1
u = [(-1)**n + 1 / n for n in range(1, 20001)]
v("rs-2", [max(u), min(u)], "1.5 -1")
v("rs-4", linprog([3, 5], A_ub=[[-1, -1]], b_ub=[-10]).fun, "30")
v("rs-7", next(n for n in range(9999) if abs((2*n+1)/(n+3) - 2) <= 0.01 + 1e-15), "497")
v("rs-8", [(3e14 - 1e7) / (1e14 + 4), np.sqrt(1e14 + 1) - 1e7, (2/3)**200 + 1], "3 0 1")
S = 0
for _ in range(10):
    S = 1.04 * S + 1000
v("rs-10", [S, sum(1000 / 1.04**k for k in range(1, 900))], "12006 25000")
v("rs-12", (lambda p: [p, 20 / p])(brentq(lambda p: 20/p - p*p - 1, 2, 3)), "2.592 7.717")
v("rs-13", suite(lambda x: (x + 10/x)/2, 3, 2)[1:], "3.16667 3.162281")
v("rs-14", [sum(1/k**2 for k in range(1, 11)) + e for e in (0, .1)], "1.5498 1.6498")
K = suite(lambda k: .9*k + 50, 200, 30)
v("rs-15", K[1:4] + [next(t for t, k in enumerate(K) if k > 400)], "230 257 281.3 11")
P = suite(lambda p: (100 - 2*p)/3, 23, 20)
v("rs-16", P[1:4] + [next(t for t, p in enumerate(P) if abs(p-20) < .1)], "18 21.33 19.11 9")
v("rs-17", suite(lambda p: p + .4*(100 - 5*p), 23, 3)[1:], "17 23 17")
v("rs-17", suite(lambda p: p + .2*(100 - 5*p), 23, 1)[1], "20")
f = lambda x: (x*x + 3)/4
v("rs-18", [suite(f, 0, 200)[-1], f(3), f(4)], "1 3 4.75")
v("rs-20", suite(lambda x: 1 + 1/(1+x), 1, 5), "1 1.5 1.4 1.41667 1.41379 1.41429")
D = suite(lambda d: 1.02/1.04*d + 1, 60, 5000)
v("rs-22", [D[-1], next(t for t, d in enumerate(D) if d - 52 <= 4)], "52 36")
v("rs-22", [brentq(lambda d: 1.05/1.03*d + 1 - d, -99, 0),
            brentq(lambda s: 1.05/1.03*60 + s - 60, -9, 9)], "-51.5 -1.17")
v("rs-c2", [(1 + .1/n)**n for n in (1, 2, 12)], "1.1 1.1025 1.10471")
X = suite(lambda x: 3.2*x*(1 - x), .4, 5000)
v("rs-c4", [1 - 1/3.2, min(X[-2:]), max(X[-2:])], "0.6875 0.5130 0.7995")
v("rs-c6", next(n for n in range(99) if 100/2**(n+1) <= .01), "13")
X = suite(lambda p: np.sqrt(1000/(p+10)), 5, 40)
k = next(i for i in range(1, 40) if abs(X[i] - X[i-1]) <= 1e-8)
v("rs-c8", [k, X[k]], "14 7.54877666")

# ---------- Chapitre 2
v("fv-1", [20*60, d1(lambda p: 1200/p, 20)], "1200 -3")
v("fv-3", brentq(lambda p: 60/(1+p) - np.sqrt(p), 9, 16), "14.667")
v("fv-5", [brentq(lambda p: p**3+p-10, 0, 9),
           d1(lambda q: brentq(lambda p: p**3+p-q, 0, 9), 10)], "2 0.077")
g = np.linspace(0, 5, 50001)
v("fv-6", [max(6*g**2-g**3), max((6*g**2-g**3)[g <= 3])], "32 27")
r = minimize_scalar(lambda q: 20/q + 10 + 5*q, bounds=(.1, 9), method="bounded")
v("fv-11", [r.x, r.fun], "2 30")
v("fv-13", d1(lambda t: 3600/(60 + .6*t), 0), "-0.6")
Z = lambda p: -(p-1)*(p-2)*(p-4)
v("fv-15", [d1(lambda p: p + .1*Z(p), p) for p in (1, 2, 4)], "0.7 1.2 0.4")
v("fv-16", suite(lambda x: np.sqrt(x+6), 0, 5)[1:], "2.4495 2.9068 2.9844 2.9974 2.9996")
v("fv-19", abs(d1(lambda p: 100/p, 5, .1) + 4), "0.0016")
v("fv-21", suite(lambda p: p-(p**3+p-20)/(3*p*p+1), 3, 3)[1:], "2.642857 2.592643 2.5917044")
S = lambda p: p + p*p/10
rec = lambda t: brentq(lambda p: (p+t)*S(p) - 100, 1e-9, 20, xtol=1e-14)
v("fv-24", [rec(0), rec(1), rec(2), rec(5), rec(20)], "7.549 7.152 6.784 5.832 3.247")
v("fv-24", [t*S(rec(t)) for t in (1, 2, 5, 20)], "12.27 22.77 46.16 86.03")
v("fv-24", (rec(1e-5) - rec(0))/1e-5, "-0.411")
v("fv-c1", sorted(np.roots([1, 0, -3, 1]).real), "-1.879 0.347 1.532")
v("fv-c7", 60**(2/3), "15.33")
v("fv-c8", min(np.roots([1, 0, -2, 2]), key=lambda z: abs(z.imag)).real, "-1.7692924")

# ---------- Chapitre 3
I = lambda f, a, b: quad(f, a, b, limit=400)[0]
v("in-1", I(lambda x: x*x, 0, 1), "0.3333")
v("in-2", [I(lambda x: 3*np.sqrt(x)-4/x**2, 1, 4), I(lambda x: np.exp(2*x), 0, np.log(3)),
           I(lambda x: np.log(x)/x, 1, np.e)], "11 4 0.5")
v("in-3", I(lambda q: (120-q)/2 - (q+30)/3, 0, 60), "1500")
v("in-4", I(np.sqrt, 0, 9)/9, "2")
v("in-5", I(np.log, 1, np.e), "1")
v("in-6", [I(lambda x: x/(1+x*x), 0, 2), I(lambda x: 1/(1+np.exp(x)), 0, 1)], "0.8047 0.3799")
v("in-7", 8 + I(lambda q: 3*q*q-12*q+15, 0, 4), "36")
v("in-9", I(lambda t: 100*np.sqrt(t), 4, 9), "1266.7")
v("in-11", [brentq(lambda x: 2**x-10, 0, 9), brentq(lambda x: np.log(x)+np.log(x+3)-np.log(10), .1, 9)], "3.3219 2")
v("in-14", [maxi(lambda p: 100*p[0]*np.exp(-p[0]/10), [5])[0][0],
            1000*np.exp(-1), I(lambda s: 100*np.exp(-s/10), 10, np.inf)], "10 367.9 367.9")
v("in-15", [100*(1.005**12-1), 100*(np.exp(.06)-1)], "6.168 6.184")
v("in-17", [50*4**1.5, 100*(1.1**-1.5-1)], "400 -13.3")
v("in-18", [brentq(lambda t: 60*np.exp((.02+d)*t)-100*np.exp(.02*t), 1, 500) for d in (.01, .005)], "51.1 102.2")
v("in-20", brentq(lambda t: 100/(1+9*np.exp(-t/2))-50, 0, 20), "4.39")
v("in-21", [I(lambda x: x**-1.5, 1, np.inf), I(lambda x: 1/(x*(1+x)), 1, np.inf),
            I(lambda x: np.exp(-x*x), 1, np.inf)], "2 0.6931 0.1394")
v("in-23", I(lambda t: 100*np.exp(-.08*t), 0, np.inf), "1250")
p0 = rec(0)


def perte(t):
    pv = rec(t)
    return I(lambda p: 100/p, p0, pv+t) + I(S, pv, p0) - t*S(pv)


v("in-24", [perte(t) for t in (1, 2, 5)], "0.481 1.797 9.163")
v("in-24", [t/2*(S(p0)-S(rec(t))) for t in (1, 2, 5)], "0.490 1.862 10.037")
v("in-c1", I(lambda x: np.sqrt(x)+1/np.sqrt(x), 1, 4), "6.6667")
v("in-c2", I(lambda x: x*np.exp(x), 0, 1), "1")
v("in-c3", len(str(2**100)), "31")
v("in-c4", [np.log(2)/np.log(1+r) for r in (.02, .06, .1)], "35.0 11.9 7.3")
v("in-c5", I(lambda x: x**-.5, 0, 1), "2")

# ---------- Chapitre 4
x = np.array([-3, 4, 12])
v("tp-1", [np.linalg.norm(x, k) for k in (1, 2, np.inf)], "19 13 12")
B = [ineq(lambda x: 1200 - 30*x[0] - 60*x[1])]


def proche(a):
    x, d = maxi(lambda x: -np.hypot(x[0]-a[0], x[1]-a[1]), [1, 1], [(0, None)]*2, B)
    return list(x) + [-d]


v("tp-14", proche((10, 30)), "4 18 13.42")
v("tp-14", proche((0, 30)), "0 20 10")
q = [(q, max(400-20*q, 300-10*q)) for q in (15,)][0]
v("tp-11", q[1], "150")
x, u = maxi(lambda x: x[0]*x[1], [12, 6], [(10, None), (5, 8)], B)
v("tp-24", [*x, u], "24 8 192")
v("tp-c7", [np.hypot(2, 4), minimize_scalar(lambda t: np.hypot(t-2, 10-t/2-4)).fun], "4.47 4.47")
v("tp-c8", proche((30, 20))[:2], "24 8")

# ---------- Chapitre 5
v("cn-3", .5*np.hypot(30, 60), "33.5")
x, u = maxi(lambda x: x[0]*x[1], [6, 3], [(.1, 11.9), (.1, 5.9)], [ineq(lambda x: (12-x[0])*(6-x[1])-10)])
v("cn-11", [*x, 12-x[0], 6-x[1], u], "7.53 3.76 4.47 2.24 28.33")
v("cn-13", [1200/90, 1200/80], "13.33 15")
v("cn-16", [40/3, np.sqrt(250)], "13.33 15.81")
v("cn-21", [dblquad(lambda y, x: x+2*y, 0, 2, 0, 1)[0], dblquad(lambda y, x: x*x*y, 0, 1, 0, 2)[0]], "4 0.6667")
ec = I(lambda c: I(lambda w: abs(w-c), 0, c) + I(lambda w: abs(w-c), c, 60), 0, 40)/2400
v("cn-22", ec, "18.89")
v("cn-23", I(lambda c: I(lambda w: w-c, c, 60), 40, 41), "190.2")
v("cn-24", np.ravel(list(map(np.ravel, maxi(lambda z: 10*np.sqrt(z[0])-z[0], [9], [(0, None)])))), "25 25")
v("cn-c3", maxi(sum, [1, 1, 1], None, [ineq(lambda x: 9-x@x)])[1], "5.20")
v("cn-c6", (np.e-1)**2, "2.95")
v("cn-c8", [5.6/(1200/37+1200/53), 1200**2/4/37/53], "0.102 183.58")

# ---------- Chapitre 6
f = lambda a, b: a*a + a*b
v("df-2", [4*1.02+1.97-3, f(1.02, 1.97)], "3.05 3.0498")
v("df-5", 100*(1.02**-1.5*1.05**.8-1), "0.94")
v("df-7", [np.hypot(4, 1), d1(lambda t: f(1+.6*t, 2+.8*t), 0)], "4.12 3.2")
V = lambda p, m: m*m/(4*p*60)
v("df-10", d1(lambda t: V(30+.3*t, 1200+24*t), 0), "6")
v("df-17", max(abs((50+a)*(200+b)-10000) for a in (-1, 1) for b in (-5, 5)), "455")
pi = lambda q: (60-q[0])*q[0]+(48-q[1])*q[1]-(q[0]+q[1])**2/2
x, u = maxi(pi, [1, 1])
v("df-20", [*x, u], "16.5 10.5 747")
x, u = maxi(lambda z: 16*(z[0]*z[1])**.25-z[0]-z[1], [9, 12], [(.1, 99)]*2)
v("df-21", [*x, u], "16 16 32")
A = np.array([[0, 0], [6, 0], [0, 9]])
x, u = maxi(lambda x: -((A-x)**2).sum(), [1, 1])
v("df-23", [*x, -u], "2 3 78")
b = np.polyfit([1, 2, 3, 4, 5], [2, 3, 5, 4, 6], 1)
v("df-24", [b[1], b[0], *np.linalg.eigvalsh([[10, 30], [30, 110]])], "1.3 0.9 1.69 118.31")
x, u = maxi(lambda z: z[0]*z[1]*(1-z[0]-z[1]), [.3, .3], [(.1, .5)]*2)
v("df-c3", [*x, u], "0.3333 0.3333 0.0370")

# ---------- Chapitre 7
y = lambda x: brentq(lambda y: x*x+x*y+y**3-11, 1, 3, xtol=1e-14)
v("im-2", [d1(y, 1), d2(y, 1), y(1.1)], "-0.30769 -0.1939 1.96824")
y = lambda x: brentq(lambda y: x*np.exp(y)+y-1, -1, 1, xtol=1e-14)
v("im-1", d1(y, 1), "-0.5")
y = lambda k: (10-np.sqrt(k))**2
v("im-5", [d1(y, 16), d2(y, 16)], "-1.5 0.078")
v("im-4", d1(lambda x: brentq(lambda y: y+np.log(y)-x, .1, 5, xtol=1e-14), 1), "0.5")
z = lambda x, y: brentq(lambda z: z**3+x*z-y, 0, 5, xtol=1e-14)
v("im-6", [d1(lambda x: z(x, 2), 1), d1(lambda y: z(1, y), 2), z(1.1, 2.2)], "-0.25 0.25 1.0240")
r = lambda t, s: (t+s*np.sqrt(t*t-16))/2
v("im-7", [d1(lambda t: r(t, s), 5) for s in (-1, 1)], "-0.3333 1.3333")
p = lambda t: np.sqrt(120/t)
v("im-8", [d1(p, 1.2), p(1.08)], "-4.167 10.541")
p = lambda t: brentq(lambda p: S(p/(1+t))-100/p, 1, 30, xtol=1e-14)
v("im-9", [d1(p, 0), p(.1)], "4.442 7.984")
p = lambda a: brentq(lambda p: S(p)-a/p, 1, 30, xtol=1e-13)
v("im-10", d1(p, 100, .01)*100/p(100), "0.411")
s = lambda b: maxi(lambda s: np.log(60-s[0])+b*np.log(s[0]), [25], [(1, 59)])[0][0]
v("im-11", (s(1.05)-s(.95))/.1, "15.0")
V = lambda p: maxi(lambda q: p*q[0]-q[0]**2-10, [1])[1]
v("im-12", [V(12), V(13)], "26 32.25")
i = lambda I: brentq(lambda r: 40*sum((1+r)**-k for k in (1, 2, 3))-I, 0, 1, xtol=1e-14)
v("im-13", [100*i(100), 1/d1(i, 100, .01), 100*i(102)], "9.70 -176.7 8.59")
v("im-15", np.linalg.solve([[.25, 10], [.5, -20]], [1, 0]), "2 0.05")
v("im-16", np.linalg.solve([[6, 8], [4, 3]], [0, 1]), "0.5714 -0.4286")
f = lambda K, L: (np.sqrt(K)+np.sqrt(L))**2
v("im-19", [f(16, 36), d1(lambda k: f(k, 36), 16), d1(lambda l: f(16, l), 36)], "100 2.5 1.6667")
P = lambda a, t: brentq(lambda p: S(p-t)-a/p, max(t, .5), 40, xtol=1e-14)
v("im-24", [d1(lambda a: P(a, 0), 100, .01), d1(lambda t: P(100, t), 0), P(110, 1)], "0.03106 0.58850 8.4543")
v("im-24", brentq(lambda a: P(a, 1)-p0, 50, 100), "81.8")
v("im-c1", -(4/2-np.log(4))/(np.log(2)-2/4), "-3.18")
v("im-c2", d2(lambda x: np.sqrt(25-x*x), 3), "-0.391")
v("im-c7", 100*d1(lambda k: (np.sqrt(k)+8)**2/4, 100)*100/81, "55.6")
v("im-c8", p(200), "10")

# ---------- Chapitre 8
x, u = maxi(lambda q: (100-q[0])*q[0]+(60-q[1])*q[1]-(q[0]+q[1])**2/2, [1, 1])
v("cc-8", [*x, u], "30 10 1800")
x, u = maxi(lambda z: np.log(z[0])+2*np.log(z[1])+np.log(z[2])-sum(z), [2, 1, 2], [(.1, 9)]*3)
v("cc-9", [*x, u], "1 2 1 -2.61")
M = np.array([[2, 1], [1, 2]])
x, u = maxi(lambda x: x@[5, 4]-x@M@x/2, [0, 0])
v("cc-10", [*x, u], "2 1 7")
x, u = maxi(lambda t: 14*np.log(t[0])+6*np.log(1-t[0]), [.5], [(.01, .99)])
v("cc-11", [*x, u], "0.7 -12.22")
x, u = maxi(lambda q: 10*np.sqrt(q[0])/(q[0]+4), [2], [(.1, 50)])
v("cc-16", [*x, u], "4 2.5")
V = lambda p: max(0, 2*p-5, 4*p-20, 5*p-40)
v("cc-20", [brentq(lambda p, a=a, b=b: a[0]*p-a[1]-b[0]*p+b[1], 0, 50) for a, b in
            (((2, 5), (0, 0)), ((4, 20), (2, 5)), ((5, 40), (4, 20)))], "2.5 7.5 20")
v("cc-21", np.dot([2, 1], np.array([6, -15])-[5, -8]), "-5")
v("cc-22", [linprog([p, 60], A_ub=[[-1, -2]], b_ub=[-40]).fun for p in (30, 40)], "1200 1200")
E = lambda p: -maxi(lambda x: -p*x[0]-60*x[1], [15, 15], [(1, 99)]*2, [ineq(lambda x: x[0]*x[1]-200)])[1]
v("cc-23", [(E(31)-E(29))/2, E(31)+E(29)-2*E(30)], "20.0 -0.33")
K = sp.symbols("K", positive=True)
r = sp.solve(sp.Rational(3, 4)*K**sp.Rational(1, 2)-1, K)[0]
v("cc-24", [r, r**1.5-2*r], "1.7778 -1.19")
x, u = maxi(lambda z: -z[0]**2-z[1]**2+z[0]*z[1]+3*z[0], [0, 0])
v("cc-c3", [*x, u], "2 1 3")

# ---------- Chapitre 9
c = [egal(lambda x: x@x-5)]
v("op-1", [maxi(lambda x: x[0]+2*x[1], [1, 1], None, c)[1], -maxi(lambda x: -x[0]-2*x[1], [-1, -1], None, c)[1]], "5 -5")
c = [egal(lambda x: 2*x[0]+2*x[1]-40)]
v("op-2", maxi(lambda x: x[0]*x[1], [5, 5], None, c)[1], "100")
C = lambda q: -maxi(lambda x: -x[0]-2*x[1]-4*x[2], [5, 5, 5], [(.1, 99)]*3,
                    [ineq(lambda x: (x[0]*x[1]*x[2])**(1/3)-q)])[1]
v("op-4", [C(4), (C(4.1)-C(3.9))/.2], "24 6.00")
x, u = maxi(lambda x: -x@x, [1, 1], None, [egal(lambda x: 3*x[0]+4*x[1]-25)])
v("op-5", [*x, np.sqrt(-u)], "3 4 5")


def var(m):
    return maxi(lambda x: -(x[0]**2+2*x[1]**2+2*x[2]**2), [.3, .3, .3], None,
                [egal(lambda x: sum(x)-1), egal(lambda x: x@[2, 4, 6]-m)])


v("op-6", [*var(4)[0], -var(4)[1], -(var(4.1)[1]-var(3.9)[1])/.2], "0.3636 0.2727 0.3636 0.545 0.18")
x, u = maxi(lambda x: -x[0]-4*x[1], [2, 2], [(.1, 50)]*2, [egal(lambda x: x[0]*x[1]-4)])
v("op-8", [*x, -u], "4 1 8.0")
x, u = maxi(lambda x: np.sqrt(x[0])+np.sqrt(x[1]), [20, 20], [(.1, 60)]*2, [ineq(lambda x: 60-x[0]-2*x[1])])
v("op-11", x, "40.0 10.0")
f = lambda x: -(x[0]-4)**2-(x[1]-1)**2
v("op-13", [*maxi(f, [0, 0], None, [ineq(lambda x: 3-sum(x))])[0], *maxi(f, [0, 0], None, [ineq(lambda x: 6-sum(x))])[0]], "3 0 4 1")
v("op-14", linprog([-3, -8, -2], A_ub=[[30, 60, 25]], b_ub=[1200]).x, "0 20 0")
f = lambda x: 10*np.sqrt(x[0])+x[1]
v("op-15", np.ravel([maxi(f, [5, 5], [(.1, None), (0, None)], [ineq(lambda x, m=m: m-sum(x))])[0] for m in (16, 40)]), "16.0 0.0 25.0 15.0")
f = lambda q: 90*q[0]-q[0]**2+50*q[1]-q[1]**2
W = lambda k: maxi(f, [1, 1], [(0, k)]*2)
v("op-16", [*W(40)[0], (W(40.01)[1]-W(39.99)[1])/.02], "40 25 10")
W = lambda a, b: maxi(lambda x: x[0]*x[1], [5, 5], [(0, None)]*2,
                      [ineq(lambda x: a-x[0]-2*x[1]), ineq(lambda x: b-2*x[0]-x[1])])
v("op-17", [*W(42, 42)[0], (W(42.1, 42)[1]-W(41.9, 42)[1])/.2], "14 14 4.667")
C = lambda q: -maxi(lambda x: -x[0]-x[1], [9, 9], [(.1, 999)]*2, [ineq(lambda x: (x[0]*x[1])**.25-q)])[1]
v("op-19", [C(4), (C(4.1)-C(3.9))/.2], "32.00 16.0")
v("op-20", -d1(lambda p: 300*(1/p+1/20), 10)/(1/10+1/20), "20")
v("op-21", d1(lambda p: 45*p*20/(p+20), 10), "20")
U = lambda p, m: maxi(lambda x: x[0]*x[1], [5, 5], [(0, None)]*2, [ineq(lambda x: m-p*x[0]-60*x[1])])[1]
v("op-23", [U(40, 1200), U(30, 1050)], "150.0 153.1")


def menage(y1, r, b):
    return maxi(lambda c: np.log(c[0])+np.log(c[1]), [50, 50], [(1, y1+b), (1, None)],
                [ineq(lambda c: y1+220/(1+r)-c[0]-c[1]/(1+r))])


v("op-24", [*menage(100, .1, 999)[0], *menage(100, .1, 20)[0]], "150.0 165.0 120.0 198.0")
v("op-24", menage(100, .11, 999)[1]-menage(100, .1, 999)[1], "-0.00300")
x, u = maxi(lambda x: -9*x[0]-4*x[1], [5, 5], [(.1, 99)]*2, [ineq(lambda x: np.sqrt(x[0]*x[1])-5)])
v("op-c2", [*x, -u], "3.33 7.50 60.0")

# ---------- Chapitre 10
e = minimize_scalar(lambda t: t-np.sqrt(t), bounds=(0, 1), method="bounded")
v("em-4", [e.x, -e.fun, I(lambda t: np.sqrt(t)-t, 0, 1)], "0.25 0.25 0.1667")
k = np.sin(1)
pf = brentq(lambda t: np.cos(t)-t, 0, 1)
v("em-10", [next(n for n in range(99) if k**n/(1-k) <= .001), pf, np.sin(pf),
            next(n for n, t in enumerate(suite(np.cos, 0, 60)) if abs(t-pf) <= .001)], "51 0.7391 0.67 16")
v("em-12", 500-suite(lambda y: .8*y+100, 0, 10)[-1], "53.7")
T = lambda p: np.array([5+np.sqrt(p[1]+20), np.sqrt(p[0]+15)])
X = suite(T, np.zeros(2), 60)
v("em-13", [*X[3], *X[-1]], "9.995 4.989 10 5")
v("em-14", np.linalg.solve(np.eye(2)-[[0, 2], [.1, 0]], [1, 1]), "3.75 1.375")
k = np.sqrt(1100)/(2*15**1.5)
e = p0*(np.sqrt(1.1)-1)
v("em-15", [k, e, e/(1-k), p(110)-p0], "0.2854 0.3684 0.516 0.301")
v("em-17", np.linalg.solve([[20, -2], [-4, 40]], [0, 1]), "0.0025 0.0253")
v("em-18", sorted(np.roots([1, -4.1, 3])), "0.953 3.147")


def bellman(gain, suiv, b):
    V = np.zeros(len(gain))
    for _ in range(3000):
        V = (np.array(gain)+b*V[np.array(suiv)]).max(axis=1)
    return V


sv = [[1, 1], [2, 1], [2, 1]]
v("em-21", bellman([[100, 20], [70, 20], [30, 20]], sv, .2), "115.5 77.5 37.5")
seuil = brentq(lambda c: bellman([[100, 100-c], [70, 100-c], [30, 100-c]], sv, .9)[2]-300-1e-7, 90, 120)
v("em-22", seuil, "106")
V = [0]
for w in (1, 2, 3):
    V.append(max(np.sqrt(c)+.9*V[w-c] for c in range(1, w+1)))
v("em-23", V, "0 1 1.9 2.71")
v("em-24", np.linalg.solve([[2, 1], [1, 2]], [84, 90]), "26 32")
v("em-24", next(n for n in range(99) if .5**n/.5*45 <= .1), "10")
v("em-24", np.linalg.norm(np.eye(3)*.75-.25, 2), "0.75")
v("em-c3", np.linalg.solve(np.eye(2)-[[.2, .3], [.4, .1]], [60, 60]), "120 120")
v("em-c6", [next(n for n in range(99) if b**n <= .1) for b in (.5, .95)], "4 45")

# ---------- Chapitre 11
v("co-3", [-linprog([-3, -2], A_ub=[[a, 20]], b_ub=[600]).fun for a in (25, 30, 40)], "72 60 60")
g = np.linspace(0, 60, 600001)
v("co-5", brentq(lambda p: max(p*g[1:]-50-g[1:]**2/2), 1, 30), "10")
v("co-12", 1200/1260*np.array([20, 40]), "19.05 38.10")
v("co-13", [-linprog([-1, -1], A_ub=[[a, 1]], b_ub=[(a+1)/2], bounds=[(0, 2), (0, None)]).fun for a in (.2, 1/3, .8)],
  "2.2 2.0 1.125")
x, u = maxi(lambda x: x[0]*x[1], [5, 5], [(0, 12), (0, None)], [ineq(lambda x: 1200-30*x[0]-15*x[1])])
v("co-14", x, "12 56")
v("co-17", max(8*np.sqrt(g)-g), "16")
v("co-19", brentq(lambda q: max((90-q-g)*g)-400, 0, 80), "50")
t = np.linspace(0, 1, 100001)
v("co-21", [t[np.argmax(t*(1-t)**a)] for a in (1, 3)], "0.5 0.25")
x = np.linspace(0, 1, 400001)
A = brentq(lambda A: max(np.sqrt(x)+.5*A*np.sqrt(1-x))-A, .5, 5)
v("co-22", [A, x[np.argmax(np.sqrt(x)+.5*A*np.sqrt(1-x))]], "1.155 0.75")
h = lambda A: np.sqrt(x)+.9*A*np.sqrt(1.1*(1-x))
A = brentq(lambda A: max(h(A))-A, .5, 9)
v("co-23", [A, x[np.argmax(h(A))]], "3.029 0.109")
v("co-c4", brentq(lambda p: max(p*g[1:]-36-g[1:]**2), 1, 30), "12")

# ---------- Chapitre 12
v("pf-2", sorted(np.roots([-1.6, 2.4, -1, .1]).real), "0.146 0.5 0.854")
from itertools import product
nb = []
for a, b, c in product((1, 2), (2, 3), (1, 3)):     # milieux 12, 23, 13
    nb.append(sum({*q} == {1, 2, 3} for q in ((1, a, c), (2, a, b), (3, b, c), (a, b, c))))
v("pf-6", [len(nb), min(nb), max(nb)], "8 1 1")
v("pf-8", np.ravel(suite(lambda z: np.array([(1+z[1]**2)/2, z[0]**2/2]), np.array([.5, .1]), 80)[-1]), "0.508 0.129")
v("pf-15", [40/(40+60), 10/50], "0.4 0.2")
v("pf-16", np.linalg.solve([[3, 1], [1, 3]], [100, 100]), "25 25")
v("pf-17", [max((90-q-g)*g)-1000 for q in (30, 0, 45)], "-100 1025 -493.75")
R = lambda p: np.array(p)/(np.array(p)+np.roll(p, -1))
z = lambda p: R(p)+np.roll(R(p), 1)-1
q = np.array([.4, .35, .25])
w = q+.1*z(q)
v("pf-24", [*z(q), sum(w), *w/sum(w)], "-0.082 0.117 -0.032 1.0003 0.392 0.362 0.247")
Q = np.array([[.6, .2, .2], [.2, .5, .3], [.7, .25, .05]])


def prix(M, dotation):
    """Prix de somme 1 : la valeur de chaque bien égale sa demande."""
    e = np.vstack([M.T-np.eye(3), np.ones(3)])
    w = np.linalg.lstsq(e, [0, 0, 0, 1], rcond=None)[0]/dotation
    return w/sum(w)


v("pf-20", [*prix(Q, [10, 10, 10]), *prix(Q, [10, 10, 20])], "0.5 0.3 0.2 0.5556 0.3333 0.1111")
v("pf-c7", prix(np.eye(3)/4+.25, [1, 1, 1]), "0.3333 0.3333 0.3333")
v("pf-c3", brentq(lambda x: 1/(1+x)-x, 0, 1), "0.618")
v("pf-c6", [30/120, 12/60], "0.25 0.2")

print(n_ok, "nombres retrouvés,", len(vus), "exercices ;", len(faux), "écart(s)")
for e in faux:
    print("  ", e)
