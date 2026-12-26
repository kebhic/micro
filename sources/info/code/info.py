# Boîte à outils de « Économie de l'information », avec NumPy et SciPy.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

def racine(f, a, b):
    return brentq(f, a, b, xtol=1e-13)

# --- Chapitres 1 à 3 : ce que vaut une information
# g : actes x états ; s : états x signaux
def source_vaut(g, p, s):
    g, p, s = np.array(g, float), np.array(p, float), np.array(s, float)
    return (g @ (p[:, None] * s)).max(axis=0).sum() - (g @ p).max()

def reserve(F, cout, haut=1000):           # F : part des prix sous p
    G = lambda x: quad(F, 0, x, limit=2000)[0]
    return racine(lambda x: G(x) - cout, 0, haut)

def persuader(seuils, gains, p, pas=1000):    # gains en escalier
    q = np.unique(np.concatenate([np.arange(pas + 1) / pas, seuils]))
    u = np.array([0, *gains], float)[np.searchsorted(seuils, q + 1e-12)]
    haut, mieux = q >= p, None
    for a, ua in zip(q[q <= p], u[q <= p]):   # couper l'avis p en deux avis
        ecart = np.where(q[haut] > a, q[haut] - a, 1)
        m = np.where(q[haut] > a, (p - a) / ecart, 1)
        v = m * u[haut] + (1 - m) * ua; j = v.argmax()
        if mieux is None or v[j] > mieux[0] + 1e-12:
            mieux = np.array([v[j], a, q[haut][j], m[j]])
    return mieux                     # gain, avis bas, avis haut, sa chance

# --- Chapitres 4 à 7 : ce que l'un sait et que l'autre ignore
def vider(theta, v, n=None):               # n : quantités
    theta, v = np.array(theta, float), np.array(v, float)
    n = np.ones(len(theta)) if n is None else np.array(n, float)
    o = theta.argsort(); theta = theta[o]
    prix = (n * v)[o].cumsum() / n[o].cumsum()
    suivant = np.append(theta[1:], np.inf)
    return prix[(theta <= prix + 1e-9) & (prix < suivant - 1e-9)]

def silence(theta, cout=0, preuve=1):      # à chances égales
    theta = np.array(theta, float); s = m = theta.mean()
    while True:
        tait = theta <= s + cout + 1e-12
        t = ((1 - preuve) * m + preuve * (theta * tait).mean()) / (
            (1 - preuve) + preuve * tait.mean())
        if abs(t - s) < 1e-9: return t
        s = t

def trier(p, q, W, D, u=np.sqrt):          # p : prudents ; q : exposés
    V = lambda r, a, b: (1 - r) * u(a) + r * u(b)
    contrat = lambda a, r: (W - r * D - (1 - r) * a) / r   # juste prix
    a = racine(lambda a: V(q, a, contrat(a, p)) - u(W - q * D), W - p * D,
               min(W, (W - p * D) / (1 - p) - 1e-12))
    b = contrat(a, p); U = V(p, a, b)
    def commun(h):
        r = (1 - h) * p + h * q
        haut = min(W, (W - r * D) / (1 - r) - 1e-12)       # garder b >= 0
        return -minimize_scalar(
            lambda a: -V(p, a, contrat(a, r)), method="bounded",
            bounds=(W - r * D, haut), options={"xatol": 1e-10}).fun
    seuil = racine(lambda h: commun(h) - U, 1e-6, 1 - 1e-6)
    return np.array([a, b, 1 - (a - b) / D, U, seuil])

def obliger(w, c):                         # deux droites : ordonnée, pente
    S = lambda t: (w[0] - c[0]) * t + (w[1] - c[1]) * t**2 / 2
    def arret(pente):                      # où w passe sous le coût
        if pente >= 0: return float(w[0] >= c[0])
        return min(max((w[0] - c[0]) / -pente, 0), 1)
    marche = arret(w[1] - c[1] / 2)        # coût moyen
    mieux = arret(w[1] - c[1])             # coût du dernier
    if w[1] >= c[1]: mieux = float(S(1) > 0)
    return np.array([marche, mieux, S(marche), S(mieux), S(1)])

# --- Chapitres 8 à 10 : ce que l'on fait sans être vu
def soin(e, p, q, W, D, u=np.sqrt, phi=np.square):
    g = e / (q - p); m = W - p * D
    K = lambda M: (1 - p) * phi(M + p * g) + p * phi(M - (1 - p) * g)
    M = racine(lambda M: K(M) - m, u(W - D), u(W))
    a, b = phi(M + p * g), phi(M - (1 - p) * g)
    return np.array([a, b, a - b, M - e, M - e > u(W - q * D)])

def preter(X, p, part):                    # à quelle somme R prêter ?
    X, p, part = (np.array(z, float) for z in (X, p, part))
    B = lambda R: R * (part * p)[X >= R].sum() / part[X >= R].sum()
    R = np.unique(X); b = np.array([B(r) for r in R]); i = b.argmax()
    return np.array([R[i], b[i], part[X >= R[i]].sum()])

def chomage(y, b, e, d, s, rho):
    u = s * e / d / (y - b - e - rho * e / d)
    if not 0 < u < 1: return np.array([1, np.nan, np.nan])
    return np.array([u, b + e + e / d * (rho + s / u), 1 / (s / u - s)])

# --- Chapitres 11 et 12 : l'information de tous
def deux_prix(mu, pi=0.5, bas=80, haut=120):
    f = lambda x: bas + (haut - bas) * pi * x / (pi * x + (1 - pi) * (1 - x))
    return np.array([f((1 + mu) / 2), f((1 - mu) / 2)])

def informes(cout, bas=80, haut=120):      # part informée
    return max(0, 1 - 2 * cout / (haut - bas))

def foule(N, isoles=0, p=2/3):             # chance de bien choisir, par rang
    k = np.arange(-N, N + 1); loi = (k == 0).astype(float); bon = []
    for i in range(1, N + 1):
        parle = (i <= isoles) | (abs(k) < 2); bouge = loi * parle
        bon.append((loi * np.where(parle, p, k > 0)).sum())
        loi = (loi * ~parle + p * np.append(0, bouge[:-1])
               + (1 - p) * np.append(bouge[1:], 0))
    return np.array(bon)
