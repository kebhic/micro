"""Chapitre 8 : recalcule les nombres du livre à partir des énoncés."""
import itertools
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

ok = tot = 0


def v(nom, c, a, tol=1e-6):
    global ok, tot
    c, a = np.ravel(c).astype(float), np.ravel(a).astype(float)
    tot += a.size
    if c.size == a.size and (np.abs(c - a) <= tol).all():
        ok += a.size
    else:
        print("ÉCART", nom, c, a)


def lp(c, A, b, **k):
    """max c.x, Ax <= b, x >= 0 : valeur, x, prix."""
    r = linprog(-np.array(c, float), A_ub=A, b_ub=b, **k)
    assert r.status == 0, r.message
    return -r.fun, r.x, -r.ineqlin.marginals


def sommets(A, b):
    A = np.vstack([np.array(A, float), -np.eye(len(A[0]))]); b = np.r_[np.array(b, float), np.zeros(A.shape[1])]; S = set()
    for I in itertools.combinations(range(len(A)), A.shape[1]):
        if abs(np.linalg.det(A[list(I)])) > 1e-9:
            x = np.linalg.solve(A[list(I)], b[list(I)])
            if (A @ x <= b + 1e-9).all(): S.add(tuple(np.round(x, 6) + 0.))
    return sorted(S)


def simplexe(A, b, c, bland=False, K=30):
    m, n = len(A), len(c); T = [[F(x) for x in A[i]] + [F(int(i == j)) for j in range(m)] + [F(b[i])] for i in range(m)]
    z = [F(-x) for x in c] + [F(0)]*(m + 1); B = [n + i for i in range(m)]; H = []
    while True:
        x = [F(0)]*(n + m)
        for i in range(m): x[B[i]] = T[i][-1]
        H.append((frozenset(B), x[:n], z[-1], z[n:n + m]))
        C = [j for j in range(n + m) if z[j] < 0]
        if not C or len(H) > K: return H
        j = C[0] if bland else min(C, key=lambda j: z[j])
        R = [(T[i][-1]/T[i][j], B[i] if bland else i, i) for i in range(m) if T[i][j] > 0]
        if not R: return H + ["non borné"]
        r = min(R)[2]; p = T[r][j]; T[r] = [q/p for q in T[r]]
        for i in range(m):
            if i != r: f = T[i][j]; T[i] = [a - f*q for a, q in zip(T[i], T[r])]
        f = z[j]; z = [a - f*q for a, q in zip(z, T[r])]; B[r] = j


