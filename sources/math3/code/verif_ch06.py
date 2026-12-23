"""Chapitre 6 : recalcule les nombres du livre à partir des énoncés."""
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize

ok = tot = 0


def v(nom, c, a, tol=6e-3):
    global ok, tot
    c, a = np.ravel(c).astype(float), np.ravel(a).astype(float)
    tot += a.size
    if c.size == a.size and (np.abs(c - a) <= tol).all():
        ok += a.size
    else:
        print("ÉCART", nom, c, a)


def bord(A, H):
    A = np.atleast_2d(np.array(A, float)); H = np.array(H, float); m = len(A)
    return np.block([[np.zeros((m, m)), A], [A.T, H]])


def D(A, H):
    m = len(np.atleast_2d(A)); B = bord(A, H); n = len(H)
    return [np.linalg.det(B[:m+r, :m+r]) for r in range(m+1, n+1)]


def red(A, H):
    Z = null_space(np.atleast_2d(np.array(A, float))); return np.linalg.eigvalsh(Z.T @ np.array(H, float) @ Z)


J = lambda n: np.ones((n, n)) - np.eye(n)
# 6.1 et 6.2
z = np.array([2, -1]); v("fil", z @ J(2) @ z, -4); v("le long", [(20+2*t)*(10-t) for t in (0, 1, 2)], [200, 198, 192])
Z = np.array([[1, 1], [-1, 0], [0, -1]]); M = Z.T @ J(3) @ Z; v("trois", [*M.ravel(), np.linalg.det(M)], [-2, -1, -1, -2, 3])
F = lambda r: np.linalg.eigvalsh(J(2) - r*np.outer([1, 2], [1, 2])).max(); v("Finsler", [F(.24) > 0, F(.26) < 0, F(.25)], [1, 1, 0])
v("mineurs", D([1, 1, 1], J(3)) + D([1, 1, 1], 2*np.eye(3)), [2, -3, -4, -12])
v("deux c.", D([[1, 1, 1], [1, -1, 0]], np.diag([2, 2, -6])), -20)
v("courbure", [1 - 2, 1 - .5], [-1, .5])
# 6.4
s = np.linalg.solve(bord([30, 60], J(2)), [1, 0, 0]); v("revenu", s*[-3600, 60, 120], [1, 1, 1]); v("V60", [21*10.5, 200 + 20 + .5/3600*3600, 1260/3600], [220.5, 220.5, .35])
s = np.linalg.solve(bord([12, 32], np.diag([-.5, -2])), [1, 0, 0]); v("risque", s*[800, 1, 1], [1, .03, .02], 1e-6)
v("risque 110", [.25 - 10/800, 5/(2*110**.5)], [.2375, .2384], 1e-4)
prix = lambda t: 100 - (80 - t)/2; v("taxe", prix(1) - prix(0), .5)
q = lambda h: np.array([0, h]) if h <= 55 else np.array([(2*h - 110)/3, (220 - h)/3])
v("coude", [*(q(55) - q(54)), *(q(56) - q(55)), *q(100)], [0, 1, 2/3, -1/3, 30, 40])
# 6.5
S = np.linalg.inv(bord([10, 20], 3*J(2)))[1:, 1:]; v("Slutsky", [*S.ravel(), *(S @ [30, 60])], [-1/3, 1/6, 1/6, -1/12, 0, 0])
def comp(p): x1 = np.sqrt(200*p[1]/p[0]); return np.array([x1, 200/x1])
v("Slutsky num", [(comp((30.01, 60)) - comp((29.99, 60)))/.02, (comp((30, 60.01)) - comp((30, 59.99)))/.02], S)
T = np.array([[-4, 3], [3, -2]]); v("estim", [np.linalg.det(T), np.array([1, 1]) @ T @ [1, 1], np.array([2, 3]) @ T @ [2, 3]], [-1, 0, 2])
pro = {'A': (10, 3, 0), 'B': (4, 0, 0), 'C': (10, 1, 2.5)}; g = lambda k, w: pro[k][0] - w*pro[k][1] - pro[k][2]
v("contre", [g(k, w) for w in (1, 3) for k in 'ABC'], [7, 4, 6.5, 1, 4, 4.5])
# 6.6
H = np.array([[-6, 2], [2, -6]])/512; v("énergie", np.linalg.inv(H), [[-96, -32], [-32, -96]]); v("court", 1/H[0, 0], -85.33)
def ch(w, r=1, K=None):
    f = lambda z: -(32*np.exp(.25*z[0])*(K**.25 if K else np.exp(.25*z[1])) - w*np.exp(z[0]) - r*(K or np.exp(z[1])))
    return np.exp(minimize(f, [4] if K else [4, 4], tol=1e-13).x)
