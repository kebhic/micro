# Boîte à outils de « Théorie des jeux », en Python (NumPy et SciPy).
# Un jeu à deux : A, les gains du premier (lignes) ;
# B, ceux du second (colonnes).
# Les choix, les types et les joueurs se comptent à partir de 0.
from itertools import combinations, product
from math import factorial, inf
import numpy as np
from scipy.optimize import linprog, minimize_scalar, brentq

petit = 1e-9
def arrondi(x, k=6): return np.round(np.asarray(x, float), k) + 0.0

# --- Programme linéaire : le plus grand c.x, avec A x <= b, x >= 0
def programme(c, A, b):
    r = linprog(-np.asarray(c, float), A_ub=A, b_ub=b)
    if r.status: raise ValueError("pas de solution")
    return -r.fun, r.x, -r.ineqlin.marginals

# --- Chapitres 1 à 4 : décider en même temps
def valeur(A):                             # jeu à somme nulle : V, x, y
    A = np.array(A, float); k = 1 - A.min(); m, n = A.shape
    g, y, x = programme(np.ones(n), A + k, np.ones(m))
    return float(arrondi(1/g - k)), arrondi(x/g), arrondi(y/g)

def domine(M, s):                          # la ligne s, par un mélange ?
    M = np.array(M, float)
    return len(M) > 1 and valeur(np.delete(M, s, 0) - M[s])[0] > petit

def eliminer(A, B):                        # ce qui reste : lignes, colonnes
    A, B = np.array(A, float), np.array(B, float)
    I, J = list(range(A.shape[0])), list(range(A.shape[1]))
    while True:
        M, N = A[np.ix_(I, J)], B[np.ix_(I, J)].T
        k = next((s for s in range(len(I)) if domine(M, s)), None)
        l = next((s for s in range(len(J)) if domine(N, s)), None)
        if k is None and l is None: return I, J
        if k is not None: del I[k]
        else: del J[l]

def purs(A, B):                            # équilibres sans hasard
    A, B = np.array(A, float), np.array(B, float)
    ok = (A >= A.max(0) - petit) & (B >= B.max(1, keepdims=True) - petit)
    return [tuple(map(int, e)) for e in np.argwhere(ok)]

def egaliser(M, I, J):                     # chances sur J, à gains égaux
    n = len(J); E = np.zeros((n + 1, n + 1))
    E[:n, :n] = M[np.ix_(I, J)]; E[:n, n] = -1; E[n, :n] = 1
    if abs(np.linalg.det(E)) < petit: return None
    z = np.linalg.solve(E, np.r_[np.zeros(n), 1]); y = np.zeros(M.shape[1])
    y[list(J)] = z[:n]
    return None if z[:n].min() <= petit else (y, z[n])

def equilibres(A, B):                      # liste de couples (x, y)
    A, B = np.array(A, float), np.array(B, float); L = []
    for n in range(1, min(A.shape) + 1):
        for I in combinations(range(A.shape[0]), n):
            for J in combinations(range(A.shape[1]), n):
                p, q = egaliser(A, I, J), egaliser(B.T, J, I)
                if p is None or q is None: continue
                if ((A @ p[0]).max() <= p[1] + petit
                        and (q[0] @ B).max() <= q[1] + petit):
                    L.append((arrondi(q[0]), arrondi(p[0])))
    return L

def correle(A, B, poids=(1, 1)):           # meilleur équilibre corrélé
    A, B = np.array(A, float), np.array(B, float); m, n = A.shape; L = []
    for i in range(m):
        for k in range(m):
            if k != i:
                M = np.zeros((m, n)); M[i] = A[k] - A[i]; L.append(M.ravel())
    for j in range(n):
        for k in range(n):
            if k != j:
                M = np.zeros((m, n)); M[:, j] = B[:, k] - B[:, j]
                L.append(M.ravel())
    G = poids[0]*A + poids[1]*B; G = G - G.min() + 1
    x = programme(G.ravel(), np.vstack([L, np.ones(m*n)]),
                  np.r_[np.zeros(len(L)), 1])[1].reshape(m, n)
    return arrondi(x), arrondi([(x*A).sum(), (x*B).sum()])

# --- Chapitres 5 à 7 : le temps
def fin(*gains): return gains
def noeud(joueur, **choix): return joueur, choix
def remonter(a):                           # arbre résolu par la fin
    if not isinstance(a[-1], dict): return a, []
    joueur, choix = a
    r = {c: remonter(b) for c, b in choix.items()}
    c = max(r, key=lambda c: r[c][0][joueur - 1])
    return r[c][0], [c] + r[c][1]

