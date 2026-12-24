"""Contrôles du chapitre 9, « Les titres ». Lancer : python code/verif_ch09.py"""
import numpy as np
from scipy.optimize import linprog, minimize_scalar, brentq
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    bon = np.allclose(a, b, atol=tol); ok += bon; ko += not bon
    if not bon: print("ÉCART", nom, np.round(a, 4), b)
A = lambda *l: np.array(l, float)
# village
R = A([1, 160], [1, 60]); th = np.linalg.solve(R, [-180, 180]); v("Aïcha", [*th, th @ [1, 110]], [396, -3.6, 0]); v("Bachir", A(300, 500)-R@th, [480, 320]); v("récolte", np.linalg.solve(R, [900, 300]), [-60, 6])
v("redondant", np.linalg.matrix_rank(A([1, 160, 120], [1, 100, 90], [1, 40, 60])), 2); v("40+x/2", 40+A(160, 100, 40)/2, [120, 90, 60])
def arbre(S, u, d, r, n, g):
    pt = (1+r-d)/(u-d); V = [g(S*u**k*d**(n-k)) for k in range(n+1)]
    for _ in range(n): V = [(pt*V[k+1]+(1-pt)*V[k])/(1+r) for k in range(len(V)-1)]
    return V[0]
c = lambda k: (lambda x: max(x-k, 0)); p_ = lambda k: (lambda x: max(k-x, 0))
v("options", [arbre(100, 1.2, .9, .05, 1, c(105)), arbre(100, 1.2, .9, .05, 2, c(105)), arbre(100, 1.2, .9, .05, 3, c(105)), arbre(100, 1.2, .9, .05, 2, p_(105))], [7.143, 10.204, 15.290, 5.442], 6e-4)
v("noeuds", [arbre(120, 1.2, .9, .05, 1, c(105)), arbre(90, 1.2, .9, .05, 1, c(105)), (20-1.4286)/30, 3/27], [20, 1.4286, .619, .111], 5e-4); v("coût", [.619048*100-10.2041, 105/1.05], [51.70, 100], .01)
v("suivi", [.619048*120-51.7007*1.05, .619048*90-51.7007*1.05], [20, 1.4286], 1e-3)
q = A(5, 4, 4)/13; x = A(160, 100, 40); p = A(.5, .3, .2); W = A(1200, 900, 600)
call, put = np.maximum(x-100, 0), np.maximum(100-x, 0); v("achat, vente", [q@x, q@call, q@put], [104.615, 23.077, 18.462], 5e-4)
net = A(540, 405, 270)-A(600, 400, 200); v("famille 1", 5-65/60*call+65/60*put, net); v("coût f1", 5-65/60*(q@call-q@put), 0)
v("récoltes affines", [2/3*W-200, W/3-100], [[600, 400, 200], [300, 200, 100]]); v("famille 2", [.325*(q@W), q@W], [300, 923.08], .005)
# bêta
m = p*(2000-W); Q = m/m.sum(); v("Q", Q*1010, [400, 330, 280]); ret = lambda z: z/(Q@z)-1; rm = ret(W)
def beta(z): r = ret(z); return (p@(r*rm)-(p@r)*(p@rm))/(p@rm**2-(p@rm)**2)
y = A(90, 100, 130); v("prix", [Q@W, Q@x, Q@y], [935.64, 107.13, 104.36], .006); v("rendements", [p@rm, p@ret(x), p@ret(y)], [.0581, .1015, -.0322], 5e-5); v("bêtas", [beta(x), beta(y)], [1.747, -.554], 5e-4); v("droite", [beta(x)*(p@rm), beta(y)*(p@rm)], [p@ret(x), p@ret(y)])
v("moyennes", [p@W, p@x, p@y], [990, 118, 101])
# entreprise
D = np.minimum(x, 60); E = x-D; v("dette, actions", [q@D, q@E], [53.846, 50.769], 5e-4); v("rendements", [p@D, p@E, p@D/(q@D)-1, p@E/(q@E)-1, p@x/(q@x)-1], [56, 62, .04, .2212, .1279], 5e-5)
g = lambda w: (-10+np.sqrt(100+w))**2; v("racine", [g(400), g(800), g(1200), (g(800)-g(400))/400, (g(1200)-g(800))/400, g(400)-(g(800)-g(400))], [152.8, 400, 678.9, .618, .697, -94.4], .06); v("maison", .1*(q@x), 10.46, .005)
v("limite", arbre(100, np.exp(.2/500**.5), np.exp(-.2/500**.5), 1.05**(1/500)-1, 500, c(105)), 7.97, .01)
# exercices
v("ex1", 2-.01*A(200, 100), [0, 1]); v("ex3", np.linalg.solve(A([1, 1], [160, 60]), [.95, 104]), [.47, .48]); v("ex5", [50*100, 50+100], [5000, 150])
v("ex7", [30/80, arbre(200, 1.3, .9, .05, 1, c(210)), .625*200-.625*180/1.05], [.375, 17.857, 17.857], 5e-4); v("ex8", 10.2041-100+105/1.1025, 5.442, 5e-4); v("ex10", arbre(100, 1.1, .95, .05, 1, c(105)), 3.175, 5e-4)
v("ex14", [.5*beta(x)+.5*beta(y), (.5*beta(x)+.5*beta(y))*(p@rm)], [.597, .0347], 5e-4); M = A(800, 1100, 1400)/3300; v("ex15", [M@A(130, 100, 70), M@A(70, 100, 130)], [94.55, 105.45], .005)
v("ex16", [q@np.minimum(x, 100), q@call], [81.538, 23.077], 5e-4); v("ex17", 13*q[2], 4)
f = lambda a: 20*a+5*(20/21-2*a); v("ex19", [f(0), f(10/21)], [4.762, 9.524], 5e-4); v("ex21", [3/15, 20/21-.4], [.2, .552], 5e-4); v("ex23", 81.81-1.5*95.06, -60.78)
v("c", [(52-45)/15, 10*7/15/1.04, .03+.5*.05, q@(x-40)], [.4667, 4.487, .055, 64.615], 5e-4); v("c2", np.linalg.solve(A([1, 1], [200, 100]), [.9, 140]), [.5, .4])
# synthèse
P = A(.4, .2, .2, .2); F = A([600, 500, 300, 200], [300, 200, 300, 300], [300, 200, 300, 100]); T = F.sum(0); QQ = P/T; QQ /= QQ.sum(); Ri = F@QQ; C = Ri[:, None]/Ri.sum()*T
v("village 4", QQ, [.3, .2, .2, .3]); v("richesses", Ri, [400, 280, 220]); v("parts", C, [[533.3, 400, 400, 266.7], [373.3, 280, 280, 186.7], [293.3, 220, 220, 146.7]], .05)
RR = np.column_stack([np.ones(4), T, np.maximum(T-900, 0), A(0, 1, 0, 0)]); t1 = np.linalg.solve(RR, C[0]-F[0]); v("portefeuille", t1, [0, 1/9, -2/3, -200]); v("prix 4", QQ@RR, [1, 900, 90, .2])
def optimum(w, prix):                                                    # titre sûr et part du total
    d = T-prix; lo = max(-1e9, max(-w[d > 0]/d[d > 0])); hi = min(-w[d < 0]/d[d < 0])
    return minimize_scalar(lambda t: -P@np.log(w+t*d), bounds=(lo+1e-9, hi-1e-9), method="bounded", options=dict(xatol=1e-10)).x
px = brentq(lambda z: sum(optimum(w, z) for w in F), 700, 1100); ts = [optimum(w, px) for w in F]; ec = lambda c: np.exp(P@np.log(c))
v("deux titres", [px], [900], 20); print("prix du total", px, "parts achetées", np.round(ts, 4), "EC seul", [round(ec(w), 1) for w in F], "deux titres", [round(ec(w+t*(T-px)), 1) for w, t in zip(F, ts)], "complet", [round(ec(k), 1) for k in C])
print(ok, "contrôles justes,", ko, "écart(s)")