v("choix", [*ch(1), ch(1.1)[0], ch(1.5)[0], ch(1.1, K=64)[0], ch(1.5, K=64)[0]], [64, 64, 55.5, 34.8, 56.4, 37.3], .06)
v("hessienne", [(-(3/4)*8*64**-1.75*64**.25)*512, (1/4*8*64**-.75*64**-.75)*512], [-6, 2])
v("prév.", [64 - 9.6, 64 - 48], [54.4, 16]); v("E23", [ch(1, 1.1)[0], 64 - 3.2], [61.0, 60.8], .05)
# Exercices
H = np.array([[1, 3], [3, 1]]); v("E1", [np.array(d) @ H @ d for d in ((1, -1), (1, 1))], [-4, 8])
x = np.array([6, 3, 2]); v("E6", [x.sum(), x @ np.diag([1, 2, 3]) @ x, *D([1, 1, 1], np.diag([2, 4, 6]))], [11, 66, -6, -44])
v("E7", D([1, 1, 1], [[0, 1, 0], [1, 0, 1], [0, 1, 0]]), [2, 0]); v("E8", D([[1, 0, 1, 0], [0, 1, 0, 1]], -np.eye(4)), [-2, 4])
v("E9", D([20, 0], np.diag([0, -6])) + D([0, 40], np.diag([1.5, 0])), [2400, -2400], .01)
v("E10", D([0, 0, 1], np.diag([-2, -2, 0]))[:1] + D([1, 0, 0], np.diag([0, -2, -2])), [0, 2, -4])
v("E11", [(22+2*t)**2 + (44-t)**2 for t in (0, 1, -1)], [2420, 2425, 2425])
H = np.array([[-1, 1, 0], [1, -1, 0], [0, 0, -1]]); v("E13", red([2, 2, 0], H), [-2, -1]); v("E13b", red([0, 0, 1], [[0, 1, 0], [1, 0, 0], [0, 0, 0]]), [-1, 1])
v("E15", np.array([1, -1]) @ (.1*J(2)) @ [1, -1], -.2)
v("E17", [300/30, 600/60, 3/300, 3/300**2*30000], [10, 10, .01, 1])
s = np.linalg.solve(bord([1, -1], np.diag([-1, -2])), [1, 0, 0]); v("E18", s, [2/3, 2/3, -1/3])
v("E19", [100 - 3*25, 100 - 25, 1/30*10], [25, 75, 1/3])
for S, a in (([[-4, 2], [2, -1]], [0, 0]), ([[-1, 1], [1, -2]], [1, -3])): v("E21", np.array(S) @ [1, 2], a)
# Synthèse
A = [100]*3; H = .1*J(3); v("S1", D(A, H), [2000, -300]); S = np.linalg.inv(bord(A, H))[1:, 1:]
v("S2", S, 10/3*(np.ones((3, 3)) - 3*np.eye(3))); S2 = np.linalg.inv(bord([A, [0, 1, 0]], H))[2:, 2:]; v("S3", S2, [[-5, 0, 5], [0]*3, [5, 0, -5]])
def E(w, K=None):
    f = lambda z: w*np.exp(z[0]) + (K or np.exp(z[1])) + 1000/np.exp(z[0])/(K or np.exp(z[1])); r = minimize(f, [2] if K else [2, 2], tol=1e-13); return np.exp(r.x[0]), r.fun
v("S4", [E(1.1)[0], E(1.728)[0], E(1.1, 10)[0], E(1.728, 10)[0]], [9.38, 6.94, 9.53, 7.61])
v("S4 prévu", [10 - .1*20/3, 10 - .728*20/3, 9.5, 10 - .728*5], [9.33, 5.15, 9.5, 6.36])
v("S5", [E(1.1)[1] - 30, E(1.1, 10)[1] - 30], [.97, .98]); v("S6", [1 - .761, 1 - .694], [.24, .31])
P = lambda r: np.linalg.eigvalsh(-J(2) + r*np.outer([1, 2], [1, 2])).min(); v("C4", [P(.26) > 0, P(.24) < 0], [1, 1])
r = 1e4; v("C4 lim", np.linalg.solve(-J(2) + r*np.outer([1, 2], [1, 2]), r*40*np.array([1, 2])), [20, 10], .01)
print(f"{tot} nombres recalculés, {tot - ok} écart(s)")