A = [[2, 1], [1, 2]]; b = [100, 110]
# 8.1
R = [[-2, -1], [-1, -3]]; v("régime", [(9, 0) in sommets(R, [-8, -9]), (3, 2) in sommets(R, [-8, -9]), (0, 8) in sommets(R, [-8, -9]), len(sommets(R, [-8, -9]))], [1, 1, 1, 3])
r = lp([-2, -3], R, [-8, -9]); v("régime'", [-r[0], *r[1], *r[2]], [12, 3, 2, .6, .8])
g = np.arange(0, 12.001, .01); S = sum(abs(y - g) for y in (2, 5, 11)); v("médiane", [g[S.argmin()], S.min()], [5, 9]); M = np.max([abs(y - g) for y in (2, 5, 11)], 0); v("Tchebychev", [g[M.argmin()], M.min()], [6.5, 4.5])
v("cas", [linprog([-1, -1], A_ub=[[1, 1]], b_ub=[-1]).status, linprog([-1, -1], A_ub=[[1, -1]], b_ub=[1]).status, lp([1, 1], [[1, 1]], [4])[0]], [2, 3, 4])
# 8.2
Y = sommets(-np.array(A).T, [-5, -4]); v("dual", Y, [(0, 5), (2, 1), (4, 0)]); v("coûts", [100*y[0] + 110*y[1] for y in Y], [550, 310, 400]); v("dual'", lp(b, np.array(A).T, [5, 4])[0] > 0, 1)
v("impossibles", [linprog([-1, -1], A_ub=[[1, -1], [-1, 1]], b_ub=[-1, 0]).status in (2, 4), linprog([-1, 0], A_ub=[[-1, 1], [1, -1]], b_ub=[-1, -1]).status in (2, 4)], [1, 1])
r = linprog([-3, -2], A_ub=[[1, 0]], b_ub=[6], A_eq=[[1, 1]], b_eq=[10], bounds=[(None, None), (0, None)]); v("égalité", [-r.fun, *r.x, -r.eqlin.marginals[0], -r.ineqlin.marginals[0]], [26, 6, 4, 2, 1])
# 8.3
r = lp([4, 3, 4], [[1, 1, 2], [2, 1, 1]], [10, 12]); v("contrôle", [r[0], *r[1], *r[2]], [32, 2, 8, 0, 2, 1])
A3 = [[2, 1, 1], [1, 2, 1]]; v("3e", [lp([5, 4, m], A3, b)[0] for m in (2.9, 3, 4)], [310, 310, 400]); v("3e'", [lp([5, 4, 3.01], A3, b)[0] > 310, 5*0 + 4*10 + 4*90, 10 + 90, 20 + 90], [1, 400, 100, 110])
w = np.full(2, 1/6); v("score", [w @ (3, 3), w @ (1, 4), w @ (4, 1)], [1, 5/6, 5/6])
# 8.4
H = simplexe(A, b, [5, 4]); v("simplexe", [q for h in H for q in (*h[1], h[2], *h[3])], [0, 0, 0, 0, 0, 50, 0, 250, 2.5, 0, 30, 40, 310, 2, 1])
v("rayon", simplexe([[1, -2], [-1, 1]], [2, 1], [1, 1])[-1] == "non borné", 1); v("rayon'", [2 + 2*t + t - (2 + 3*t) for t in (1, 5)] + [2 + 2*3 - 2*3, -(2 + 6) + 3 <= 1], [0, 0, 2, 1])
bA = [[F(1, 4), -60, -F(1, 25), 9], [F(1, 2), -90, -F(1, 50), 3], [0, 0, 1, 0]]; bc = [F(3, 4), -150, F(1, 50), -6]
D = simplexe(bA, [0, 0, 1], bc); v("Beale", [sorted(q + 1 for q in h[0]) for h in D[:7]], [[5, 6, 7], [1, 6, 7], [1, 2, 7], [2, 3, 7], [3, 4, 7], [4, 5, 7], [5, 6, 7]]); v("Beale'", len(D), 31)
D = simplexe(bA, [0, 0, 1], bc, True); v("Bland", [len(D) - 1, D[-1][2], *D[-1][1]], [6, .05, .04, 0, 1, 0]); v("Bland'", [sorted(q + 1 for q in h[0]) for h in D[4:]], [[3, 4, 7], [1, 3, 4], [1, 3, 5]])
r = lp([1, 3], [[1, 1], [-1, 0]], [5, -2]); v("phase I", [r[0], *r[1], *r[2]], [11, 2, 3, 3, 2])
H = simplexe([[1, 0, 0], [20, 1, 0], [200, 20, 1]], [1, 100, 10000], [100, 10, 1]); v("Klee", [q for h in H for q in (*h[1], h[2])], [0, 0, 0, 0, 1, 0, 0, 100, 1, 80, 0, 900, 0, 100, 0, 1000, 0, 100, 8000, 9000, 1, 80, 8200, 9100, 1, 0, 9800, 9900, 0, 0, 10000, 10000])
for n in (4, 5): v("Klee n", len(simplexe([[2*10**(i-j) if j < i else int(i == j) for j in range(n)] for i in range(n)], [100**i for i in range(n)], [10**(n-1-j) for j in range(n)], K=99)) - 1, 2**n - 1)
# 8.5
V = lambda h, w=110: lp([5, 4], A, [h, w])[0]
v("valeur", [V(h) - min(4*h, 2*h + 110, 550) for h in (10, 55, 100, 220, 300)], [0]*5); v("plages", [V(56) - V(55), V(55) - V(54), V(220) - V(219), V(221) - V(220)], [2, 4, 2, 0])
W = lambda c1: lp([c1, 4], A, b); v("marges", [W(c)[0] for c in (1, 2, 5, 8, 11)] + [W(2.1)[1][0], W(7.9)[1][0], W(1.9)[1][0], W(8.1)[1][0]], [220, 220, 310, 400, 550, 30, 30, 0, 50])
v("55 h", [(110 - 27.5), 27.5/.5, 82.5/1.5], [82.5, 55, 55])
# 8.6


def jeu(M):
    M = np.array(M, float); k = 1 - M.min(); s, x, y = lp(np.ones(M.shape[1]), M + k, np.ones(M.shape[0])); return 1/s - k, y/s, x/s


u, p, q = jeu([[3, -1], [-2, 1]]); v("contrôleur", [u, p[0], q[0]], [1/7, 3/7, 2/7])


def tr(C, a, d):
    C = np.array(C, float); m, n = C.shape; E = np.vstack([np.kron(np.eye(m), np.ones(n)), np.kron(np.ones(m), np.eye(n))]); r = linprog(C.ravel(), A_eq=E, b_eq=[*a, *d]); return r.fun, r.x


