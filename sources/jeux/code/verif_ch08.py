# Contrôles numériques du chapitre 8 : python code/verif_ch08.py
import itertools, math, random
from fractions import Fraction as F
ok = ko = 0
def v(nom, a, b, tol=6e-3):
    global ok, ko
    bon = all(abs(x-y) <= tol for x, y in zip(a, b)) and len(a) == len(b) if isinstance(b, (list, tuple)) and b and isinstance(b[0], float) else (abs(a-b) <= tol if isinstance(b, float) else a == b)
    if bon: ok += 1
    else: ko += 1; print("ECART", nom, a, b)
case = lambda P, w: next(B for B in P if w in B)
# fronts tachés
def fronts(vrai, au_moins=1, max_q=12):
    n = len(vrai); E = [w for w in itertools.product((0, 1), repeat=n) if sum(w) >= au_moins]
    sait = lambda w, i: len({x[i] for x in E if all(x[j] == w[j] for j in range(n) if j != i)}) == 1
    for q in range(1, max_q+1):
        m = [sait(vrai, i) for i in range(n)]
        if any(m): return q, m
        E = [w for w in E if not any(sait(w, i) for i in range(n))]
    return None, []
for n in range(2, 6):
    for k in range(1, n+1):
        w = (1,)*k+(0,)*(n-k); v("fronts", fronts(w), (k, [bool(x) for x in w])); v("sans annonce", fronts(w, 0)[0], None)
        for m in range(1, k+1): v("au moins m", fronts(w, m)[0], k-m+1)
# file de chapeaux : première, milieu, dernière (1 = blanc)
E = [w for w in itertools.product((0, 1), repeat=3) if w.count(0) <= 2]
E = [w for w in E if len({x[2] for x in E if x[:2] == w[:2]}) > 1]; E = [w for w in E if len({x[1] for x in E if x[0] == w[0]}) > 1]; v("chapeaux", {w[0] for w in E}, {1})
# étages et chemins
def su(E, Ps): return {w for w in set().union(*Ps[0]) if all(case(P, w) <= E for P in Ps)}
def atteint(w, Ps):
    C = {w}
    while True:
        D = set().union(*(case(P, x) for P in Ps for x in C))
        if D == C: return C
        C = D
P1, P2 = [{1,2,3},{4,5,6},{7,8,9}], [{1,2,3,4},{5,6,7,8},{9}]
def etages(E, Ps, m):
    r = []
    for _ in range(m): E = su(E, Ps); r.append(sorted(E))
    return r
v("neuf", etages(set(range(1, 9)), [P1, P2], 4), [[1,2,3,4,5,6],[1,2,3,4],[1,2,3],[]]); v("atteint", len(atteint(1, [P1, P2])), 9)
Q1, Q2 = [{1,2},{3,4},{5,6}], [{1},{2,3},{4,5},{6}]; v("six", etages(set(range(1, 6)), [Q1, Q2], 5), [[1,2,3,4],[1,2,3],[1,2],[1],[]])
Q3 = [{1},{2,3},{4},{5,6}]; v("coupe", [atteint(1, [Q1, Q3]), atteint(5, [Q1, Q3])], [{1,2,3,4},{5,6}]); v("c2", atteint(1, [[{1,2},{3,4}], [{1},{2},{3,4}]]), {1,2})
# hasard : th. du savoir commun, propriétés, avis, dialogues, paris
random.seed(1)
def partition(n):
    k = [random.randrange(n) for _ in range(n)]; return [B for B in ({i for i in range(n) if k[i] == c} for c in range(n)) if B]
def dialogue(E, w, A, B, p, tours=60):
    R, d = set().union(*A), []
    for t in range(tours):
        P = (A, B)[t % 2]; q = lambda x: F(sum(p[y] for y in case(P, x) & R & E), sum(p[y] for y in case(P, x) & R))
        a = q(w); d.append(a); R = {x for x in R if q(x) == a}
    return d
for _ in range(300):
    n = random.randint(3, 8); A, B = partition(n), partition(n); p = [random.randint(1, 5) for _ in range(n)]; E = {i for i in range(n) if random.random() < .6}; w = random.randrange(n)
    G = set(E)
    for _ in range(2*n): G = su(G, [A, B])
    v("th commun", w in G, atteint(w, [A, B]) <= E)
    K = lambda X: {x for x in range(n) if case(A, x) <= X}; N = set(range(n))-K(E); v("propriétés", (K(K(E)), K(N)), (K(E), N))
    d = dialogue(E, w, A, B, p); v("dialogue", d[-1], d[-2])
    C = atteint(w, [A, B]); g = [random.randint(-5, 5) for _ in range(n)]
    pos = all(sum(p[y]*g[y] for y in case(A, x)) > 0 for x in C); neg = all(sum(p[y]*g[y] for y in case(B, x)) < 0 for x in C); v("pas de pari", pos and neg, False)
