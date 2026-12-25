# Contrôles numériques du chapitre 6 : python code/verif_ch06.py
import itertools, math, numpy as np
ok = ko = 0
def v(nom, a, b, tol=5e-3):
    global ok, ko
    if np.shape(a) == np.shape(b) and np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
B0 = np.array([[3,0],[5,1]], float)
def etats(jouer, suite, d, A=B0, B=None):     # règle à états : gains et plus grand écart rentable
    B = A.T if B is None else B; n = len(jouer); M = np.eye(n); g = np.zeros((n, 2))
    for e, (x, y) in enumerate(jouer): M[e, suite(e, x, y)] -= d; g[e] = A[x, y], B[x, y]
    V = np.linalg.solve(M, (1-d)*g); m = -9
    for e, (x, y) in enumerate(jouer):
        for t in range(A.shape[0]): m = max(m, (1-d)*A[t, y]+d*V[suite(e, t, y), 0]-V[e, 0])
        for t in range(A.shape[1]): m = max(m, (1-d)*B[x, t]+d*V[suite(e, x, t), 1]-V[e, 1])
    return V, m
def seuil(regle, A=B0, B=None, lo=.01, hi=.999):  # plus petite patience qui tient (par balayage)
    return min((d for d in np.arange(lo, hi, .001) if etats(*regle, d, A, B)[1] <= 1e-9), default=None)
def punir(k): return [(0,0)]+[(1,1)]*k, lambda e, x, y: (0 if (x, y) == (0,0) else 1) if e == 0 else (e+1) % (k+1)
ranc = [(0,0),(1,1)], lambda e, x, y: int(e == 1 or (x, y) != (0,0))
dd = [(0,0),(0,1),(1,0),(1,1)], lambda e, x, y: 2*y+x
v("rancune", seuil(ranc), .5); v("punir", [seuil(punir(k)) for k in (2,3,5)], [.618,.544,.509]); v("punir 1", seuil(punir(1)) is None, True); v("dd", seuil(dd) is None, True)
T4 = np.array([[3,0],[4,1]], float); v("dd 4", [etats(*dd, d, T4)[1] <= 1e-9 for d in (.32, 1/3, .35)], [0, 1, 0]); v("ranc 4", seuil(ranc, T4), 1/3); v("4.5", (5-4.5)/(5-1), .125)
gr = [(0,0),(0,1),(1,0),(1,1)]                # gagne-reste : état = choix d'hier
wsls = [(0,0),(1,1)], lambda e, x, y: int(x != y); v("wsls", [seuil(wsls) is None, seuil(wsls, T4)], [True, .5])
# meilleure réponse à donnant-donnant
for d in (.5, .6, .66, .67, .8, .95):
    W = np.zeros(2)
    for _ in range(4000): W = np.array([max((1-d)*3+d*W[0], (1-d)*5+d*W[1]), max(d*W[0], (1-d)+d*W[1])])
    v("nash dd", W[0] <= 3+1e-6, d >= 2/3)
v("pardon", 5/1.9, 2.63); D = np.array([[3,0,-3],[5,1,-3],[2,0,-2]]); v("brader", [(i, j) for i in range(3) for j in range(3) if D[i,j] == D[:,j].max() and D[j,i] == D[:,i].max()], [(1,1),(2,2)])
v("fermer", [.96*.99, 1/.04], [.95, 25]); v("inégal", [max(2/5, 0), max(.8, 2/3)], [.4, .8])
for d in (.79, .81): v("inégal2", all([3*(1-d)+4*d >= 5*(1-d)+d, 3*(1-d)+1.5*d >= 5*(1-d)+d, 1.5*d >= 1]), d >= .8)
# bâton
e, dv, r = 1012.5, 33.75**2, 506.25; v("écart", [dv, max(q*(90-q-45) for q in np.linspace(0, 45, 91))], [1139.06, 506.25], .01)
for d in (.49, .5, .51): v("bâton", (e*d >= r*(1-d)+d*d*e-1e-9) and (e >= dv*(1-d)+d*d*e), d >= .5)
v("18", [.51*e, .49*r+.51*.51*e], [516.4, 511.4], .05); v("9/17", (dv-e)/(dv-900), 9/17)
# amende
am = [(0,0),(0,1),(1,0)], lambda e, x, y: ({(0,0):0,(0,1):2,(1,0):1,(1,1):0}[x,y] if e == 0 else (0 if x == 0 else 1) if e == 1 else (0 if y == 0 else 2))
v("amende", seuil(am), 2/3)
# fausses alertes : forme close et simulation exacte
def V(k, d, eps): dk = d**k; return ((1-d)*3+d*eps*(1-dk))/(1-d*(1-eps+eps*dk))
S = lambda k, d: sum(d**i for i in range(1, k+1))
for eps, d, k in itertools.product((.05,.1,.2,.45), (.6,.8,.9), (1,2,3,6)):
    x = V(k, d, eps); P = 1-d**k+d**k*x; v("alerte", [x, x >= 5*(1-d)+d*P-1e-12], [1+2/(1+eps*S(k,d)), S(k,d)*(1-2*eps) >= 1-1e-12])
