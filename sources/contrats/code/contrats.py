# Outils de Théorie des contrats. NumPy suffit.
import numpy as np

def effort(p, c, a, U=0):                         # ch. 1, utilité racine
    p, c = np.array(p, float), np.array(c, float)
    b = np.arange(len(p)) != a                    # a se compte depuis 0
    e = (c[a] - c[b]) / (p[a] - p[b])             # un écart par tentation
    g = max([0, *e[p[b] < p[a]]])
    G = min([np.inf, *e[p[b] > p[a]]])
    possible = g <= G and U + c[a] >= p[a] * g
    cout = (U + c[a])**2 + p[a] * (1 - p[a]) * g**2
    return g, cout if possible else np.inf

def dette(d, haut=100, bas=20, peine=50):         # ch. 2
    e = min(1, max(0, (haut - max(d, bas)) / (2 * peine)))
    return e, min(d, bas) + e * (d - min(d, bas))

def garantie(part, m, peine):                     # ch. 3
    part = np.asarray(part, float)
    return np.maximum(0, (1 - part) * (m - peine / part))

def equipe(n):                                    # ch. 4
    return 2 / n - 1 / n**2

def sabotage(w, v, k):                            # ch. 5, k > 1
    g = v * (k - 1) / (k + 1)
    return 2 * w * g, g, g / k

def fenetre(c, chance, kappa, f):                 # ch. 6
    r = kappa * c / chance
    return c / chance, r, r <= f

def secret(s, n):                                 # ch. 7
    return s * sum(1 / t for t in range(1, n + 1))

def carriere(rho, n):                             # ch. 8
    poids = 1 / (rho + np.arange(1, n))
    return np.append(np.cumsum(poids[::-1])[::-1], 0)

def cache(jours, rente, E):                       # ch. 9
    return max(0, jours - 1 - int(E / rente + 1e-9))

def parole(delta, c, S, ailleurs=0):              # ch. 10
    return c <= delta / (1 - delta) * (S - ailleurs) + 1e-9

def moule(part, a, ailleurs=0):                   # ch. 11
    x = ailleurs + part * (a - ailleurs)
    return x, a * x - x**2 / 2

def apport(I, X, p, q, B, n=1):                   # ch. 12, pour n projets
    return n * (I - p * X + B / (1 - (q / p)**n))