def tient(jouer, suite, d, A, B):          # règle à états : écart unique
    A, B = np.array(A, float), np.array(B, float); n = len(jouer)
    M = np.eye(n); g = np.zeros((n, 2))
    for e, (x, y) in enumerate(jouer):
        M[e, suite(e, x, y)] -= d; g[e] = A[x, y], B[x, y]
    V = np.linalg.solve(M, (1 - d)*g); ok = True
    for e, (x, y) in enumerate(jouer):
        ok &= all((1 - d)*A[t, y] + d*V[suite(e, t, y), 0] <= V[e, 0] + petit
                  for t in range(A.shape[0]))
        ok &= all((1 - d)*B[x, t] + d*V[suite(e, x, t), 1] <= V[e, 1] + petit
                  for t in range(A.shape[1]))
    return bool(ok), V

def partage_nash(u1, u2, d=(0, 0), M=100):
    bas = 0 if u1(0) >= d[0] else brentq(lambda x: u1(x) - d[0], 0, M)
    haut = M if u2(0) >= d[1] else brentq(lambda x: u2(M - x) - d[1], 0, M)
    P = lambda x: -(u1(x) - d[0])*(u2(M - x) - d[1])
    return float(minimize_scalar(P, bounds=(bas, haut), method="bounded",
                                 options={"xatol": petit}).x)

def offres(d1, d2, n=inf, M=100):          # part de qui parle d'abord
    if n == inf: return M*(1 - d2)/(1 - d1*d2)
    x = M                                  # la dernière offre prend tout
    for k in range(n - 1, 0, -1): x = M - (d2 if k % 2 else d1)*x
    return x

# --- Chapitres 8 à 10 : ce que l'on ne sait pas
def case(P, w): return next(b for b in P if w in b)
def etages(E, partitions, m):              # états où E est su à m étages
    tous = set().union(*partitions[0]); E = set(E)
    for _ in range(m):
        E = {w for w in tous if all(case(P, w) <= E for P in partitions)}
    return E

def atteint(w, partitions):                # C(w), de case en case
    C = {w}
    while True:
        D = set().union(*(case(P, x) for P in partitions for x in C))
        if D == C: return C
        C = D

def bayes(U1, U2, p):                      # U[t1, t2, choix 1, choix 2]
    U1, U2, p = np.array(U1, float), np.array(U2, float), np.array(p, float)
    a, b, m, n = U1.shape                  # une ligne par plan du premier
    X = list(product(range(m), repeat=a))
    Y = list(product(range(n), repeat=b))
    G = [np.array([[sum(p[s, t]*U[s, t, x[s], y[t]] for s in range(a)
                        for t in range(b)) for y in Y] for x in X])
         for U in (U1, U2)]
    return G[0], G[1], X, Y

def signal(U, W, p):                       # U, W[type, geste, réponse]
    U, W, p = np.array(U, float), np.array(W, float), np.array(p, float)
    a, b, c = U.shape; L = []
    for s in product(range(b), repeat=a):
        for r in product(range(c), repeat=b):
            ok = all(U[t, g, r[g]] <= U[t, s[t], r[s[t]]] + petit
                     for t in range(a) for g in range(b))
            for g in range(b):             # la réponse suit d'une croyance
                G = W[:, g, :].T; ici = np.array(s) == g
                if ici.any():
                    m = G @ (p*ici); ok = ok and m[r[g]] >= m.max() - petit
                else: ok = ok and not domine(G, r[g])
            if ok: L.append((s, r))
    return L

# --- Chapitres 11 et 12 : apprendre, s'associer
def repliquer(A, x, duree, h=0.01):
    A, x = np.array(A, float), np.array(x, float)
    def f(x): u = A @ x; return x*(u - x @ u)
    for _ in range(round(duree/h)):
        a = f(x); b = f(x + h/2*a); c = f(x + h/2*b); d = f(x + h*c)
        x = x + h/6*(a + 2*b + 2*c + d)
    return x

def regrets(A, T):                         # somme nulle : choix moyens
    A = np.array(A, float)
    def suivre(g):
        r = np.maximum(g, 0)
        return r/r.sum() if r.sum() > 0 else np.eye(len(r))[0]
    G = np.zeros(A.shape[0]); X = G.copy()
    H = np.zeros(A.shape[1]); Y = H.copy()
    for _ in range(T):
        x, y = suivre(G), suivre(H); v = x @ A @ y
        G = G + A @ y - v; H = H + v - x @ A; X += x; Y += y
    return X/T, Y/T, float(max(G.max(), H.max(), 0)/T)

def groupes(n): return [S for k in range(1, n + 1)
                        for S in combinations(range(n), k)]
def coeur(n, v):                           # ce qu'il faudrait, pour tenir
    L = groupes(n); A = [[float(i in S) for S in L] for i in range(n)]
    g, _, x = programme([v(S) for S in L], A, np.ones(n))
    g = float(arrondi(g))
    return g > round(v(tuple(range(n))), 6), g, arrondi(x)

def shapley(n, v):
    phi = np.zeros(n)
    for S in [()] + groupes(n):
        s = len(S)
        for i in set(range(n)) - set(S):
            phi[i] += (factorial(s)*factorial(n - 1 - s)/factorial(n)
                       * (v(tuple(sorted(S + (i,)))) - v(S)))
    return arrondi(phi)
