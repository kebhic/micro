"""Contrôles du chapitre 3, « De la demande à l'utilité ». Lancer : python code/verif_ch03.py"""
import numpy as np
from math import sqrt, exp, log
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
ok = ko = 0
def v(nom, a, b, tol=1e-2):
    global ok, ko
    bon = np.allclose(a, b, atol=tol); ok += bon; ko += not bon
    if not bon: print("ÉCART", nom, a, b)
def dep(x, ch, m):
    for p, q in zip(ch, ch[1:]):
        p, q = np.array(p, float), np.array(q, float)
        m = solve_ivp(lambda t, y: [x(p + t*(q-p), y[0]) @ (q-p)], (0, 1), [m], rtol=1e-10, atol=1e-11).y[0, -1]
    return m
def S(x, p, m, h=1e-5):
    p = np.array(p, float); n = len(p); I = h*np.eye(n)
    J = np.array([(x(p+I[j], m) - x(p-I[j], m))/2/h for j in range(n)]).T
    return J + np.outer((x(p, m+h) - x(p, m-h))/2/h, x(p, m))
fil = lambda p, m: m/2/p
v("fil", dep(fil, [(30, 60), (43.2, 60)], 1200), 1440)
v("pain", 120*10 - (1600-900), 500)
parts = lambda p, m: np.array([.5, .3, .2])*m/p
v("parts", [dep(parts, [(1,1,1),(4,1,1)], 100), dep(parts, [(1,1,1),(4,1,1),(4,32,1)], 100), dep(parts, [(1,1,1),(1,32,1),(4,32,1)], 100)], [200, 565.7, 565.7], .1)
circ = lambda p, m: m*p[[1, 2, 0]]/p/p.sum()
a, b, c, d = (1,1,1), (2,1,1), (1,2,1), (2,2,1)
v("circ", [dep(circ, [a,b], 9), dep(circ, [a,b,d], 9), dep(circ, [a,c], 9), dep(circ, [a,c,d], 9)], [11.02, 12.89, 11.02, 15.08])
v("tour", [dep(circ, [a,c,d,b,a], 9), dep(circ, [a,b,d,c,a], 9), dep(circ, [a,c,d,b], 9)], [10.53, 7.69, 12.89])
v("deux tours", dep(circ, [a,c,d,b,a]*2, 9), 12.31); v("facteur", 1.6**(1/3), 1.170, 1e-3)
v("S circ", S(circ, a, 9), [[-3,3,0],[0,-3,3],[3,0,-3]])
cv = lambda p, m: m*p/(p @ p)
v("convexe", [dep(cv, [(3,4),(4,4)], 25), cv(np.array([4.,4]), sqrt(800))[0], S(cv, (3,4), 25)[0,0]], [28.28, 3.536, .64])
rac = lambda p, m: m/np.sqrt(p)/np.sqrt(p).sum()
v("racines", [*rac(np.array([1.,4]), 12), dep(rac, [(1,4),(4,4)], 12)], [4, 2, 21.33])
v("S racines", S(rac, (1,4), 12), [[-4/3, 1/3], [1/3, -1/12]])
u = lambda y: 9*minimize_scalar(lambda t: (y[0]+exp(t)*y[1])/(1+exp(t/2))**2, bounds=(-15, 15), method="bounded", options=dict(xatol=1e-10)).fun
v("u", [u((4,2)), u((1,5)), u((3,3))], [12, 9*5/6, 13.5], 1e-4)
v("référence", [9*20/16, 16*12/9], [11.25, 21.33])
v("trois juges", [12/9, 13/(1+sqrt(5))**2, 11/8], [1.333, 1.241, 1.375], 1e-3)
def lin(a, b, c, m, p, q):
    x = lambda P, M: np.array([a-b*P[0]+c*M])
    C = dep(x, [(p,), (q,)], m)-m; E = m-dep(x, [(q,), (p,)], m); x0, x1 = a-b*p+c*m, a-b*q+c*m
    k = b/c**2; D = q-p
    v("formule C", C, exp(c*D)*(x0/c-k)-(x1/c-k)); v("formule E", E, (x0/c-k)-exp(-c*D)*(x1/c-k))
    return [x0, x1, C, E, (x0+x1)/2*D, C-D*(x1+c*C), (x0-x1)*D/2]
