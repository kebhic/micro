# Contrôles numériques du chapitre 7 : python code/verif_ch07.py
import itertools, math, numpy as np
from scipy.optimize import minimize_scalar, brentq
ok = ko = 0
def v(nom, a, b, tol=6e-2):
    global ok, ko
    if np.shape(a) == np.shape(b) and np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
R = math.sqrt
def nash(u1, u2, lo=0, hi=100): return minimize_scalar(lambda x: -u1(x)*u2(100-x), bounds=(lo, hi), method="bounded", options={"xatol": 1e-10}).x
def ks(u1, u2): return brentq(lambda x: u1(x)/u1(100)-u2(100-x)/u2(100), 0, 100)
idt = lambda x: x
# règles
v("nash", nash(idt, R), 66.667); v("produit", 200/3*R(100/3), 384.9); v("ks", ks(idt, R), 61.8); v("puissance", nash(idt, lambda z: z**(1/3)), 75, .1); v("ks cubique", ks(idt, lambda z: z**(1/3)), 68.2)
v("riche", nash(lambda x: R(300+x)-R(300), R), 65.6); v("riche eq", 2*R(365.6)*(R(365.6)-R(300)), 2*34.4, .1)
for d1, d2, x in ((0, 40, 30), (10, 30, 40), (-10, -50, 70)):
    v("moitié", nash(lambda x: x-d1, lambda z: z-d2, max(d1, 0), 100-max(d2, 0)), x, .01)
v("bruit", 50+30/2, 65); v("camionnette", [300+60, 340+40], [360, 380])
p = minimize_scalar(lambda p: -(1+3*p)*(3-2*p), bounds=(0, 1), method="bounded").x; v("objet", [p, 1+3*p, 3-2*p], [7/12, 2.75, 1.833], 1e-3)
v("égal", [(-1+R(401))/2, brentq(lambda x: 100*x-R(100-x), 0, 100)], [9.5, .1]); v("plafonds", [100*c/(100+c) for c in (80, 50, 20)], [44.4, 33.3, 16.7])
def poly(S, regle):                              # maximum sur le bord d'un polygone (par balayage)
    P = np.vstack([np.linspace(a, b, 200001) for a, b in zip(S[:-1], S[1:])])
    return P[np.argmax(P[:, 0]*P[:, 1] if regle == "nash" else np.minimum(P[:, 0]/P[:, 0].max(), P[:, 1]/P[:, 1].max()))]
v("avant", poly(np.array([[0, 100], [75, 75], [100, 0]]), "nash"), [75, 75]); B = np.array([[0, 100], [100, 70], [100, 0]]); v("après", poly(B, "nash"), [100, 70]); v("après ks", poly(B, "ks"), [76.9, 76.9])
C = np.array([[0, 1], [1, .2], [1, 0]]); v("quatre", np.r_[poly(C, "nash"), poly(C, "ks")], [.625, .5, .556, .556], 1e-3)
rng = np.random.default_rng(0)                   # craindre plus le risque ; un meilleur désaccord
for _ in range(200):
    a, b, c = rng.uniform(.2, 1, 3); u = lambda z: z**b
    v("risque", nash(lambda x: x**a, lambda z: u(z)**c) >= nash(lambda x: x**a, u)-1e-4, True)
v("zeuthen", [30/80, 1-R(.4), 80*R(20), 50*R(50)], [.375, .368, 357.8, 353.6]); v("zeuthen sens", 1-R(20)/R(50) < 1-50/80, 50*R(50) < 80*R(20))
# offres alternées
def tours(n, d): 
    x = 1
    for _ in range(n-1): x = 1-d*x
    return 100*x
v("tours", [tours(n, .9) for n in range(1, 7)], [100, 10, 91, 18.1, 83.7, 24.7]); v("formule", [tours(n, .9) for n in range(1, 20)], [100*(1-(-.9)**n)/1.9 for n in range(1, 20)], 1e-9); v("seize", [tours(15, .9), tours(16, .9)], [63.5, 42.9])
v("glace", [tours(n, .8) for n in (2, 3, 4)]+[100/1.8], [20, 84, 32.8, 55.6]); v("sans fin", [100/1.9, 90/1.9, 100/1.99, 100/1.5], [52.6, 47.4, 50.3, 66.7])
rub = lambda a, b: 100*(1-b)/(1-a*b); v("patiences", [rub(.95, .9), rub(.9, .95), 100-rub(.9, .95), rub(.8, .95), 100-rub(.95, .8), rub(.95, .95)], [69, 34.5, 65.5, 20.8, 16.7, 51.3])
def remonte(N, d1, d2, b=0, a=0):                # jeu fini à N offres, résolu par la fin ; options b (répond 2), a (répond 1)
    g = np.zeros(2)
    for k in range(N, 0, -1):
        g = np.array([100-max(b, d2*g[1]), max(b, d2*g[1])]) if k % 2 else np.array([max(a, d1*g[0]), 100-max(a, d1*g[0])])
    return g
