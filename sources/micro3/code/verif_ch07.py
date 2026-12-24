"""Contrôles du chapitre 7, « Sans probabilités ». Lancer : python code/verif_ch07.py"""
import numpy as np
from math import sqrt
from scipy.optimize import linprog
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    bon = np.allclose(a, b, atol=tol); ok += bon; ko += not bon
    if not bon: print("ÉCART", nom, a, b)
def pire(f, C): return min(float(np.dot(p, f)) for p in C)
def haut(f, C): return max(float(np.dot(p, f)) for p in C)
def deux(lo, hi): return [(1-lo, lo), (1-hi, hi)]              # (bonne année, sécheresse)
def couverture(A, C):                                          # meilleur mélange d'actes, au pire
    A = np.array(A, float); k = len(A)
    r = linprog(np.r_[np.zeros(k), -1], A_ub=[np.r_[-(A @ np.array(p)), 1] for p in C], b_ub=np.zeros(len(C)),
                A_eq=[np.r_[np.ones(k), 0]], b_eq=[1], bounds=[(0, None)]*k + [(None, None)])
    return r.x[:k], -r.fun
def coherent(B, q):                                            # lignes de B : événements ; probabilité sur les états
    B = np.array(B, float); n = B.shape[1]
    r = linprog(np.zeros(n), A_eq=np.vstack([B, np.ones(n)]), b_eq=np.r_[q, 1]); return r.status == 0
ble, tom, sor, mais = (400, 400), (900, 50), (300, 500), (700, 100)
v("seuils", [500/850, 100/200, 600/1050], [.588, .5, .571], 5e-4); v("p=.3", [np.dot((.7, .3), a) for a in (tom, sor, ble)], [645, 360, 400])
v("racine p=.3", [.7*30+.3*sqrt(50), .7*sqrt(300)+.3*sqrt(500), 20], [23.12, 18.83, 20], .006); v("EC", [(.7*30+.3*sqrt(50))**2, (.7*sqrt(300)+.3*sqrt(500))**2], [535, 355], .6)
I = np.eye(3)
v("deux prix", coherent(np.eye(2), [.6, .5]), 0); v("trois prix", coherent([I[0], I[1], I[0]+I[1]], [.3, .3, .5]), 0); v("trois prix bons", coherent([I[0], I[1], I[0]+I[1]], [.3, .3, .6]), 1); v("annulé", .3/.4, .75)
E3 = [(1/3, b, 2/3-b) for b in (0, 2/3)]; R, N, J = np.eye(3)*100
v("Ellsberg", [pire(x, E3) for x in (R, N, J, R+J, N+J, (N+J)/2)], [100/3, 0, 0, 100/3, 200/3, 100/3])
v("Ellsberg max", [haut(N, E3), haut(R+J, E3)], [200/3, 100])
D = deux(.2, .6); v("pires", [pire(a, D) for a in (ble, tom, sor, mais)], [400, 390, 340, 340])
x, val = couverture([tom, sor], D); v("couverture", [x[0], val], [4/21, 414.2857], 1e-4); q = np.array([3/7, 4/7]); v("certificat", max(q @ np.array(a) for a in (ble, tom, sor)), 2900/7); x, val = couverture([ble, tom, sor], D); v("sans blé", [x[0], val], [0, 414.2857], 1e-4)
v("tomate-maïs", pire((np.array(tom)+mais)/2, D), 365); v("p=4/7", [900-850*4/7, 300+200*4/7], [414.2857]*2, 1e-4)
T = (160, 60); C = [(.3, .7), (.6, .4)]; v("titre", [pire(T, C), haut(T, C), np.dot((.7, .3), T), np.dot((.45, .55), T)], [90, 120, 130, 105])
# exercices
v("ex1", .5+.3+.3-1, .1); v("ex3", [.6+.7-1, .6], [.3, .6]); v("ex4", [1/2+1/3+1/4, 1-12/13], [13/12, .077], 5e-4)
for s, g in (("EH", .5*1-1+1-.2+.5*(.5-1)), ("H seul", .5-.2+.5*(.5-1)), ("ni", -.2+.25)): v("ex5 "+s, g, .05)
v("ex6", .24/.38, .632, 5e-4); v("ex7", [np.dot((.75, .25), a) for a in (tom, sor)], [687.5, 350])
v("ex10", [np.dot(p, (0, 100)) for p in ((.7, .3), (.4, .6))], [30, 60])
C14 = [(1/3, b, 2/3-b) for b in (10/90, 40/90)]; v("ex14", [pire(x, C14) for x in (R, N, J, N+J, R+J)], np.array([30, 10, 20, 60, 50])/.9)
v("ex15", [pire((30, 10), [(.7, .3), (.4, .6)])], 18)
C16 = [(.5, .3, .2), (.2, .3, .5)]; f, g = np.array([100, 0, 60]), np.array([0, 50, 100]); v("ex16", [pire(f, C16), pire(g, C16), pire((f+g)/2, C16)], [50, 35, 48.5])
v("ex18", [pire(tom, deux(.2, .5)), pire(sor, deux(.2, .5))], [475, 340]); T2 = (200, 80); C19 = [(.25, .75), (.5, .5)]; v("ex19", [pire(T2, C19), haut(T2, C19)], [110, 140])
v("ex20", [max((pire((160*x+(1-x)*100, 60*x+(1-x)*100), C), -x) for x in np.linspace(0, 1, 101))[0], pire(T, C)], [100, 90])
M = deux(.05, .2); v("ex21", [pire((1000, 400), M), 1000-.15*600, np.dot((.9, .1), (1000, 400))], [880, 910, 940])
pois = (200, 450); x, val = couverture([mais, pois], D); v("ex22", [x[0], val, pire(mais, D), pire(pois, D)], [5/17, 347.0588, 340, 250], 1e-3); v("ex22 p", 500/850, .588, 5e-4)
def village(t):                                                # assurance : paie I en cas de sécheresse, prix t ; I plafonné à l'écart
    A = np.array([ble, tom, sor], float)                        # variables x1..x3, I, z
    ub = [[*(-(A @ np.array(p))), t-p[1], 1] for p in D] + [[*-(A[:, 0]-A[:, 1]), 1, 0]]
    r = linprog([0, 0, 0, 0, -1], A_ub=ub, b_ub=[0, 0, 0], A_eq=[[1, 1, 1, 0, 0]], b_eq=[1], bounds=[(0, None)]*4+[(None, None)]); return r.x, -r.fun
x, val = village(.5); v("village .5", [x[1], x[3], val], [1, 850, 475], 1e-4)
for t in (.25, .4, .55): v("village", village(t)[1], 900-850*t, 1e-4)
for t in (.58, .65): v("village cher", village(t)[1], 414.2857, 1e-4)
v("c", [.7+.2, .5+.4-.7, .36/.54, 80, 110], [.9, .2, 2/3, pire((140, 40), [(.4, .6), (.7, .3)]), haut((140, 40), [(.4, .6), (.7, .3)])])
v("c4", [np.dot((.6, .4), a) for a in (tom, sor)], [560, 380]); C7 = deux(.5, .8); x, val = couverture([(800, 0), (100, 300)], C7); v("c7", [x[0], val, pire((800, 0), C7), pire((100, 300), C7)], [.2, 240, 160, 200], 1e-4)
print(ok, "contrôles justes,", ko, "écart(s)")
