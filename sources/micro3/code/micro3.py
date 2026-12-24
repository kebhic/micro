# Boîte à outils de « Microéconomie avancée » (NumPy, SciPy)
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

# --- Retrouver les goûts : une ligne par ticket ---
def ecarts(p, x):
    p, x = np.array(p, float), np.array(x, float)
    return p @ x.T - (p * x).sum(1)[:, None]

def mene(a):                                # relations directes, puis chaînes
    R = a <= 1e-9
    for k in range(len(a)):
        R = R | (R[:, [k]] & R[[k], :])
    return R

def generalise(p, x):                       # l'axiome généralisé
    a = ecarts(p, x)
    return not (mene(a) & (a.T < -1e-9)).any()

def afriat(p, x):                           # un niveau, un poids par ticket
    assert generalise(p, x), "aucune utilité n'explique ces achats"
    a = ecarts(p, x); R = mene(a); reste = list(range(len(a))); groupes = []
    while reste:
        for t in reste:
            E = [s for s in reste if R[t, s]]
            if all(R[s, t] for s in E):
                groupes.insert(0, E)
                reste = [s for s in reste if s not in E]
                break
    U, l, haut = np.zeros(len(a)), np.ones(len(a)), []
    for E in groupes:
        if haut:
            U[E] = min(U[s] + l[s] * a[s, t] for s in haut for t in E)
            for t in E:
                l[t] = max([1] + [(U[s] - U[t]) / a[t, s] for s in haut])
        haut = haut + E
    return U, l

# --- Décider dans le risque : utilité d'aversion relative r ---
def certain(x, p, r):                       # équivalent certain
    x, p = np.array(x, float), np.array(p, float)
    if r == 1:
        return np.exp(p @ np.log(x))
    return (p @ x**(1 - r))**(1 / (1 - r))

def couvrir(w, perte, p, q, r):             # q : prix d'un dinar couvert
    f = lambda z: -certain([w - perte + (1 - q) * z, w - q * z],
                           [p, 1 - p], r)
    return minimize_scalar(f, bounds=(0, perte), method="bounded",
                           options=dict(xatol=1e-7)).x

def comparer(x, p, y, q):                   # la loi (x, p) domine-t-elle ?
    x, p, y, q = (np.array(v, float) for v in (x, p, y, q))
    t = np.unique(np.append(x, y))
    F = lambda x, p: np.array([p[x <= s].sum() for s in t])
    S = lambda x, p: np.array([p @ np.maximum(s - x, 0) for s in t])
    if (F(x, p) <= F(y, q) + 1e-12).all():
        return 1
    return 2 if (S(x, p) <= S(y, q) + 1e-9).all() else 0

def pire(f, C):                             # une probabilité par ligne de C
    return (np.array(C, float) @ np.array(f, float)).min()

# --- Partager : une famille par ligne, un état par colonne ; ln ---
def partage(w, P):
    w, P = np.array(w, float), np.array(P, float)
    q = np.ones(w.shape[1]) / w.shape[1]
    for _ in range(5000):                   # prix = dépense / ressources
        q = (P * (w @ q)[:, None]).sum(0) / w.sum(0); q = q / q.sum()
    return q, P * (w @ q)[:, None] / q

def arbre(S, u, d, r, n, gain):             # prix de gain(S final)
    pt = (1 + r - d) / (u - d); k = np.arange(n + 1)
    V = gain(S * u**k * d**(n - k))
    for _ in range(n):
        V = (pt * V[1:] + (1 - pt) * V[:-1]) / (1 + r)
    return float(V[0])

# --- L'information et l'intérêt commun ---
def dons(m, k=1, public=0):                 # utilité ln x + (1/k) ln G
    m = np.array(m, float)
    f = lambda G: public + np.maximum(m - k * G, 0).sum() - G
    G = brentq(f, 1e-9, m.sum() + public + 1)
    return G, np.maximum(m - k * G, 0)

def clarke(v):                              # v : valeurs nettes annoncées
    v = np.array(v, float); d = v.sum() >= 0; autres = v.sum() - v
    return int(d), np.maximum(autres, 0) - autres * d + 0.

def menu(theta, n, cout):                   # utilité theta q - q^2 / 2
    theta, n = np.array(theta, float), np.array(n, float)
    ecart = np.append(np.diff(theta), 0)
    psi = theta - ecart * (n[::-1].cumsum()[::-1] - n) / n
    blocs = [[i] for i in range(len(n))]
    moyenne = lambda b: n[b] @ psi[b] / n[b].sum()
    i = 0
    while i < len(blocs) - 1:               # regrouper les voisins renversés
        if moyenne(blocs[i]) > moyenne(blocs[i + 1]):
            blocs[i] += blocs.pop(i + 1); i = max(i - 1, 0)
        else:
            i += 1
    q = np.concatenate([[max(moyenne(b) - cout, 0)] * len(b) for b in blocs])
    rente = np.append(0, (ecart * q)[:-1].cumsum())
    paie = theta * q - q**2 / 2 - rente
    return q, paie, float(n @ (paie - cout * q))

def recette(n, r=0):                        # valeurs de 0 à 100
    f = lambda v: (2 * v - 100) * n * (v / 100)**(n - 1) / 100
    return quad(f, r, 100)[0]

def contrat(p, q, e, U):                    # p avec effort, q sans ; sqrt(w)
    p, q = np.array(p, float), np.array(q, float)
    l = 1 - q / p; info = p @ l**2
    u = U + e + e / info * l
    assert (u >= 0).all(), "une utilité serait négative"
    return u**2, e**2 / info

def part(theta, k, r, sigma):               # fixe et part de la production
    b = theta**2 / (theta**2 + r * k * sigma**2)
    return b, b * theta / k, b * theta**2 / (2 * k)