v("Hausman", lin(30,.5,.01,1000,20,40), [30,20,557.2,456.2,500,45.8,100], .05)
v("petit effet", lin(39,.5,.001,1000,20,40), [30,20,505.4,495.4,500,95.3,100], .05)
v("ex. 18", lin(20,.4,.01,1000,20,30), [22,18,210.7,190.6,200,9.6,20], .05)
v("eau A", lin(20,.4,.0004,40000,20,40)[:5], [28,20,482,478.2,480], .05)
v("eau B", lin(20,.4,.0004,20000,20,40)[:5], [20,12,321.4,318.8,320], .05)
al = np.array([.5,.3,.2]); G = np.array([[.1,-.06,-.04],[-.06,.08,-.02],[-.04,-.02,.06]]); be = np.array([-.1,.05,.05])
def aids(G, be, al=al):
    def x(p, m):
        l = np.log(p); P = al@l + l@G@l/2
        return (al + G@l + be*(np.log(m)-P))*m/p
    return x
v("aids S", S(aids(G, be), a, 1.), [[-.15,.09,.06],[.09,-.13,.04],[.06,.04,-.1]], 1e-4)
G3 = G.copy(); G3[0,1] += .1; G3[0,2] -= .1
v("aids tour", [dep(aids(g, 0*be), ch, 1) for g in (G, G3) for ch in ([a,b,d],[a,c,d])], [1.766,1.766,1.766,1.853], 1e-3)
v("écart", .1*log(2)**2, .048, 1e-3)
G4 = np.array([[.08,-.05,-.03],[-.05,.07,-.02],[-.03,-.02,.05]]); a4 = np.array([.4,.4,.2])
M = S(aids(G4, np.array([.1,-.05,-.05]), a4), a, 1.)
v("ex. 21", [*np.diag(M), M[0,1], np.linalg.det(M[:2,:2])], [-.16,-.17,-.11,.11,.0151], 1e-4); v("signe", np.linalg.eigvalsh(M).max(), 0, 1e-6)
v("ex. 1", (27/8)**(1/3), 1.5); v("ex. 5", 1.1*1.21**.5, 1.21); v("ex. 11", 2**1.1, 2.14)
R = lambda p, m: np.array([1/3+.1*log(p[1]/p[2]), 1/3+.1*log(p[2]/p[0]), 1/3+.1*log(p[0]/p[1])])*m/p
e = exp(1); v("ex. 9", [log(dep(R, [a,(e,1,1),(e,e,1)], 1)), log(dep(R, [a,(1,e,1),(e,e,1)], 1))], [.567,.767], 1e-3)
geary = lambda p, m: np.array([4., 2]) + (m-4*p[0]-2*p[1])/2/p
v("ex. 12", dep(geary, [(10,20),(40,20)], 200), 440)
v("ex. 13", [2*sqrt(1800*200), 2*sqrt(1800*225)], [1200, 1272.8], .05)
v("ex. 22", [1332/73.2, 1332+1332/73.2*6.6], [18.20, 1452.1], .01); v("c1", exp(2*(5-4)/100), 1.020, 1e-3)
v("convexe tickets", [3*4+4*3, 4*3+3*4], [24, 24])
v("petit tour", dep(circ, [a,(1,1.1,1),(1.1,1.1,1),(1.1,1,1),a], 9) - 9, .0273, 1e-4)
v("limite", lin(40-1000/60, .5, 1/60, 1000, 20, 40)[0], 30, .05)
v("limite C", 1800-20*60, 600); v("Engel", al + be*log(2), [.431,.335,.235], 1e-3); v("Engel 0", exp(5), 148.4, .1)
print(ok, "contrôles justes,", ko, "écart(s)")
