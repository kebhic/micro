# Contrôles numériques du chapitre 5 : python code/verif_ch05.py
import itertools, math, numpy as np
ok = ko = 0
def v(nom, a, b, tol=5e-3):
    global ok, ko
    if np.shape(a) == np.shape(b) and np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
f = lambda *g: ('f', g)
def tous(t):                                  # gains de tous les équilibres parfaits sans hasard
    if t[0] == 'f': return {t[1]}
    j, S = t; R = set()
    for c in itertools.product(*[tous(s) for s in S]):
        m = max(g[j] for g in c); R |= {g for g in c if g[j] == m}
    return R
un = lambda t: (lambda R: R.pop() if len(R) == 1 else ('plusieurs', R))(tous(t))
E = lambda c=0, r=0: (0, [f(0, 8-c), (1, [f(3, 3-c), f(-2, 1-c+r)])])
v("entrée", un(E()), (3, 3)); v("machines", un((1, [E(), E(2, 3)])), (0, 6)); v("c5", un((1, [E(), E(6, 3)])), (3, 3))
for c, r in itertools.product((1, 3, 4.5, 5.5), (1, 1.9, 2.1, 4)): v("15", un((1, [E(), E(c, r)]))[0] == 0, r > 2 and c < 5)
A = np.array([[3, -2], [0, 0]]); B = np.array([[3, 1], [8, 8]])
nash = lambda A, B: [(i, j) for i in range(A.shape[0]) for j in range(A.shape[1]) if A[i, j] == A[:, j].max() and B[i, j] == B[i].max()]
v("deux nash", nash(A, B), [(0, 0), (1, 1)])
v("inonder", max(q*(90-q) for q in np.linspace(0, 90, 181)), 2025); q = np.linspace(0, 90, 9001); v("meneur", [q[np.argmax((90-q)*q/2)], ((90-q)*q/2).max(), 22.5**2], [45, 1012.5, 506.25])
def ulti(n): return tous((0, [(1, [f(n-x, x), f(0, 0)]) for x in range(n+1)]))
v("ultimatum", sorted(ulti(10)), [(9, 1), (10, 0)]); v("c6", sorted(ulti(100)), [(99, 1), (100, 0)])
perd = lambda n, C, L0=False: [k for k, g in enumerate(__import__('functools').reduce(lambda G, k: G+[any(c <= k and not G[k-c] for c in C)], range(1, n+1), [L0])) if not g]
v("21", perd(21, (1,2,3)), [0,4,8,12,16,20]); v("100", [100-k for k in perd(100, range(1,11))][::-1], [1,12,23,34,45,56,67,78,89,100]); v("7", perd(21, (1,2,3), True), [1,5,9,13,17,21]); v("8", perd(21, (1,3,4)), [0,2,7,9,14,16,21])
v("12", [100-k for k in perd(100, range(1,10))][::-1], range(0,101,10)); v("c2", 30 in perd(30, range(1,5)), True); v("c3", [50-k for k in perd(50, range(1,7))][::-1], [1,8,15,22,29,36,43,50])
P = {}                                        # la tour
for i in range(8):
    for j in range(8): P[i,j] = any(not P[k,j] for k in range(i)) or any(not P[i,k] for k in range(j))
v("tour", sorted(p for p in P if not P[p]), [(i, i) for i in range(8)])
def chomp(m, n):                              # hauteurs décroissantes des colonnes
    from functools import lru_cache
    @lru_cache(None)
    def g(h): return any(not g(tuple(min(x, y) if a >= c else x for a, x in enumerate(h))) for c in range(n) for y in range(h[c]) if (c, y) != (0, 0))
    return g((m,)*n)
v("tablette", [chomp(m, n) for m in range(1, 5) for n in range(1, 6)], [(m, n) != (1, 1) for m in range(1, 5) for n in range(1, 6)])
def morp(b, j, memo={}):
    L = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    if (b, j) not in memo:
        if any(all(b[k] == -j for k in l) for l in L): memo[b, j] = -1
        elif 0 not in b: memo[b, j] = 0
        else: memo[b, j] = max(-morp(b[:k]+(j,)+b[k+1:], -j) for k in range(9) if b[k] == 0)
    return memo[b, j]