v("alertes", [V(2,.9,.1), V(3,.9,.1), V(3000,.9,.1), S(2,.9), S(3,.9)], [2.71, 2.61, 2.05, 1.71, 2.439]); v("19", [V(2,.9,.2), V(3,.8,.2), S(2,.8), S(3,.8)], [2.49, 2.44, 1.44, 1.952]); v("20", [V(2,.9,.02), V(2,.9,.02)-V(2,.9,.1), 2/52], [2.93, .226, .04]); v("guerre", [2/12, 1/2], [.167, .5])
q = .55/.45; v("boom", [q*40, (q*30/2)/(.5-q/4)], [48.9, 94.3], .05); v("c7", 40*(5/9)/(4/9), 50)
v("touristes", [(5-3)/5, (4-3)/4, .2/2.7], [.4, .25, .074]); v("chaîne", [2/7, 4/9], [.286, .444])
for d in (.28,.29): v("chaîne2", (1-d)+8*d >= 3, d >= 2/7)
v("2", [.7*.95, .5/.95], [.665, .526]); v("3", [1/x-1 for x in (.5,(5**.5-1)/2,2/3)], [1,.618,.5]); v("4", math.sqrt(.5), .707); v("5", math.log(.5)/math.log(.9), 6.58); v("6", .5/.8, .625)
v("7", [S(2,.55), S(3,.55)], [.8525, 1.019]); v("11", [(1-.5)/1, (1.25-.5)/1.25, 1.5/6, 5*1.5/6], [.5, .6, .25, 1.25]); v("12", .6*5+.4, 3.4); v("16", 1.5*(5-4.5), .75)
for n in (2,5,10): ent = 2025/n; dev = (45*(n+1)/(2*n))**2; c = (90/(n+1))**2; v("17", (dev-ent)/(dev-c), (n+1)**2/(n*n+6*n+1)); 
v("17b", [(n+1)**2/(n*n+6*n+1) for n in (2,5,10)], [.529,.643,.752])
# canal
C = np.array([[6,2],[9,3]], float); v("canal", seuil(ranc, C), .5); f = lambda s: 3+3/(1+.1*s); v("canal alertes", [f(S(2,.9)), f(9), 1/9], [5.56, 4.58, .111])
def canal(F, d=.9):                           # états : paix, je dois, l'autre doit ; rancune si refus ; une semaine
    W = 6; doit = (1-d)*(6-F)+d*W; du = (1-d)*(6+F)+d*W
    # valeurs exactes : en paix, 5 % je dois demain, 5 % l'autre
    M = np.eye(3)-d*np.array([[.9,.05,.05]]*3); X = np.linalg.solve(M, (1-d)*np.array([6, 6-F, 6+F]))
    triche = all((1-d)*(g+3)+d*X[1] <= x+1e-9 for g, x in zip((6, 6-F, 6+F), X)); refus = (1-d)*9+d*3 <= X[1]+1e-9
    return X[0], triche and refus
v("amendes", [canal(F)[1] for F in (3.3, 3.34, 10, 23.9, 24.1)], [0, 1, 1, 1, 0]); v("canal 6", canal(10)[0], 6)
print(ok, "justes,", ko, "écarts")
