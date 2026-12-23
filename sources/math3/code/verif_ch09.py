"""Mathématiques 3, chapitre 9 : contrôle indépendant des nombres du texte."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, sqrt
from collections import Counter
n_ok = 0
def ok(a, b, tol=0):
    global n_ok
    a, b = (list(v) if isinstance(v, (list, tuple)) else [v] for v in (a, b))
    assert len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b)), (a, b)
    n_ok += len(a)
def atelier(h, a=F(42, 100), b=F(6, 10), t=110):
    q = F(2*h - t, 3), F(2*t - h, 3)
    w = (q[0] - b*t) / (a*h - 2*q[0])
    p = 2*w + 1, w + 2
    x = [a*h*w/p[0], (1-a)*h*w/p[1], b*t/p[0], (1-b)*t/p[1]]
    ok([x[0]+x[2], x[1]+x[3]], q)
    return w, x
w, x = atelier(100); ok(w, 2); ok(x, [F(168, 10), 29, F(132, 10), 11])
ok(atelier(100, b=F(8, 10))[0], F(29, 9))
w, x = atelier(120); ok(w, F(5, 8)); ok(x, [14, F(116, 7), F(88, 3), F(352, 21)])
w, x = atelier(90); ok(w, 4.81, .005); ok(x[:2], [17.1, 36.9], .05)
for h in (85, 90, 100, 120, 140): ok(atelier(h)[0], F(308 - 2*h) / (F(274, 100)*h - 220))
ok(atelier(100, F(31, 100), F(8, 10))[1][:2], [F(124, 10), F(345, 10)]); ok(atelier(100, F(2, 10), 1)[0], 2)
ok(5*F(130, 3) + 4*F(100, 3), 350)
# économie à quatre biens
M = [[5, 4, 3, 2], [2, 3, 4, 5], [2, 2, 2, 2], [1, 1, 1, 1]]
mul = lambda k: [sum(F(m, 10)*v for m, v in zip(l, k)) for l in M]
ok(mul([4, 3, 2, 1]), [4, 3, 2, 1]); ok(mul([F(1, 4)]*4), [F(35, 100), F(35, 100), F(1, 5), F(1, 10)])
ok(mul([0, 1, 0, 1]), [F(6, 10), F(8, 10), F(4, 10), F(2, 10)]); ok(mul([0, 0, 1, 1]), [F(5, 10), F(9, 10), F(4, 10), F(2, 10)])
p1 = F(36, 100) / F(975, 1000); ok([p1, F(7, 10) - p1], [.369, .331], .0005)
# découpage : nombre de pièces, parois à une ou deux pièces
def pieces(n, N):
    R = []
    for v in product(range(N+1), repeat=n):
        if sum(v) != N: continue
        for o in permutations(range(n-1)):
            c, u = [v], list(v)
            for j in o: u[j] -= 1; u[j+1] += 1; c.append(tuple(u))
            if min(map(min, c)) >= 0: R.append(c)
    return R
for n, N in ((2, 5), (3, 4), (4, 2), (4, 4), (5, 3)):
    P = pieces(n, N); C = Counter(frozenset(c[:i]+c[i+1:]) for c in P for i in range(n))
    ok(len(P), N**(n-1)); ok(len({v for c in P for v in c}), comb(N+n-1, n-1))
    for f, k in C.items(): ok(k, 1 if any(all(v[i] == 0 for v in f) for i in range(n)) else 2)
couleur = lambda k: next((i for i in range(4) if mul(k)[i] < k[i]), None)
ok(sum(len({couleur(v) for v in c}) == 4 for c in pieces(4, 2)), 1)
premiere = lambda k: next(i for i, v in enumerate(k) if v)
for n, N in ((3, 3), (4, 3), (5, 2)): ok(sum(len({premiere(v) for v in c}) == n for c in pieces(n, N)), 1)
# jeux
ok([.25**(n/(n-1)) for n in (2, 3, 10)], [.063, .125, .214], .0006)
ok([1 - sqrt(3)/2, (sqrt(3)/2)**3], [.134, .65], .0006)
ok([120 - 75, 25*25, 120 - 50], [45, 625, 70]); ok(F(120+60, 4), 45)
ok(F(2, 3)*F(1, 3)*2, F(4, 9))
# production
p = 2; l = p**2; ok([l, 2*p, 2*p*p - l, 12 - F(12 + l, 2)], [4, 4, 4, l])
ok([F(7, 10)*100/2, F(3, 10)*100, 70+30, 35+60], [35, 30, 100, 95])
# trois équilibres
r = F(2, 7)
for t in (F(1, 2), 1, 2):
    P = t**3; ok(t + 2 + r*P - t*t, 2 + r); ok((2*P + r - t)/P + F(1, t), 2 + r); assert 2*P + r - t > 0
print(n_ok, "nombres contrôlés, 0 écart")
