"""Contrôle des nombres du chapitre 1, « Choisir »."""
import itertools as it, math
from fractions import Fraction as F
n = 0
def ok(a, b, tol=6e-4):
    global n
    a = a if isinstance(a, (list, tuple)) else [a]; b = b if isinstance(b, (list, tuple)) else [b]
    assert len(a) == len(b) and all(x == y if isinstance(y, (str, bool, tuple)) else abs(x-y) <= tol for x, y in zip(a, b)), (a, b)
    n += 1
def menus(k): return [m for r in range(2, k+1) for m in it.combinations(range(k), r)]
def faible(c, M): return not any(a != b and a in N and b in L for a, L in zip(c, M) for b, N in zip(c, M))
for k, t, g in ((3, 24, 6), (4, 20736, 24)):
    M = menus(k); R = list(it.product(*M)); ok(len(R), t); B = {c for c in R if faible(c, M)}; ok(len(B), g)
    ok(B == {tuple(min(m, key=o.index) for m in M) for o in it.permutations(range(k))}, True)
ok(20736/24, 864); ok(math.prod(j**math.comb(5, j) for j in range(2, 6)), 309586821120); ok(24/64, .375)
# grille de la figure : colonnes (ab, bc, ac), lignes abc
col = [c for c in ('aba','abc','aca','acc','bba','bbc','bca','bcc')]
cl = {}
for o in it.permutations('abc'): cl[''.join(min(m, key=o.index) for m in ('ab', 'bc', 'ac')), o[0]] = ''.join(o)
ok(sorted((col.index(a), 'cba'.index(b), t) for (a, b), t in cl.items()) == [(0,2,'abc'),(2,2,'acb'),(3,0,'cab'),(4,1,'bac'),(5,1,'bca'),(7,0,'cba')], True)
# seuils
ok(1.04**10, 1.480); ok((1.09**8, 1.09**9), (1.993, 2.172))
def Mx(A, s): return sorted(x for x in A if not any(y > x+s for y in A))
ok(Mx([14, 11, 13, 10], 1.4999), [13, 14]); ok(Mx([14, 11], 1.4999), [14]); ok(Mx([13, 10], 1.4999), [13]); ok(Mx([8, 10, 11, 13.5], 2), [13.5]); ok(Mx([8, 10, 11], 2), [10, 11])
# majorité
def bat(P, x, y): return sum(p.index(x) < p.index(y) for p in P)*2 > len(P)
P = ['abc', 'bca', 'cab']; ok((bat(P, 'a', 'b'), bat(P, 'b', 'c'), bat(P, 'c', 'a')), (True,)*3)
d = lambda x, y: x if bat(P, x, y) else y
ok((d(d('a', 'b'), 'c'), d(d('b', 'c'), 'a'), d(d('a', 'c'), 'b')), ('c', 'a', 'b'))
O = [''.join(o) for o in it.permutations('abc')]; cyc = sum(len({(x, y) for x, y in ('ab', 'bc', 'ca') if bat(q, x, y)}) in (0, 3) for q in it.product(O, repeat=3)); ok((cyc, cyc/216), (12, .0556))
# unanimité (ex. 12)
u = {x+y for x, y in it.permutations('xyzw', 2) if all(p.index(x) < p.index(y) for p in ('zwxy', 'xyzw'))}; ok(sorted(u) == ['xy', 'zw'], True)
# Luce
def lu(v, A): s = sum(v[x] for x in A); return [v[x]/s for x in A]
v = dict(a=3, b=2, c=1); ok(lu(v, 'abc'), [1/2, 1/3, 1/6]); ok(lu(v, 'ab'), [.6, .4])
for t, r in ((.5, (.867, .117, .016)), (1, (.665, .245, .090)), (5, (.402, .329, .269))): e = [math.exp(k/t) for k in (2, 1, 0)]; ok([x/sum(e) for x in e], r)
ok((math.exp(2), math.e, math.exp(2)+math.e+1), (7.389, 2.718, 11.107))
def pop(v):
    D = {}
    for o in it.permutations(v): 
        r, p = sum(v.values()), F(1)
        for x in o: p *= F(v[x], r); r -= v[x]
        D[''.join(o)] = p
    return D
D = pop(v); ok([float(60*D[o]) for o in O], [20, 10, 15, 5, 6, 4]); tete = lambda D, x, A: float(sum(p for o, p in D.items() if min(A, key=o.index) == x))
for A in ('ab', 'bc', 'ac', 'abc'): ok([tete(D, x, A) for x in A], lu(v, A))
w = dict(a=7, b=1, c=4, d=2); D4 = pop(w)
for A in ('ab', 'bcd', 'acd'): ok([tete(D4, x, A) for x in A], lu(w, A))
Q = {'abc': 4, 'bca': 4, 'cab': 4, 'acb': 1, 'cba': 1, 'bac': 1}; Q = {k: x/15 for k, x in Q.items()}; ok((tete(Q, 'a', 'ab'), tete(Q, 'b', 'bc'), tete(Q, 'c', 'ac')), (.6,)*3)
ok(lu(dict(a=6, b=2, c=1), 'ac')[0], 6/7); ok(lu(dict(a=6, b=2, c=1), 'ab')[0], .75); ok(lu(dict(a=6, b=2, c=1), 'bc')[0], 2/3); ok(2.25/3.25, .692)
ok((140*.6, 140*.4, 90/50, 30/120, 30/80), (84, 56, 1.8, .25, .375)); ok(((.8+.1)/2/.1, (8/9+1/2)/2, 25/11), (4.5, 25/36, 2.273))
C = dict(abc=.4, bca=.4, cab=.2); ok((tete(C, 'a', 'ab'), tete(C, 'b', 'bc'), tete(C, 'c', 'ac'), tete(C, 'a', 'abc'), tete(C, 'b', 'abc'), tete(C, 'c', 'abc')), (.6, .8, .6, .4, .4, .2)); ok(1.5*4*1.5, 9)
ok([sum(o.index(x) < o.index(y) for x, y in ('ab', 'bc', 'ca')) for o in ('abc', 'bca', 'cab', 'acb', 'bac', 'cba')], [2, 2, 2, 1, 1, 1])
print(n, "contrôles sans écart")
