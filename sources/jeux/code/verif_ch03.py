# Contrôles numériques du chapitre 3 : python code/verif_ch03.py
import itertools, math, numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog
ok = ko = 0
def v(nom, a, b, tol=5e-3):
    global ok, ko
    if np.shape(a) == np.shape(b) and np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
def val(A):                                   # choix prudents et valeur, par programmation linéaire
    A = np.array(A, float); m, n = A.shape
    r = linprog(np.r_[np.zeros(m), -1], A_ub=np.c_[-A.T, np.ones(n)], b_ub=np.zeros(n), A_eq=[np.r_[np.ones(m), 0]], b_eq=[1], bounds=[(0, 1)]*m+[(None, None)])
    return [*r.x[:m], *(-r.ineqlin.marginals), r.x[m]]
def ind(A, B): A, B = np.array(A, float), np.array(B, float); return [(B[1,1]-B[1,0])/(B[0,0]-B[0,1]-B[1,0]+B[1,1]), (A[1,1]-A[0,1])/(A[0,0]-A[0,1]-A[1,0]+A[1,1])]
gain = lambda A, p, q: float(np.array([p, 1-p]) @ np.array(A, float) @ np.array([q, 1-q]))
v("pénalty", val([[50,90],[80,60]]), [1/3,2/3,.5,.5,70]); v("centre", val([[50,90],[80,60],[68,68]])[-1], 70); v("centre 75", val([[50,90],[80,60],[75,75]])[-1], 75); v("progrès", val([[60,90],[80,60]]), [.4,.6,.6,.4,72])
for A, c in ((10,.5),(30,.25),(90,.1)): v("contrôle", ind([[16,-4],[0,0]], [[-A,0],[10,0]]), [c,.2])
v("contrôle 2", ind([[18,-2],[0,0]], [[-10,0],[10,0]]), [.5,.1])
P = np.array([[0,-1,2],[1,0,-1],[-2,1,0]]); v("pierre", P @ [.25,.5,.25], [0,0,0])
v("cerf", ind([[4,0],[3,3]], [[4,3],[0,3]]), [.75,.75]); s = ind([[2,0],[0,1]], [[1,0],[0,2]]); v("soirée", s, [2/3,1/3]); v("soirée gain", [gain([[2,0],[0,1]], *s), s[0]*s[1]+(1-s[0])*(1-s[1])], [2/3, 4/9])
v("bluff", val([[0,1],[.5,0]]), [1/3,2/3,2/3,1/3,1/3])
for m in (1, 2, 3, 5): v("mise", val([[0,1],[m/2,0]]), [m/(m+2),2/(m+2),2/(m+2),m/(m+2),m/(m+2)])
# soldes
def soldes(L, S, vv): lo = vv*L/(L+S); F = lambda p: 1-L*(vv-p)/(S*p); return lo, F, lo+quad(lambda p: 1-F(p), lo, vv)[0], lo+quad(lambda p: (1-F(p))**2, lo, vv)[0]
lo, F, m, mi = soldes(100, 100, 12); v("soldes", [lo, F(8), m, mi, 200*m+100*mi], [6, .5, 12*math.log(2), 24-24*math.log(2), 2400], .05); v("écrit", [m, mi], [8.32, 7.36])
lo, F, m, _ = soldes(100, 300, 12); v("300", [lo, F(6), m], [3, 2/3, 5.55]); lo, F, m, _ = soldes(100, 50, 12); v("50", [lo, m], [8, 9.73])
# capacités : construction du théorème, sur une grille de cas
def cap(a, k, q):
    ph = (a-q)/2; R = ph**2; m = lambda p: min(k, a-p); lo_, hi = 0, ph
    for _ in range(80): mid = (lo_+hi)/2; lo_, hi = (mid, hi) if mid*m(mid) < R else (lo_, mid)
    d = lambda p: m(p)+q-a+p; return ph, R, hi, (lambda p: (p*m(p)-R)/(p*d(p))), (lambda p: q*(p-hi)/(p*d(p))), m
