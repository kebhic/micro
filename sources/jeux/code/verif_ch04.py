# Contrôles numériques du chapitre 4 : python code/verif_ch04.py
import itertools, math, numpy as np
from scipy.optimize import linprog
ok = ko = 0
def v(nom, a, b, tol=5e-3):
    global ok, ko
    if np.shape(a) == np.shape(b) and np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
def cons(A, B):                               # lignes : gain à désobéir (doit être <= 0)
    m, n = A.shape; L = []
    for i, k in itertools.permutations(range(m), 2): M = np.zeros((m, n)); M[i] = A[k]-A[i]; L.append(M.ravel())
    for j, k in itertools.permutations(range(n), 2): M = np.zeros((m, n)); M[:, j] = B[:, k]-B[:, j]; L.append(M.ravel())
    return np.array(L, float)
def opt(A, B, pa=1, pb=1, extra=None):
    A, B = np.array(A, float), np.array(B, float); L = cons(A, B); b = np.zeros(len(L))
    if extra: L = np.vstack([L, extra[0]]); b = np.r_[b, extra[1]]
    r = linprog(-(pa*A+pb*B).ravel(), A_ub=L, b_ub=b, A_eq=np.ones((1, A.size)), b_eq=[1])
    return r.x, (r.x*A.ravel()).sum(), (r.x*B.ravel()).sum()
desob = lambda mu, A, B: (cons(np.array(A, float), np.array(B, float)) @ np.array(mu, float)).max()
def sym(cc, cp, pc, pp): A = np.array([[cc, cp], [pc, pp]], float); return A, A.T
def nash(A): return (A[1,1]-A[0,1])/(A[0,0]-A[0,1]-A[1,0]+A[1,1])   # chance de la 1re colonne
C = sym(6, 2, 7, 0); g = lambda mu, X: float((np.array(mu)*X.ravel()).sum())
p = nash(C[0]); N = [p*p, p*(1-p), p*(1-p), (1-p)**2]; v("nash", [p, g(N, C[0])], [2/3, 14/3]); v("nash corr", desob(N, *C), 0)
v("trois cartes", g([1/3]*3+[0], C[0]), 5); v("trois cartes obéi", desob([1/3]*3+[0], *C) < 0, True)
v("gentil", [desob([1,0,0,0], *C), desob([.6,.2,.2,0], *C)], [1, .2])
x, a, b = opt(*C); v("meilleur", [*x, a, b], [.5,.25,.25,0,5.25,5.25]); x, a, b = opt(*C, -1, -1); v("pire", [*x, a, b], [0,.4,.4,.2,3.6,3.6])
Pe = [[50,90],[80,60]]; Pf = [[-50,-90],[-80,-60]]
for w in np.random.default_rng(0).normal(size=(12, 4)):       # pénalty, fisc : un seul équilibre corrélé
    r = linprog(w, A_ub=cons(np.array(Pe, float), np.array(Pf, float)), b_ub=np.zeros(4), A_eq=np.ones((1,4)), b_eq=[1]); v("pénalty", r.x, [1/6,1/6,1/3,1/3])
    F1, F2 = np.array([[-10,10],[0,0]], float), np.array([[16,0],[-4,0]], float)      # frauder/déclarer ; contrôler ou non
    r = linprog(w, A_ub=cons(F1, F2), b_ub=np.zeros(4), A_eq=np.ones((1,4)), b_eq=[1]); v("fisc", r.x, [.1,.1,.4,.4])
v("boulangers", opt([[3,0],[5,1]], [[3,5],[0,1]])[1:], [1, 1])
q = np.array([22.5, 30, 45]); D = np.array([[x*(90-x-y) for y in q] for x in q]); v("cournot", D, [[1012.5,843.75,506.25],[1125,900,450],[1012.5,675,0]]); v("cournot corr", opt(D, D.T)[1:], [900, 900])
# contradicteur uniforme
v("contradicteur", (cons(*C) @ np.ones(4)/4 / 4), [-1/16, 1/16, -1/16, 1/16])
# trois joueurs
u = np.zeros((3,2,2,3)); u[2,0,0,0] = 3; u[0,1,0,0] = 1; u[:,0,0,1] = 2; u[:,1,1,1] = 2; u[1,1,0,2] = 1; u[2,1,1,2] = 3
def dev(x, y, z):                             # gains, et gains du meilleur écart
    m = [np.array([x,1-x]), np.array([y,1-y]), np.array(z)]; G = [np.einsum('ijk,j,k', u[0], m[1], m[2]), np.einsum('ijk,i,k', u[1], m[0], m[2]), np.einsum('ijk,i,j', u[2], m[0], m[1])]
    return [float(G[i]@m[i]) for i in range(3)], max(G[i].max()-G[i]@m[i] for i in range(3))
