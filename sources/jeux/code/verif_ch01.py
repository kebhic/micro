# Contrôles numériques du chapitre 1 : python code/verif_ch01.py
import itertools, numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
ok = ko = 0
def v(nom, a, b, tol=5e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
def domine(M, s, strict=True):                       # choix pur qui domine la ligne s
    f = (lambda d: (d > 0).all()) if strict else (lambda d: (d >= 0).all() and (d > 0).any())
    return [t for t in range(len(M)) if t != s and f(M[t]-M[s])]
def elim(A, B, ordre=(0, 1), strict=True, melange=False):
    A, B = np.array(A, float), np.array(B, float); r, c = list(range(A.shape[0])), list(range(A.shape[1])); h = []
    while True:
        for j in ordre:
            M, S = (A[np.ix_(r, c)], r) if j == 0 else (B[np.ix_(r, c)].T, c)
            k = [i for i in range(len(S)) if domine(M, i, strict) or (melange and len(S) > 1 and marge(M, i) > 1e-7)]
            if k: h.append(("LC"[j], S.pop(k[0]))); break
        else: return r, c, h
def marge(M, s):
    n, m = M.shape; D = M-M[s]
    z = linprog(np.r_[np.zeros(n), -1], A_ub=np.c_[-D.T, np.ones(m)], b_ub=np.zeros(m), A_eq=[np.r_[np.ones(n), 0]], b_eq=[1], bounds=[(0, 1)]*n+[(None, None)])
    return -z.fun
# boulangers et amende
P = np.array([[3, 0], [5, 1]]); v("boulangers", domine(P, 0), [1])
Q = P-np.array([[0, 0], [3, 3]]); v("amende 3", domine(Q, 1), [0]); v("amende 1,5", [len(domine(P-[[0,0],[1.5,1.5]], i)) for i in (0, 1)], [0, 0])
# quatre éliminations
A = [[4,6,1],[1,3,3],[2,2,0]]; B = [[4,6,1],[5,1,0],[5,1,6]]
r, c, h = elim(A, B); print("quatre", r, c, h); v("quatre", [r[0], c[0], len(h)], [0, 1, 4])
r, c, h2 = elim(A, B, (1, 0)); print("autre ordre", h2); v("ordre", [r[0], c[0]], [0, 1])
print("dominants au départ", [[len(domine(np.array(M), s)) for s in range(3)] for M in (np.array(A), np.array(B).T)])
# plage
def plage(cl):
    n = len(cl); g = lambda i, j: sum(q*(1 if abs(k-i) < abs(k-j) else .5 if abs(k-i) == abs(k-j) else 0) for k, q in enumerate(cl))
    return np.array([[g(i, j) for j in range(n)] for i in range(n)])
for n in (4, 5, 6, 7, 9): G = plage([10]*n); r, c, h = elim(G, G.T); print("plage", n, [i+1 for i in r], [i+1 for i in c], len(h))
G = plage([10]*7); print(G); v("milieu", G[3, 3], 35)
G = plage([10,10,10,10,60]); print("inégale", [[i+1 for i in x] for x in elim(G, G.T)[:2]], G)
G = plage([10,10,10,10,40]); print("inégale 40", [[i+1 for i in x] for x in elim(G, G.T)[:2]])
# Cournot
def inter(a, k, s=1): 
    l, u = 0, a; L = []
    for _ in range(k): l, u = max(0, (a-s*u)/2), (a-s*l)/2; L.append((l, u))
    return L
v("C90", inter(90, 4), [(0,45),(22.5,45),(22.5,33.75),(28.125,33.75)]); v("C90 lim", inter(90, 40)[-1], (30, 30))
v("C60", inter(60, 4), [(0,30),(15,30),(15,22.5),(18.75,22.5)]); v("C120", inter(120, 2)[-1], (30, 60)); print("trois", inter(90, 5, 2)); v("trois s=1/2", inter(90, 3, 1), [(0,45),(22.5,45),(22.5,33.75)])
# faible : deux ordres, deux résultats
A = [[1,0],[1,2],[0,2]]; B = [[1,0],[1,1],[0,1]]
print("faible", elim(A, B, strict=False), [len(domine(np.array(A), s, False)) for s in range(3)])
# mélange
M = np.array([[4,0],[0,4],[1,1.]]); v("mélange", marge(M, 2), 1); v("racine", marge(np.sqrt(M), 2), 0)
A = [[4,0],[0,4],[1,1]]; B = [[3,1],[1,0],[0,5]]; r, c, h = elim(A, B, melange=True); print("mél.", r, c, h); v("mél.", [r[0], c[0]], [0, 0]); print("sans", elim(A, B)[2])
# trois joueurs
a, b = np.meshgrid(np.linspace(0,1,1001), np.linspace(0,1,1001)); HG, BD = a*b, (1-a)*(1-b)
X = 6*(HG+BD); m = X-np.maximum(np.maximum(10*HG, 10*BD), 4); print("trois joueurs : écart max", m.max()); v("corrélé", [6, 5, 5], [6*(1), 10*.5, 10*.5])
# deviner
v("2/3", [100*(2/3)**k for k in range(1, 6)], [66.67,44.44,29.63,19.75,13.17]); v("sous 1", [next(k for k in range(99) if 100*q**k < s) for q, s in ((2/3,1),(1/2,1),(2/3,5))], [12, 7, 8]); v("Nagel", 36.73*2/3, 24.49)
v("têtu", F(100, 11), 9.09); x = 100/11; v("têtu eq", 2/3*(50+8*x)/9, x); v("niveaux", [50*(2/3)**k for k in (1,2,3)], [33.33,22.22,14.81])
v("confiance", 1009/1010, .99901, 1e-5)
# ex. 9 : trois droites 5p, 3, 4(1-p)
p = np.linspace(0, 1, 100001); L = np.array([5*p, 0*p+3, 4*(1-p)]).argmax(0); v("seuils", [p[L == 1].min(), p[L == 1].max()], [.25, .6])
# vote : trois électeurs, 1 tranche ; préférences ABC, BCA, CAB
pref = ["ABC", "BCA", "CAB"]
def res(w): return next((x for x in w if w.count(x) > 1), w[0])
S = [set("ABC")]*3; S = [set(s) for s in S]; hist = []
def dom(i, s, t):
    aut = list(itertools.product(*[S[j] for j in range(3) if j != i])); d = []
    for o in aut:
        w = lambda x: res([*o[:i], x, *o[i:]]); d.append(pref[i].index(w(s))-pref[i].index(w(t)))
    return min(d) >= 0 and max(d) > 0
while True:
    k = next(((i, s) for i in range(3) for s in sorted(S[i]) if any(dom(i, s, t) for t in S[i] if t != s)), None)
    if not k: break
    S[k[0]].discard(k[1]); hist.append(k)
print("vote", S, hist)
# trois villages : gain -(x-10)² - (x-(m-4))², m moyenne des autres
l, h = 0, 10; L = []
for _ in range(40): l, h = 3+l/2, 3+h/2; L.append((l, h))
v("villages", L[:3]+[L[-1]], [(3,8),(4.5,7),(5.25,6.5),(6,6)]); v("pertes", [16+16, 0+16], [32, 16]); print(L[:6]); v("deux villages", 22/3, 5.5+22/3/4)
# jeux au hasard
def part(n, N=20000, g=np.random.default_rng(1), mel=False):
    t = 0
    for _ in range(N): r, c, _h = elim(g.random((n, n)), g.random((n, n)), melange=mel); t += len(r) == len(c) == 1
    return t/N
print("hasard", [round(part(n), 3) for n in (2, 3, 4, 5, 6)]); v("2x2", part(2, 40000), .75, .02)
# table de l'exercice 7
g = np.random.default_rng(11)
while True:
    A, B = g.integers(0, 8, (3, 3)), g.integers(0, 8, (3, 3)); r, c, h = elim(A, B); M=[A[:,j] for j in range(3)]+[B[i] for i in range(3)]
    if len(r) == len(c) == 1 and h[0][0] == "C" and [x[0] for x in h] == list("CLCL") and all(len(set(m)) == 3 for m in M): break
print(A, B, r, c, h)
# vote : tous les ordres d'élimination faible
fins = set()
def tous(S):
    global_S = S
    def d(i, s, t):
        L = []
        for o in itertools.product(*[S[j] for j in range(3) if j != i]):
            w = lambda x: res([*o[:i], x, *o[i:]]); L.append(pref[i].index(w(s))-pref[i].index(w(t)))
        return min(L) >= 0 and max(L) > 0
    K = [(i, s) for i in range(3) for s in S[i] if any(d(i, s, t) for t in S[i] if t != s)]
    if not K: fins.add(tuple("".join(sorted(x)) for x in S)); return
    for i, s in K: tous([S[j]-{s} if j == i else S[j] for j in range(3)])
tous([frozenset("ABC")]*3); print("vote, tous les ordres :", fins, {res(w) for f in fins for w in itertools.product(*f)})
P = plage([10,10,10,10,60]); v("gare", [P[3,2], P[4,2], P[3,3], P[4,3], P[3,4], P[4,4]], [70, 65, 50, 60, 40, 50])
v("mélange au hasard", part(3, 4000, mel=True), .50, .025); v("trois au hasard", part(3), .44, .015)
print(ok, "justes,", ko, "écarts")