pb = 0
for a in (60, 90, 120):
    for q in np.linspace(.05*a, .9*a, 18):
        for k in np.linspace(max(q, (a-q)/2)+1e-3, 1.3*a, 15):
            ph, R, pl, Fq, Fk, m = cap(a, k, q); x = np.linspace(pl, ph, 400); f, g = np.array([Fq(p) for p in x]), np.array([Fk(p) for p in x])
            pb += (np.diff(f) < -1e-7).any() or (np.diff(g) < -1e-7).any() or abs(f[-1]-1) > 1e-6 or g[-1] > 1+1e-7 or abs(f[0]) > 1e-6
            y = np.linspace(ph, a, 200); pb += (y*np.maximum(a-k-y, 0) > pl*q+1e-6).any() or (y*np.maximum(a-q-y, 0) > R+1e-6).any()
v("théorème des capacités, 810 cas", pb, 0)
ph, R, pl, Fq, Fk, m = cap(120, 50, 50); v("50-50", [ph, R, pl, Fq(30), Fk(30)], [35, 1225, 24.5, 275/300, 275/300])
ph, R, pl, Fq, Fk, m = cap(120, 60, 30); v("60-30", [ph, R-1800, pl, Fk(45)], [45, 225, 33.75, .5]); v("usines", [2025-30*k for k in (45, 50, 80)], [675, 525, -375])
ph, R, pl, Fq, Fk, m = cap(120, 60, 60); v("60-60", [ph, R, pl, Fq(20)], [30, 900, 15, .75]); ph, R, pl, *_ = cap(90, 45, 45); v("45-45", [ph, R, pl], [22.5, 506.25, 11.25])
# exercices
v("honnête", val([[3,-2],[-2,1]])[::4], [3/8, -1/8]); v("autre tireur", val([[60,90],[80,50]]), [.5,.5,2/3,1/3,70]); e = ind([[4,1],[2,3]], [[1,3],[2,0]]); v("deux inc.", [*e, gain([[4,1],[2,3]], *e), gain([[1,3],[2,0]], *e)], [.5,.5,2.5,1.5])
A9, B9 = np.array([[3,1,2],[1,4,0],[2,3,1]]), np.array([[2,0,3],[1,2,1],[4,1,0]]); v("neuf cases", [*(A9 @ [.5,.5,0]), *([0,.75,.25] @ B9)], [2,2.5,2.5,1.75,1.75,.75])
v("amende", gain([[3,0],[3.5,-.5]], .5, .5), 1.5); v("pharmacie", [1/16, 9/16, 6/16, 6*.25-2*.75], [.0625,.5625,.375,0]); v("selle", val([[3,5],[2,1]])[-1], 3); v("trois lignes", val([[6,0],[0,6],[2,2]])[-1], 3); v("segment", val([[1,-1],[-1,1],[0,0]])[-1], 0)
v("parc", val([[-2*-1,-3],[-6,1]]), [7/12,5/12,1/3,2/3,-4/3]); v("parc 9", val([[2,-3],[-9,1]]), [2/3,1/3,4/15,11/15,-5/3]); a = math.sqrt(18); v("parc amende", 6-(6+a)**2/(9+2*a), 0)
v("c3", ind([[3,0],[0,2]], [[2,0],[0,3]]), [.6,.4]); v("banque", 110*.75+40*.25, 92.5)
W = [[58.30,94.97],[92.91,69.92]]; w = val(W); v("Palacios", [w[0], w[2], w[4]], [.385,.420,79.573])
v("foule", [80-30*.4, 60+30*.4], [68, 72]); v("tiers", np.array([[0,-1,1],[1,0,-1],[-1,1,0]]) @ np.full(3, 1/3), [0,0,0]); v("300 chercheurs", 4*math.log(4), 5.55)
# nombre impair d'équilibres, jeux à trois choix
def eqs(A, B):
    def eg(M, I, J): n = len(J); E = np.zeros((n+1, n+1)); E[:n,:n] = M[np.ix_(I, J)]; E[:n,n] = -1; E[n,:n] = 1; z = np.linalg.solve(E, np.r_[np.zeros(n), 1]); y = np.zeros(M.shape[1]); y[list(J)] = z[:n]; return y, z[n]
    c = 0
    for n in (1, 2, 3):
        for I in itertools.combinations(range(3), n):
            for J in itertools.combinations(range(3), n):
                y, a = eg(A, I, J); x, b = eg(B.T, J, I); c += min(x[list(I)]) > 0 and min(y[list(J)]) > 0 and (A@y).max() <= a+1e-9 and (B.T@x).max() <= b+1e-9
    return c
g = np.random.default_rng(0); v("impairs", sum(eqs(g.random((3,3)), g.random((3,3))) % 2 for _ in range(1000)), 1000)
print(ok, "justes,", ko, "écarts")