v("long", remonte(900, .95, .9)[0], rub(.95, .9), 1e-6)
v("options", [remonte(900, .9, .9, b)[1] for b in (0, 40, 47, 48, 60)], [47.4, 47.4, 47.4, 48, 60]); v("options .8", [remonte(900, .8, .8, b)[1] for b in (30, 45, 70)], [44.4, 45, 70])
v("porte", remonte(900, .9, .9, 0, 60), [64, 36]); v("couper", [40+30, 60+20], [70, 80]); v("caisse", [80/1.9, 100-80/1.9], [42.1, 57.9])
f = {0: 0}
for c in range(10, 101, 10): f[c] = c-f[c-10]
v("dix", [f[10], f[20], f[30], f[40], f[100]], [10, 10, 20, 20, 50]); v("pièce", [100-.9*50, 100-.8*50], [55, 60]); v("trois", [100/2.71, 90/2.71, 81/2.71, 100-60, 100-30], [36.9, 33.2, 29.9, 40, 70])
# la rencontre
def couple(d, u1, u2):
    g = lambda x: u2(100-x)-d*u2(100-brentq(lambda y: u1(y)-d*u1(x), 0, 100)); x = brentq(g, 1e-9, 100-1e-9); return x, brentq(lambda y: u1(y)-d*u1(x), 0, 100)
for d, x, y in ((.7, 77.63, 54.34), (.9, 70.11, 63.10), (.99, 67.00, 66.33), (.999, 66.70, 66.63)):
    c = couple(d, idt, R); v("couple", c, (x, y), 6e-3); v("même produit", c[0]*R(100-c[0]), c[1]*R(100-c[1]), 1e-6); v("fermé", c[0], 100*(1-d*d)/(1-d**3), 1e-6)
for a, b in ((.5, .8), (.3, 1), (1, .4)):        # autres utilités : limite = Nash
    c = couple(.9999, lambda x: x**a, lambda z: z**b); v("limite", c, [100*a/(a+b)]*2, .03)
def couple2(r1, r2, h, u2):                      # impatiences différentes
    d1, d2 = math.exp(-r1*h), math.exp(-r2*h); return brentq(lambda x: u2(100-x)-d2*u2(100-d1*x), 1e-9, 100-1e-9)
v("poids", [couple2(.05, .10, 1e-3, idt), couple2(.03, .06, 1e-3, R), couple2(.02, .08, 1e-3, idt)], [66.7, 80, 80])
# trois joueurs, unanimité : règle à états, tous les écarts uniques
G = [np.array(z)/10 for z in itertools.product(range(11), repeat=3) if sum(z) == 10]
for d in (.5, .9):
    pire = -9
    for w in G:
        for i in range(3):                       # i propose x dans l'état w
            for x in G:
                e = w
                if x[i] > w[i]+1e-12: j = next(j for j in range(3) if j != i and x[j] < .5-1e-12); e = np.eye(3)[j]
                oui = all(x[k] >= d*e[k]-1e-12 for k in range(3) if k != i)
                pire = max(pire, (x[i] if oui else d*e[i])-w[i])
    v("trois écarts", pire <= 1e-9, True)
v("tomates", [200-160, 60+50, 60+47.4, 60+79.2, remonte(900, .8, .95, 0, 45)[0], remonte(900, .95, .95, 0, 45)[0], 51.28-20.83, 51.28-47.75], [40, 110, 107.4, 139.2, 47.75, 51.3, 30.4, 3.5])
v("expérience", [100*(2+2.5)/7, 100*(4+1.5)/7, 400/7, 100*125/760, 100*101/125], [64.3, 78.6, 57.1, 16.4, 80.8])
print(ok, "contrôles bons,", ko, "écarts")