for (x, y, z), t in (((.5,.5,[0,1,0]), [1,1,1]), ((.5,2/3,[.5,.5,0]), [2/3,.5,1]), ((1/3,.5,[0,.5,.5]), [.5,2/3,1])): G, d = dev(x, y, z); v("nash 3", G+[d], t+[0])
mx = 0; gr = np.linspace(0, 1, 13)
for x in gr:
    for y in gr:
        for za in gr:
            for zb in gr:
                if za+zb <= 1:
                    G, d = dev(x, y, [za, zb, 1-za-zb])
                    if d < 1e-9: mx = max(mx, *G)
v("jamais plus de 1", mx <= 1+1e-9, True)
# regrets
def reg(mu, A, B): return cons(np.array(A, float), np.array(B, float)) @ np.array(mu, float)
v("cinq matins", reg(np.array([2,1,1,1])/5, *C)[:2], [0, .2]); v("douze", reg(np.array([4,3,3,2])/12, *C), [-1/6, 1/12]*2)
v("gardien", reg(np.array([3,1,3,5])/12, Pe, Pf), [5, 5, -5, -5]); v("tour", reg([0,.5,.5,0], *C), [-1, -.5]*2)
# laboratoire
L = sym(7, 3, 9, 0)
for mu, t, o in (([1/3]*3+[0], 19/3, 1), ([0,.5,.5,0], 6, 1), ([.8,.1,.1,0], 6.8, 0), ([0,.4,.4,.2], 4.8, 1)): v("labo", [g(mu, L[0]), desob(mu, *L) <= 1e-9], [t, o])
v("labo nash", 9*nash(L[0]), 5.4)
# exercices
v("2", desob([.25]*4, *C) > 0, True)
for n in range(5): v("3", [(6*n+9)/(n+2), desob(np.array([n,1,1,0])/(n+2), *C) <= 1e-9], [g(np.array([n,1,1,0])/(n+2), C[0]), n <= 2])
M6 = [2/9, 1/9, 11/18, 1/18]; v("6", [g(M6, C[0]), g(M6, C[1]), desob(M6, *C)], [35/6, 10/3, 0]); M10 = [2/9, 13/36, 13/36, 1/18]; v("10", [g(M10, C[0]), desob(M10, *C) <= 1e-9], [55/12, 1])
H = np.array([[4,0],[3,3]], float); v("7", [sum(opt(H, H.T)[1:]), sum(opt(H, H.T, -1, -1)[1:])], [8, 6])
v("8", opt(*C, 1, 0, (-C[1].ravel(), -4))[1:], [77/13, 4])
for k in (0, 1, 4, 10): K = sym(6, 2, 7, -k); x, a, b = opt(*K); v("9", [x[0], a+b, nash(K[0])], [(2+k)/(4+k), 9+3*(2+k)/(4+k), (2+k)/(3+k)])
v("9 nash", 2+4*6/7, 38/7); v("12", sum(opt(*sym(-2, 6, 0, 0))[1:]), 6); v("13", desob([0,0,0,1], *sym(1, 0, 0, 0)), 0)
R = np.array([[0,-1,1],[1,0,-1],[-1,1,0]], float)
for w in np.random.default_rng(1).normal(size=(8, 2)): x, a, b = opt(R, -R, *w); v("14", [a, b, *x.reshape(3,3).sum(0)], [0, 0, 1/3, 1/3, 1/3])
q = 1/math.sqrt(3); v("18", [3*(1-q*q), q**3], [2, .192])
S = sym(4, 1, 6, 0); x, a, b = opt(*S); v("24.3", [*x, a, b, nash(S[0]), 6*nash(S[0])], [.2,.4,.4,0,3.6,3.6,1/3,2]); v("24.4", opt(*S, -1, -1)[1:], [1.75, 1.75])
S = sym(4, 1, 6, -3); x, a, b = opt(*S); p = nash(S[0]); v("24.5", [*x, a, p, 4*p+1-p], [.5,.25,.25,0,3.75,2/3,3])
Z = sym(5, 2, 7, 0); x, a, b = opt(*Z); v("c2", [*x, a, nash(Z[0]), 7*nash(Z[0])], [1/3,1/3,1/3,0,14/3,.5,3.5])
for e, o in ((.19, 1), (.2, 1), (.22, 0)): v("c7", desob([0,(1-e)/2,(1-e)/2,e], *C) <= 1e-9, bool(o))
x, a, b = opt(*sym(4, 1, 6, -1)); v("c8", [*x, a], [1/3,1/3,1/3,0,11/3])
print(ok, "justes,", ko, "écarts")
