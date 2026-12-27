# Outils d'Économie industrielle. Il faut NumPy et SciPy.
import numpy as np
from scipy.optimize import minimize_scalar


def critique(h, m):                                  # ch. 1
    return h / (h + m)


def places(a, b, t):                                 # ch. 2, trajet t d^2
    l, e = 1 - a - b, (a - b) / 3
    return np.array([t*l*(1 + e), t*l*(1 - e), (3 + a - b) / 6])


def qualites(s1, s2, V=100, N=100):                  # ch. 3
    k = 4*s2 - s1
    p1, p2 = V*s1*(s2 - s1)/k, 2*V*s2*(s2 - s1)/k
    h = (p2 - p1) / (s2 - s1)                        # client qui hésite
    return np.array([p1, p2, N*p1*(h - p1/s1)/V, N*p2*(V - h)/V])


def annonces(b, c, V):                               # ch. 4
    l = np.log((V - c) / b)
    return np.array([l, 1 - np.exp(-l), c + b*l/(1 - np.exp(-l))])


def durable(dates, delta, V=100, N=100):             # ch. 5
    pente, gain = 1., 0.
    for _ in range(dates):                           # on part de la fin
        x = pente / (2*(pente - delta*gain))         # part qui reste
        gain = (1 - x)*pente*x + delta*gain*x**2
        prix = pente * x
        pente = 1 - delta + delta*prix
    return np.array([V*prix, N*V*gain])


def capacite(cout_fixe, A, r):                       # ch. 6
    a = A - r
    K = max(a - 2*np.sqrt(cout_fixe), a/2)
    return np.array([K, K <= (A + r)/3, K*(a - K)])


def guerre(D, perte, M, delta):                      # ch. 7
    return int(np.log((D + perte)/(M + perte)) / np.log(delta) + 1e-9)


def brevet(Q, r, g):                                 # ch. 8
    def perte(z):
        b = z*Q/(r*g)
        return g*b**2/2 - (b*Q + (1 - z)*b**2/2)/r
    z = minimize_scalar(perte, bounds=(0, 1), method="bounded",
                        options={"xatol": 1e-10}).x
    return np.array([-np.log(1 - z)/r, z*Q/(r*g), -perte(z)])


def patience(n, delai=1, croissance=1):              # ch. 9
    return (1 - 1/n)**(1/delai) / croissance


def economie(marge, report):                         # ch. 10
    return marge * report / (1 - report)


def chaine(N, A, c):                                 # ch. 11
    return A - (A - c) / 2**N


def dedit(v, c):                                     # ch. 11
    P = v - c*(v - c)/v
    return np.array([P, P - c/2, c**2/(4*v)])


def menu(c1, c2, nu, A):                             # ch. 12, demande A - p
    p2 = min(c2 + nu/(1 - nu)*(c2 - c1), A)
    return np.array([c1, p2, (c2 - c1)*(A - p2)])
