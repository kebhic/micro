"""Contrôles du chapitre 8, « Mettre en commun ». Lancer : python code/verif_ch08.py"""
import numpy as np
from math import log, exp, sqrt, comb
from scipy.optimize import brentq
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    bon = np.allclose(a, b, atol=tol); ok += bon; ko += not bon
    if not bon: print("ÉCART", nom, np.round(a, 5), b)
ec = lambda c, p: exp(np.dot(p, np.log(c)))
def equilibre(w, P):                                    # logarithmes ; P : une ligne de probabilités par personne
    w, P = np.array(w, float), np.array(P, float); W = w.sum(0); n = len(W)
    M = (P.T @ w)/W[:, None]                            # q = M q
    val, vec = np.linalg.eig(M); q = np.real(vec[:, np.argmin(abs(val-1))]); q = q/q.sum()
    R = w @ q; return q, R, P*R[:, None]/q
p = np.array([.6, .4]); A, B = np.array([900, 300]), np.array([300, 500])
v("totaux", [*(A+B), p@A, p@B, p@(A+B)], [1200, 800, 660, 380, 1040])
v("EC seuls", [ec(A, p), ec(B, p)], [580, 368], .5); v("échange à la main", [ec([800, 400], p), ec([400, 400], p)], [606, 400], .5)
q, R, c = equilibre([A, B], [p, p]); v("équilibre", [*q, *R, *c.ravel()], [.5, .5, 600, 400, 720, 480, 480, 320]); v("EC", [ec(c[0], p), ec(c[1], p)], [612, 408], .3)
T = ec(A+B, p); v("parts possibles", [T, ec(A, p)/T, 1-ec(B, p)/T], [1020, .568, .639], .5e-3*1000 if 0 else .4); v("parts précises", [ec(A, p)/T, 1-ec(B, p)/T], [.568, .639], 5e-4)
v("densité", q/p, [.833, 1.25], 5e-4); v("valeurs", [q@A, q@B], [600, 400])
v("exponentielles", 800*np.array([500, 250, 250])/1000, [400, 200, 200])
s = -10+sqrt(1300); v("racine-log", [400+20*20, s*s, 20*s], [800, 679, 521], .5); v("part racine", [(s*s-400)/400, 800/1200], [.70, .667], 5e-3)
def bin_ec(n): return exp(sum(comb(n, k)/2**n*log(300+400*k/n) for k in range(n+1)))
v("mutuelle EC", [bin_ec(n) for n in (1, 2, 4, 25, 100)], [458.3, 478.7, 489.6, 498.4, 499.6], .06); v("écarts types", [200/sqrt(n) for n in (1, 2, 4, 25, 100)], [200, 141.4, 100, 40, 20], .05)
sd = lambda n: 200*sqrt((1+(n-1)*.25)/n); v("risque commun", [sd(n) for n in (1, 2, 4, 25, 100)], [200, 158.1, 132.3, 105.8, 101.5], .05)
q2, R2, c2 = equilibre([[100, 100], [100, 100]], [[.7, .3], [.4, .6]]); v("Karim et Lina", [*q2, *c2.ravel()], [.55, .45, 127.3, 66.7, 72.7, 133.3], .05)
seuil = lambda h, b: (lambda g, l: g/(g+l))(log(h/((h+b)/2)), log((h+b)/2)-.5*log(h*b)); v("seuils", [seuil(800, 200), seuil(700, 300), seuil(900, 100)], [.678, .794, .535], 5e-4); v("0,470 et 0,223", [log(1.6), log(1.25)], [.470, .223], 5e-4)
# exercices
v("ex5", ec([800, 200], [.5, .5]), 400); v("ex7", 400*np.array([.3, .2, .5]), [120, 80, 200])
pr = lambda T: -T*log(.5*exp(-600/T)+.5*exp(400/T)); v("ex8", [pr(500), pr(2000), pr(2000)/4], [-116.9, 38.1, 9.5], .06)
v("ex9", [200/sqrt(64), .75/(.3025-.25), sd(14) > 110, sd(15) < 110], [25, 14.29, 1, 1], .005)
v("ex10", [.5*.002*40000, .5*.002*4000], [40, 4]); v("ex11", [200000/4, .5*.002*40000, .5*.002*160000, .5*200000/1000], [50000, 40, 160, 100])
v("ex12", [sqrt(30000), sqrt(10000+30000/25)], [173.2, 105.8], .05)
q3, R3, c3 = equilibre([[800, 1e-9], [1e-9, 400]], [[.5, .5]]*2); v("ex13", [*q3, *c3.ravel()], [1/3, 2/3, 400, 200, 400, 200], 1e-4); v("ex14", [q@[160, 60], p@[160, 60]], [110, 120])
v("ex15", np.dot([.7, .3], [100, 500]), 220); d = .6*exp(-.4); v("ex16", [exp(-.4), d/(d+.4)], [.670, .5014], 5e-4)
q4, R4, c4 = equilibre([[300, 300], [100, 100]], [[.7, .3], [.4, .6]]); v("ex17", q4[1], .375); q5, *_ = equilibre([[100, 100], [300, 300]], [[.7, .3], [.4, .6]]); v("c6", q5[1], .525)
v("ex20", [.7*900+.3*500, .7*900+.3*50], [780, 645])
g = lambda t: 1.5*(.5*log((800-t)*(200+t))-log(400))-log(800/(800-t)); v("ex22 bout", g(300) < 0, 1); t = brentq(g, 100, 299); v("ex22", [t, 800-t, 200+t], [round(t), 800-round(t), 200+round(t)], .5); v("ex22 EC", [t, sqrt((800-t)*(200+t))], [215, 493], .5)
P = np.array([.5, .3, .2]); F = np.array([[600, 400, 200], [300, 300, 300], [300, 200, 100]]); q6, R6, c6 = equilibre(F, [P]*3)
v("ex24 prix", q6*13, [5, 4, 4]); v("ex24 parts", c6, [[540, 405, 270], [390, 292.5, 195], [270, 202.5, 135]])
q7, *_ , = equilibre([[600, 1e-9], [1e-9, 300]], [[.5, .5]]*2); v("c4-c5", [*q7, q7@[0, 300]], [1/3, 2/3, 200], 1e-4)
print(ok, "contrôles justes,", ko, "écart(s)")
