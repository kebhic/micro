# Contrôles numériques du chapitre 11 : python code/verif_ch11.py
import numpy as np
from itertools import product
from scipy.integrate import quad
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    if np.allclose(a, b, atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
# un acheteur, valeur uniforme de 0 à 100
p = np.arange(0, 100.01, .5); r = p*(1-p/100)
v("prix", [p[r.argmax()], r.max()], [50, 25]); r = (p-20)*(1-p/100); v("coût 20", [p[r.argmax()], r.max()], [60, 16])
# menus : recherche exhaustive (contraintes complètes) sur une grille entière ou au demi
def menu(th, n, c=2, pas=1., Q=10):
    g = np.arange(0, Q+pas/2, pas); best = (-1,)
    for q in product(g, repeat=len(th)):
        if any(q[i] > q[i+1] for i in range(len(q)-1)): continue
        T = []; rente = 0
        for i in range(len(th)):
            if i: rente += (th[i]-th[i-1])*q[i-1]
            T.append(th[i]*q[i]-q[i]**2/2-rente)
        P = sum(n[i]*(T[i]-c*q[i]) for i in range(len(th)))
        if P > best[0]+1e-12: best = (P, q, T)
    P, q, T = best
    for i in range(len(th)):   # toutes les contraintes
        u = [th[i]*q[j]-q[j]**2/2-T[j] for j in range(len(th))]
        assert u[i] >= max(u)-1e-9 and u[i] >= -1e-9
    return best
P, q, T = menu([8,10,12], [3,2,1]); v("club", [P,*q,*T], [123,4,7,10,24,37.5,48])
P, q, T = menu([8,10,12], [3,1,4]); print("regroupement", P, q, T); v("regr", q, [2,2,10])
# enchères : simulation et formules
E2 = lambda n: 100*(n-1)/(n+1)
v("second prix", [E2(n) for n in (2,3,4,5,10)], [33.3333,50,60,66.6667,81.8182], 1e-3)
h = np.random.default_rng(11)
def res(n, r): # recette espérée avec réserve r (intégrale de la valeur ajustée du gagnant)
    return quad(lambda x: (2*x-100)*n*(x/100)**(n-1)/100, r, 100)[0]
v("reserve", [res(1,50), res(2,50), res(3,50), res(2,0), res(3,0)], [25, 41.6667, 53.125, 33.3333, 50], 1e-3)
x = np.sort(100*h.random((2000000,2)),1)
v("simulation", [x[:,0].mean(), x[:,1].mean()/2, (x**2/200).sum(1).mean(), 2/3*x[:,1].mean()], [33.33,33.33,33.33,44.44], .1)
# meilleure réponse au premier prix, n = 2, 3 ; et avec utilité racine, n = 2
b = np.arange(0, 100, .01)
for n in (2,3):
    k = (n-1)/n; v("br", b[((80-b)*np.minimum(b/(100*k),1)**(n-1)*(b<80)).argmax()], 80*k, .02)
v("br racine", b[(np.sqrt(np.maximum(80-b,0))*np.minimum(b/(200/3),1)).argmax()], 160/3, .02)
# exemples et exercices
v("ignorance", [3*18+2*32+50, 3*16+2*31.5+50, 2*8+22], [168, 161, 38])
for n, q0, T0, P0 in (([1,1,1],[2,6,10],[14,38,54],70), ([1,2,3],[0,5,10],[0,37.5,60],175)):
    P, q, T = menu([8,10,12], n); v("menus", [P,*q,*T], [P0,*q0,*T0])
P, q, T = menu([8,12], [2,1]); v("ex5", [P,*q,*T], [66,4,10,24,54])
P, q, T = menu([8,10], [1,1]); v("c3", [P,*q,*T], [40,4,8,24,40])
P, q, T = menu([8,10,12], [3,1,4]); v("champions", [P,*T], [208,14,14,62])
v("un acheteur", [(70-40)*.3, (80-60)*.2, 100*.5, 30*.5], [9, 4, 50, 15])
v("tableau", [res(4,50), res(5,50), res(4,0), res(5,0), res(9,0), res(7,0)], [61.25, 67.1875, 60, 66.6667, 80, 75], 1e-3)
v("variances", [x[:,0].std(), x[:,1].std()/2], [23.57, 11.79], .05)
y = np.sort(100*np.sqrt(h.random((1000000,2))),1); v("ex11", [y[:,0].mean(), 2/3*y[:,1].mean()], [53.33,53.33], .1)
I = lambda r: quad(lambda z: (2*z-120)*2*z/1e4, r, 100)[0]; v("ex17", [I(60), I(20)], [27.73, 17.07], .01)
br = lambda z: z/2+1250/z; v("ex18", [br(50), br(80), br(100)], [50, 55.625, 62.5])
v("premier prix, réserve", np.where(x[:,1]>50, br(np.maximum(x[:,1],1)), 0).mean(), 41.667, .1)
v("réserve 40", res(2,40), 40.8, 1e-3)
v("trois prudents", b[(np.sqrt(np.maximum(80-b,0))*np.minimum(b/80,1)**2).argmax()], 64, .02)
v("gisement", [-20+40*3/4, -20+40*10/11], [10, 16.36], .01)
p = np.arange(0, 100, .01); r = p*(1-(p/100)**2); v("kiosque", [p[r.argmax()], r.max()], [57.735, 38.49], .01)
v("gaspillage", 200/3-100/3/4, 58.333, 1e-3)
print(ok, "contrôles justes,", ko, "écart(s)")
