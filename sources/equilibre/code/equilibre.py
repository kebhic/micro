# Boîte à outils : une fonction par chapitre (NumPy)
from itertools import combinations
import numpy as np


def chaine(M):                     # ch. 1 : M[h, k] = h dépend de k ?
    A = np.array(M, bool) | np.eye(len(M), dtype=bool)
    for _ in M:
        A = A.astype(int) @ A.astype(int) > 0
    return bool(A.all())


def alignes(a, b, c):              # ch. 2 : trois partages alignés ?
    return bool(abs(np.linalg.det([a, b, c])) < 1e-9)


def montee(V):                     # ch. 3 : V[famille, maison], entiers
    V = np.array(V)
    q, J = np.zeros(V.shape[1], int), range(V.shape[1])
    while True:
        G = V - q
        M = np.maximum(G.max(1), 0)
        aime = [set(np.flatnonzero(g == m)) for g, m in zip(G, M)]
        trop = [s for k in range(1, len(J) + 1)
                for s in combinations(J, k)
                if sum(m > 0 and a <= set(s)
                       for a, m in zip(aime, M)) > k]
        if not trop:
            return q
        q[list(trop[0])] += 1


def coeur(r):                      # ch. 4 : le moins que A accepte
    s = np.sqrt((r - 1) / r)
    return 10 * s / (1 + s)


def geant(r):                      # ch. 5 : le plus que garde un petit
    return 10 / (1 + np.sqrt(1 - 1 / r))


def compter(r, s):                 # ch. 6 : prix d'équilibre du blé
    t = np.roots([s, -1, 1, -r])
    t = t[abs(t.imag) < 1e-7].real
    return np.sort(t[t > 0]) ** 3


def don(S, D, m, c, cA, cB):       # ch. 7 : A donne 1 à B ; autres j
    m, c = np.array(m), np.array(c)
    return -(S + m @ (c - cB)) / D, (S + m @ (c - cA)) / D


def crieur(z, q, pas, n):          # ch. 8 : n annonces
    suite = [q]
    for _ in range(n):
        suite.append(suite[-1] + pas * z(suite[-1]))
    return np.array(suite)


def debreu(z, p, theta):           # ch. 9 : ligne i = échange de i
    p = np.array(p) / np.linalg.norm(p)
    beta = np.array(z) + theta * p
    return beta[:, None] * (np.eye(len(p)) - np.outer(p, p))


def patience(s, beta, t):          # ch. 10 : part de chacun, date t
    s, beta = np.array(s), np.array(beta)
    a = s * (1 - beta) * beta ** t
    return a / a.sum()


def limite(K):                     # ch. 11 : prix du blé, part de A
    return (5 + K) / (3 + K), 1 / 2 + 1 / (4 + K)


def feuille(v, y, o, n):           # ch. 12 : valeurs du papier
    suite = [v]
    for _ in range(n):
        suite.append(o * suite[-1] / (y - 2 * suite[-1]))
    return np.array(suite)