v("morpion", morp((0,)*9, 1), 0)
for d in (.5, .84, .86, .9): v("13", [3/(1-d) >= 20, 3+20*d <= 20], [d >= .85, d <= .85])
v("machine", [3/.1, 3+.9*20, 3+.9*40], [30, 21, 39])
v("pont", [un((0, [f(0, 5), (1, [f(3, 2), f(-2, 1)])])), un((0, [f(0, 5), f(-2, 1)]))], [(3, 2), (0, 5)])
v("captif", un((0, [f(0, 0), (1, [f(p-4, 10-p) for p in range(1, 11)])])), (0, 0))
S = [((2, 1)), (1, 2), (2/3, 2/3)]; v("sortir", [s[0] > 1.5 for s in S], [1, 0, 0]); v("19", [sum(s[0] > x for s in S) for x in (.5, .8, 1.5, 3)], [3, 2, 1, 0])
G = [(1,0),(0,2),(3,1),(2,4),(5,3),(4,6),(7,5)]; D = [(4,1),(2,8),(16,4),(8,32),(64,16),(32,128),(256,64)]
mp = lambda G, k=0: f(*G[k]) if k == 6 else (k % 2, [f(*G[k]), mp(G, k+1)])
v("mille", un(mp(G)), (1, 0)); v("double", un(mp(D)), (4, 1)); v("hyp", all(D[k][k%2] > D[k+1][k%2] for k in range(6)), True)
def vv(n): return 0 if n == 0 else max(3, 1)+vv(n-1)
v("villes", [vv(20), 1+19*8, 2+18*8, 160, vv(5), 40], [60, 153, 146, 160, 15, 40])
v("1", un((0, [(1, [f(3,1), f(0,0)]), (1, [f(1,2), f(2,1)])])), (3, 1)); v("1n", len(nash(np.array([[3,3,0,0],[1,2,1,2]]), np.array([[1,1,0,0],[2,1,2,1]]))), 3)
def vote(i, c): return f(*[3*(sum(c) >= 2)-x for x in c]) if i == 3 else (i, [vote(i+1, c+(x,)) for x in (0, 1)])
v("vote", un(vote(0, ())), (3, 2, 2)); v("coupe", max(min(x, 12-x) for x in range(13)), 6); v("affront", min(x for x in range(5) if 2*x-5 > 0), 3)
v("pénalty", max(min(50, 90), min(80, 60)), 60); T = nash(np.array([[2,5],[1,5]]), np.array([[3,0],[-2,0]])); v("16", T, [(0, 0), (1, 1)]); v("17", [5.5-4, 10-5.5, 7-4, 10-7], [1.5, 4.5, 3, 3])
X = lambda reg: (0, [(1, [f(3,4)]+([] if reg else [f(1,5)])), (1, [f(-4,-1)]+([] if reg else [f(2,0)]))]); v("18", [un(X(0)), un(X(1))], [(2, 0), (3, 4)])
co = lambda a, b: ((120-2*a+b)/3)**2; v("23", [co(30,30), co(0,30), (120-60+0)/3, 45*45, 2025-900, 1600-1125], [900, 2500, 20, 2025, 1125, 475])
Ph = lambda s, k=3: (0, [(1, [f(6,4), f(10,0)]), (1, [(0, [f(2-k,-1), f(6-k-s,4)]), f(10-k,0)])])
v("24", [un(Ph(0)), un(Ph(2)), un(Ph(3)), un(Ph(4.5)), un(Ph(5))], [(6,4)]*3+[(7,0)]*2); v("24.4", [un(Ph(5, k))[1] == 0 for k in (1, 3.9, 4.1)], [1, 1, 0])
print(ok, "justes,", ko, "écarts")