u9 = [0]+[1]*9
def dit(E, w, k): return " ".join(map(str, dialogue(E, w, P1, P2, u9, k)))
v("médecins", dit({3,4}, 1, 4), "1/3 1/2 1/3 1/3"); v("obstinés", dit({1,5,9}, 1, 6), "1/3 1/4 1/3 1/4 1/3 1/3"); v("état 5", dit({1,5,9}, 5, 5), "1/3 1/4 1/3 1/2 1/2"); v("état 9", dit({1,5,9}, 9, 3), "1/3 1 1")
v("ensemble", dialogue({1,4}, 1, [{1,2},{3,4}], [{1,3},{2,4}], [0,1,1,1,1], 4), [F(1,2)]*4)
g = [0, 5, -3, 1, -2]; m = lambda B: F(sum(g[x] for x in B), len(B)); v("pari", [m({1,2}), m({3,4}), -m({1}), -m({2,3}), -m({4}), m({1,2,3,4})], [1, F(-1,2), -5, 1, 2, F(1,4)]); v("opinions", [.75*.6-.25, .5-.5*.6], [.2, .2])
# messages
e = .1; P = [.5]+[.5*(1-e)**(t-1)*e for t in range(1, 3000)]
v("somme", sum(P), 1.0); v("moyenne", sum(t*x for t, x in enumerate(P))*2, 10.0); v("sans réponse", P[4]/(P[4]+P[5]), 10/19); v("sans message", P[0]/(P[0]+P[1]), 10/11); v("dix", sum(P[10:])*2, .387); v("trois", sum(P[3:])*2, .81); v("chaîne", [round(x, 3) for x in P[:8]], [.5, .05, .045, .041, .036, .033, .03, .027], 6e-4)
def viennent(g, l, e, n=300):
    p = [.5]+[.5*(1-e)**(t-1)*e for t in range(1, n+1)]; a, r = False, []
    for t in range(n): a = p[t]*(g if a and t else -l)+p[t+1]*g > 0; r.append(a)
    return r
v("personne", [any(viennent(2, 3, x)) for x in (.1, .01, .001)]+[any(viennent(2, 2, .01))], [False]*4); r4 = viennent(4, 3, .1); v("g=4", [r4[0], all(r4[1:])], [False, True]); v("g=4 gain", (.9*4-3)/1.9, .316)
v("un message", [.9*2-.1*3, .99*2-.01*3, .999*2-.001*3, .5*2-.5*3], [1.5, 1.95, 1.995, -.5]); v("confirmation", [.81*2, .81*2-.09*3, .9*2, (.9*2-3)/1.9], [1.62, 1.35, 1.8, -.632])
v("lettres", [2*.9**(n-1)-3*(1-.9**(n-1)) >= 0 for n in (5, 6)], [True, False]); v("ln", math.log(.6)/math.log(.9), 4.85)
E = set(range(1, 40)); A = [{0}]+[{t, t+1} for t in range(1, 40, 2)]; B = [{t, t+1} for t in range(0, 40, 2)]+[{40}]; X = set(range(1, 41)); k = 0
while 7 in (X := su(X, [A, B])): k += 1
v("étages 7", k, 6)
# modèles
v("tiers", [100*(2/3)**k for k in (1, 2, 3)], [66.67, 44.44, 29.63]); v("onze", [(100*(2/3)**12 < 1), (100*(2/3)**11 < 1)], [True, False])
G = {(0,0):(6,6),(0,1):(2,7),(1,0):(7,2),(1,1):(0,0)}; et = {"B":(0,1),"A":(0,0),"A'":(0,0),"D":(1,0)}
for i, P in enumerate(([{"A","A'","B"},{"D"}], [{"A","A'","D"},{"B"}])):
    for B in P:
        def gain(t): return sum(G[(t, et[w][1]) if i == 0 else (et[w][0], t)][i] for w in B)
        s = {et[w][i] for w in B}; v("carrefour", len(s) == 1 and gain(min(s)) >= gain(1-min(s)), True)
v("soirée", [2/3, 2*1/3, 1*2/3, 2*(1/3), 2/9+2/9], [.667, .667, .667, .667, .444]); v("banque", [.7*2-.3*3, .6*2-.4*3], [.5, 0.])
print(ok, "contrôles bons,", ko, "écarts")
