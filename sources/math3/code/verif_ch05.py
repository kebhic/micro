"""Chapitre 5 : recalcule les nombres du livre à partir des énoncés."""
from itertools import combinations
import numpy as np
from scipy.optimize import linprog, minimize, nnls

ok = tot = 0


def v(nom, c, a, tol=6e-3):
    global ok, tot
    c, a = np.ravel(c).astype(float), np.ravel(a).astype(float)
    tot += a.size
    if c.size == a.size and (np.abs(c - a) <= tol).all():
        ok += a.size
    else:
        print("ÉCART", nom, c, a)


def maxi(f, x0, ineg, eg=()):
    c = [{'type': 'ineq', 'fun': g} for g in ineg] + [{'type': 'eq', 'fun': h} for h in eg]
    r = minimize(lambda x: -f(x), x0, constraints=c, method='SLSQP', options={'ftol': 1e-13, 'maxiter': 500})
    return r.x, -r.fun


def prix(gf, G):
    l, e = nnls(np.array(G, float).T, np.array(gf, float)); return l, e


def intervalle(gf, G, j):
    G = np.array(G, float).T; e = np.zeros(G.shape[1]); e[j] = 1
    return [s*linprog(s*e, A_eq=G, b_eq=gf).fun for s in (1, -1)]


# Pointe, et sa réécriture
v("pointe", [prix((1, 0), [(0, 1), (0, -1)])[1], prix((1, 0), [(0, 1), (0, -1), (1, 0)])[1]], [1, 0])
# Risque
x, f = maxi(lambda x: 3*x[0] + 8*x[1], [1, 1], [lambda x: 100 - x[0]**2 - 4*x[1]**2]); v("risque", [*x, f], [6, 4, 50])
f2 = maxi(lambda x: 3*x[0] + 8*x[1], [1, 1], [lambda x: 100.1 - x[0]**2 - 4*x[1]**2])[1]; v("λ risque", (f2 - f)/.1, .25)
# Sphère et plafond
S = lambda x: x[0]**2 + x[1]**2 + x[2]**2 - 26
x, f = maxi(lambda x: x @ [3, 4, 5], [2, 3, .5], [lambda x: 1 - x[2]], [S]); v("sphère", [*x, f], [3, 4, 1, 30])
v("z libre", 5*np.sqrt(26/50), 3.61)
v("sphère λ", np.linalg.solve([[6, 0], [2, 1]], [3, 5]), [.5, 4]); v("sphère 2", [-3*3 - 4*4 + 5, 5 + 1], [-20, 6])
# Trois contraintes ; atelier à 55 et 220 heures
G3 = [(1, 0), (1, 1), (1, -1)]; v("trois", intervalle((1, 0), G3, 0) + intervalle((1, 0), G3, 1), [0, 1, 0, .5])
G55 = [(2, 1), (1, 2), (-1, 0)]; v("55", intervalle((5, 4), G55, 0) + intervalle((5, 4), G55, 1), [2, 4, 0, 1])
v("220", intervalle((5, 4), [(2, 1), (1, 2), (0, -1)], 0), [0, 2])
v("E7", intervalle((2, 3), [(1, 0), (0, 1), (1, 1)], 2), [0, 2])
# Six candidats
G = np.array([[2, 1], [1, 2], [-1, 0], [0, -1.]]); b = np.array([100, 110, 0, 0.]); C = {}
for k in range(3):
    for I in combinations(range(4), k):
        A = G[list(I)].reshape(k, 2); M = np.block([[2*np.eye(2), -A.T], [A, np.zeros((k, k))]])
        if abs(np.linalg.det(M)) < 1e-9: continue
        s = np.linalg.solve(M, np.r_[0, 0, b[list(I)]]); x, l = s[:2], s[2:]
        if (G @ x <= b + 1e-9).all() and (l >= -1e-9).all(): C[I] = (*x, x @ x, *l)
v("nombre", len({tuple(np.round(c[:2], 6)) for c in C.values()}), 6)
v("cand", [*C[0,], *C[1,], *C[0, 1], *C[0, 3], *C[1, 2]], [40, 20, 2000, 40, 22, 44, 2420, 44, 30, 40, 2500, 40/3, 100/3, 50, 0, 2500, 50, 50, 0, 55, 3025, 55, 55])


# Capacité
def capa(A1, A2, c=10, B=20):
    x, f = maxi(lambda x: A1*x[0] - x[0]**2/2 + A2*x[1] - x[1]**2/2 - c*(x[0] + x[1]) - B*x[2], [30, 30, 40],
                [lambda x: x[2] - x[0], lambda x: x[2] - x[1]])
    q1, q2, K = x; return [q1, q2, K, A1 - q1, A2 - q2, (A1 - q1)*q1 + (A2 - q2)*q2, c*(q1 + q2) + B*K, f]
