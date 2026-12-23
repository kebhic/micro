"""micro1.py : boîte à outils de « Microéconomie 1 »."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar


def equilibre(D, S, bas, haut):
    """Prix où D(p) = S(p), cherché entre bas et haut."""
    p = brentq(lambda p: D(p) - S(p), bas, haut)
    return {"p": p, "q": D(p)}


def taxe(D, S, t, bas, haut):
    """L'acheteur paie pa, le vendeur garde pa - t."""
    e = equilibre(D, lambda p: S(p - t), bas, haut)
    pa, q = e["p"], e["q"]
    return {"pa": pa, "pv": pa - t, "q": q, "recette": t * q}


def elasticite(f, p, h=1e-5):
    """Élasticité de f au point p, par une petite variation h."""
    return (f(p + h) - f(p - h)) / (2 * h) * p / f(p)


def surplus(PD, PS, q, p):
    """Surplus quand q unités s'échangent au prix p."""
    sc = quad(PD, 0, q)[0] - p * q
    sp = p * q - quad(PS, 0, q)[0]
    return {"SC": sc, "SP": sp, "W": sc + sp}


def perte(PD, PS, q, qopt):
    """Perte sèche : aire entre les deux courbes, de q à qopt."""
    return quad(lambda x: PD(x) - PS(x), q, qopt)[0]


def monopole(PD, C, qmax):
    """Meilleure quantité entre 0 et qmax. Une grille repère d'abord
    la bonne zone, pour ne pas s'arrêter à un maximum local."""
    def profit(q):
        return PD(q) * q - C(q)
    g = np.linspace(0, qmax, 1001)
    k = int(np.argmax(profit(g)))
    zone = (g[max(k - 1, 0)], g[min(k + 1, 1000)])
    r = minimize_scalar(lambda q: -profit(q), bounds=zone,
                        method="bounded", options={"xatol": 1e-9})
    return {"q": r.x, "p": PD(r.x), "profit": profit(r.x)}


def arrondi(d, n=2):
    """Arrondit les valeurs d'un résultat, pour l'affichage."""
    return {k: round(float(v), n) + 0.0 for k, v in d.items()}
