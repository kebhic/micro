# Contrôles numériques du chapitre 2 : python code/verif_ch02.py
import itertools, numpy as np
ok = ko = 0
def v(nom, a, b, tol=5e-3):
    global ok, ko
    if np.shape(a) == np.shape(b) and np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
def nash(A, B): A, B = np.array(A, float), np.array(B, float); return [(i, j) for i in range(A.shape[0]) for j in range(A.shape[1]) if A[i, j] >= A[:, j].max() and B[i, j] >= B[i].max()]
def tour(A, B, a=0, a1=1, b=0, b1=1): return A[a1][b]-A[a][b]+B[a1][b1]-B[a1][b]+A[a][b1]-A[a1][b1]+B[a][b]-B[a][b1]
sym = lambda M: (np.array(M), np.array(M).T)
v("route", nash(*sym([[1,-9],[-9,1]])), [(0,0),(1,1)]); G = np.array([[0,-1,1],[1,0,-1],[-1,1,0]]); v("ppc", len(nash(G, -G)), 0)
v("signer", nash(*sym([[1,0],[0,0]])), [(0,0),(1,1)])
v("neuf cases", nash([[3,1,2],[1,4,0],[2,3,1]], [[2,0,3],[1,2,1],[4,1,0]]), [(0,2),(1,1)])
v("prix", [20*(60-20), 30*(60-30)], [800, 900]); p, L = 0, []
for _ in range(5): p = (60+p)/4; L.append(p)
v("suite prix", L[:4], [15, 18.75, 19.69, 19.92])
B0 = np.array([[3,0],[5,1]]); v("tour boulangers", tour(B0, B0.T), 0); v("tour ppc", -tour(G, -G, 1, 2, 0, 1), 6)   # papier, ciseaux ; pierre, papier
g = np.random.default_rng(0)
for _ in range(20):
    q, r = g.uniform(0, 45, 2), g.uniform(0, 45); P = lambda x, y: 90*(x+y)-x*x-y*y-x*y; u = lambda x, y: x*(90-x-y)
    v("Cournot", P(r, q[1])-P(q[0], q[1]), u(r, q[1])-u(q[0], q[1]))
C = [sum(10*k for k in range(1, x+1))+sum(20+5*k for k in range(1, 7-x)) for x in range(7)]; v("six", C, [225,185,160,150,155,175,210])
# Braess, voiture par voiture
S = lambda x: x*(x+1)/200; v("Braess C", [(2*S(2000)+45*4000)/1e3, 2*S(4000)/1e3], [220, 160], .1); v("temps", [65*4, 80*4], [260, 320])
for a in (50, 60, 70): v("autoroutes", 80-(20+a), 60-a)
# équipe
eq = [s for s in itertools.product(range(1, 8), repeat=3) if all(.2*min(s)-.1*s[i] >= max(.2*min(s[:i]+(t,)+s[i+1:])-.1*t for t in range(1, 8))-1e-12 for i in range(3))]
v("équipe", eq, [(k,)*3 for k in range(1, 8)]); v("gains", [.6+.1*k for k in (1, 7)], [.7, 1.3])
def paliers(S): n = len(S); return sorted({sum(a) for a in itertools.product((0,1), repeat=n) if all((sum(a)-a[i] >= S[i]) == bool(a[i]) for i in range(n))})
for S_, r in (([0,1,2,3,5,5,6,7,8,9],[4,10]), ([0,1,2,3,4,5,6,7,8,9],[10]), ([0,0,2,2,2,5],[6]), ([0,1,2,2,2,5],[6]), ([0,3,2,2,2,5],[1,6]), ([1,1,1],[0,3])): v("seuils", paliers(S_), r)
for don in range(4, 10):                                     # un cadeau à n'importe lequel des six
    s = np.array([0,1,2,3,5,5,6,7,8,9]); s[don] = 0; v("cadeau", paliers(list(s)), [10])
v("cerf", nash(*sym([[4,0],[3,3]])), [(0,0),(1,1)]); v("banque", nash(*sym([[110,40],[100,70]])), [(0,0),(1,1)]); v("seuil banque", 110*.75+40*.25, 100*.75+70*.25)
v("exo 1", nash([[5,2,1],[3,2,0],[4,1,6]], [[1,0,1],[4,2,3],[0,5,6]]), [(0,0),(2,2)]); v("amende", nash(*sym([[3,0],[3.5,-.5]])), [(0,1),(1,0)])
M = np.array([[0,-1,1,-1],[1,0,-1,1],[-1,1,0,-1],[1,-1,1,0]]); v("puits", len(nash(M, M.T)), 0); v("puits domine", [(M[3] >= M[0]).all(), (M == -M.T).all()], [1, 1])
def hasard(n, N=20000):
    r = np.empty(N)
    for k in range(N): A, B = g.random((n, n)), g.random((n, n)); r[k] = ((A == A.max(0)) & (B == B.max(1)[:, None])).sum()
    return r
for n, z in ((2,.13),(3,.21),(5,.29),(10,.32),(30,.35)): r = hasard(n); v(f"hasard {n}", [(r == 0).mean(), r.mean()], [z, 1], .025)
r = hasard(2); v("parts", [(r == k).mean() for k in range(3)], [.125, .75, .125], .02)
v("dures", [90-2*31, 90-2*28, 90-2*34, 90-2*22], [28, 34, 22, 46]); v("manquant", tour([[2,0],[1,4]], [[1,3],[0,7]]), 0); v("soirée", tour([[2,0],[0,1]], [[1,0],[0,2]]), 0); v("monnaie", tour(B0, 2*B0.T), -1)
v("péage", [10*x*x+45*(8-x) for x in (1,2,3,4)], [325,310,315,340]); v("saison", [95/4, 75/3], [23.75, 25]); v("chasse", [.75**(1/(n-1)) for n in (2,3,10)], [.75,.866,.969])
q, L = [0,0,0], []
for t in range(9): i = t % 3; q[i] = (120-sum(q)+q[i])/2; L.append(q[i])
v("nappe", L, [60,30,15,37.5,33.75,24.4,30.9,32.3,28.4], .06); P = lambda q: 120*sum(q)-sum(x*x for x in q)-sum(a*b for a, b in itertools.combinations(q, 2)); v("P nappe", [P([30]*3), P([20]*3)], [5400, 4800]); v("nappe gains", [30*30, 20*60, 20*20+40*60/3, 24*24, 4*576], [900, 1200, 1200, 576, 2304])
print(ok, "justes,", ko, "écarts")