v("capa 60", capa(100, 60), [70, 50, 70, 30, 10, 2600, 2600, 3700], .05)
v("capa 90", capa(100, 90)[:7], [75, 75, 75, 25, 15, 3000, 3000], .05)
v("capa 80", capa(100, 80)[:3], [70, 70, 70], .05)
v("anciens prix", [30*70 + 10*80, 10*150 + 20*80], [2900, 3100])
v("E21", capa(100, 85)[:7], [72.5, 72.5, 72.5, 27.5, 12.5, 2900, 2900], .05)
p = min(np.roots([1, -100, 1800])); q1, q2 = 100 - p, 60 - p
v("E22", [p, q1, p*(q1 + q2) - 10*(q1 + q2) - 20*q1], [23.54, 76.46, 0])
v("E22 valeur", 100*q1 - q1**2/2 + 60*q2 - q2**2/2 - 10*(q1 + q2) - 20*q1, 3587, .7)
# Exercices
v("E5", [.72, 1.2], [2*.36, 2*.6])
x, f = maxi(lambda x: -(x @ x), [5, 5], [lambda x: x[0] + 2*x[1] - 10]); v("E11", [*x, -f, prix(-2*x, [(-1, -2)])[0][0]], [2, 4, 20, 4])
x, f = maxi(lambda x: x[0]*x[1], [1, 1], [lambda x: 12 - x[0] - x[1]**2, lambda x: x[0], lambda x: x[1]]); v("E12", [*x, f, x[1]], [8, 2, 16, 2])
t = np.linspace(-2, 3, 500001); g = t**3 - 3*t; v("E14", [g.max(), t[g.argmax()], 3*9 - 3, -1 + 3, 1 - 3, 3*4 - 3], [18, 3, 24, 2, -2, 9])
x, f = maxi(lambda x: x[0]*x[1], [5, 5], [lambda x: 1200 - 30*x[0] - 60*x[1], lambda x: 40 - 2*x[0] - x[1]])
l = np.linalg.solve([[30, 2], [60, 1]], [x[1], x[0]]); v("E15", [*x, *l, l[1]/l[0]], [40/3, 40/3, 4/27, 40/9, 30], .02)
x, f = maxi(lambda x: x[0] + x[1], [0, 1], [lambda x: 50 - x @ x, lambda x: 1 - x[0]]); v("E16", [*x, f, *np.linalg.solve([[2, 1], [14, 0]], [1, 1]), 2 + 46**.5], [1, 7, 8, 1/14, 6/7, 8.78])
W = lambda x: 120*(x[0] + x[1]) - (x[0] + x[1])**2/2 - x[0]**2/2 - 30*x[1]
x, f = maxi(W, [10, 10], [lambda x: 40 - x[1]]); v("E23", [*x, 120 - x.sum(), 120 - x.sum() - 30], [40, 40, 40, 10], .02)
v("E23 libre", maxi(W, [10, 10], [])[0], [30, 60], .02)
# Pollution
def ent(E, k): return maxi(lambda x: 60*x[0] - x[0]**2/2 - k*x[1]**2, [40, 20], [lambda x: E - x[0] + x[1], lambda x: x[1], lambda x: x[0] - x[1]])
for E in (0, 15, 30, 45, 60):
    x, f = ent(E, 1); v(f"poll {E}", [60 - x[0], f], [2/3*(60 - E), 1800 - (60 - E)**2/3], .02)
x, f = ent(30, 1); v("S2", [*x, f, f - 20*30], [40, 10, 1500, 900], .02)
x, f = ent(30, .25); v("S5", [*x, f, 60 - x[0]], [50, 20, 1650, 10], .02)
v("S6", [max(ent(e, 1)[1] + ent(60 - e, .25)[1] for e in range(20, 60, 5)), ent(40, 1)[1] + ent(20, .25)[1], ent(30, 1)[1] + ent(30, .25)[1]], [3200, 3200, 3150], .02)
# Complémentaires
a = np.array([3., 4]); x = a/5; v("C3", 2*(a - x) - 4*2*x, [0, 0]); v("C4", 1/(4*2**3), 1/32)
v("C7", [2*2/2, 8], [2, 8]); v("C8", [prix((1, 0), [(0, 1), (0, -1)])[1], prix((1, 0), G3)[1]], [1, 0])
# Exemples ajoutés
x, f = maxi(lambda x: 6*x[0] + 8*x[1], [1, 1], [lambda x: 25 - x @ x]); v("disque", [*x, f], [3, 4, 50])
v("John plein", [maxi(lambda x: x[0]*x[1], [3, 4], [lambda x, c=c: c - x @ x])[1] for c in (50, 51)], [25, 25.5])
x, f = maxi(lambda x: x[0] + x[1], [1, 1], [lambda x: 25 - x @ x, lambda x: 3 - x[0]]); v("rentrer", [*x, f, *prix((1, 1), [(6, 8), (1, 0)])[0]], [3, 4, 7, 1/8, 1/4])
def goût(u):
    x, f = maxi(lambda x: -2*x[0]**2 - 3*x[1]**2, [2, 2], [lambda x: x[0] + x[1] - u]); return x**2, -f
v("goût", [*goût(5)[0], goût(5)[1], (goût(5.001)[1] - goût(4.999)[1])/.002], [9, 4, 30, 12], .02)
v("commande", [*np.linalg.solve([[20, 1], [5, 0]], [-1, -1]), 5 + 20, 6 + 100/6, 25 - 6 - 100/6], [-.2, 3, 25, 22.67, 2.33])
v("explose", [1/(2*e**.5) for e in (.01, .0001)], [5, 50])
f = lambda q: -q**3 + 9*q**2 - 15*q; df = lambda q: -3*q*q + 18*q - 15; q = np.linspace(0, 4, 4001)
v("fermer", [df(0), f(1), df(1), df(4), f(4), df(2), f(2), q[f(q).argmax()], q[:2001][f(q[:2001]).argmax()]], [-15, -7, 0, 9, 20, 9, -2, 4, 0])
x, _ = maxi(lambda x: 90*x[0] - x[0]**2/2 + 2*(80*x[1] - x[1]**2/2) - 20*x[2], [30, 30, 40], [lambda x: x[2] - x[0], lambda x: x[2] - x[1]])
v("durées", [x[2], 100 - x[0], 90 - x[1], x[0]*(100 - x[0]) + 2*x[1]*(90 - x[1]), 30*x[2] + 20*x[2]], [76.67, 23.33, 13.33, 3833.3, 3833.3], .3)
print(f"{tot} nombres recalculés, {tot - ok} écart(s)")