r = tr([[3, 5], [2, 6]], [20, 30], [25, 25]); v("moulins", [r[0], *r[1], 25*2 + 25*6 - 20], [180, 0, 20, 25, 5, 180])
# exercices
r = linprog([3, 4], A_ub=[[-1, -1]], b_ub=[-2], bounds=[(None, None), (0, None)]); v("1", r.fun, 6)
r = lp([5, 4], A + [[1, 1]], [100, 110, 60]); v("2", [r[0], *r[1], *r[2], 5*10 + 4*50], [280, 40, 20, 1, 0, 3, 250])
r = linprog([100, 160], A_ub=[[-.3, -.6]], b_ub=[-.4], A_eq=[[1, 1]], b_eq=[1]); v("3", [r.fun, *r.x, r.eqlin.marginals[0], -r.ineqlin.marginals[0]], [120, 2/3, 1/3, 40, 200])
w = np.full(2, 1/7); v("9", [w @ (2, 5), w @ (1, 4), w @ (4, 1), (4 - 3*6/7)/2, (1 + 3*6/7)/5], [1] + [5/7]*4)
H = simplexe([[1, 1], [1, 3], [1, 0]], [4, 9, 3], [3, 2]); v("11", [h[2] for h in H] + [*H[-1][1], *H[-1][3]], [0, 9, 11, 3, 1, 2, 0, 1])
H = simplexe([[1, 0], [20, 1]], [1, 100], [10, 1]); v("12", [h[2] for h in H], [0, 10, 90, 100])
r = linprog([0, 0, 1], A_ub=[[1, 2, -1], [-1, -1, -1]], b_ub=[2, -3]); v("13", [r.fun, r.x[0], r.x[1]], [.5, 2.5, 0])
import math; v("14", math.comb(30, 20), 30045015); r = lp([5, 4], A, [97, 110]); v("15", [r[0], *r[1]], [304, 28, 41])
v("16", [V(100, 111) - V(100, 110), V(100, 200) - V(100, 199), V(100, 201) - V(100, 200), V(100, 51) - V(100, 50), V(100, 50) - V(100, 49)], [1, 1, 0, 1, 5])
G = lambda c1: linprog([c1, 3], A_ub=R, b_ub=[-8, -9]).x; v("17", [*G(1.05), *G(5.95), G(.95)[0], G(6.05)[0]], [3, 2, 3, 2, 9, 0], 1e-5)
C = lambda b1, b2: linprog([2, 3], A_ub=R, b_ub=[-b1, -b2]).fun; v("18", [C(8, 9), C(8, 1), C(1, 9), C(5, 5)], [max(x, y, .6*x + .8*y) for x, y in ((8, 9), (8, 1), (1, 9), (5, 5))])
u, p, q = jeu([[0, 2, -1], [-2, 0, 3], [1, -3, 0]]); v("19", [u, *p], [0, 1/2, 1/6, 1/3]); u, p, q = jeu([[60, 90], [80, 50]]); v("20", [u, p[0], q[0]], [70, .5, 2/3])
u, p, q = jeu([[16, -1], [-2, 1]]); v("21", [p[0], q[0]], [.15, .1])
T = np.array([[1, 3, 4], [2, 9, 6], [5, 8, 6]]); v("22", [min(sum(T[i, s[i]] for i in range(3)) for s in itertools.permutations(range(3))), (np.array([3, 5, 6]) - np.array([[2], [1], [0]]) <= T).all(), 14 - 3], [11, 1, 11])
xx, yy = np.array([1, 2, 3, 1.]), np.array([1, 2, 3, 9.]); B = np.arange(0, 10, .001); S = abs(yy[:, None] - xx[:, None]*B).sum(0); v("23", [B[S.argmin()], S.min(), xx @ yy/(xx @ xx)], [1, 8, 23/15], 1e-3)
K = [[4, 6, 9], [5, 3, 8]]; d = [30, 45, 35]
v("24", [tr(K, [60, 50], d)[0], tr([[4, 6, 1e5], [5, 3, 8]], [60, 50], d)[0], *[tr(K, [60 - t, 50 + t], d)[0] for t in (10, 30, 31)], tr(K + [[3, 5, 7]], [50, 50, 10], d)[0]], [565, 625, 555, 535, 536, 545], 1e-4)
v("24'", [*tr(K, [60, 50], d)[1], *tr([[4, 6, 1e5], [5, 3, 8]], [60, 50], d)[1]], [30, 0, 30, 0, 45, 5, 30, 30, 0, 0, 15, 35], 1e-5)
v("c3", [*lp([4, 2], A, b)[2], lp([4, 2], A, b)[0]], [2, 0, 200]); v("c7", [(3 - 1)/2], [1])
print(f"{ok} nombres vérifiés sur {tot}")
