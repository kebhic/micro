# Contrôles numériques du chapitre 7 : python code/verif_ch07.py
import numpy as np
from math import sqrt
from scipy.optimize import brentq
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
class Marche:            # P = p0-p1 t ; cout du dernier M = m0-m1 t
    def __init__(s, p0, p1, m0, m1): s.p0, s.p1, s.m0, s.m1 = p0, p1, m0, m1
    P = lambda s, t: s.p0-s.p1*t
    M = lambda s, t: s.m0-s.m1*t
    A = lambda s, t: s.m0-s.m1*t/2
    S = lambda s, t: (s.p0-s.m0)*t-(s.p1-s.m1)*t*t/2
    def eq(s, aide=0): return 1. if s.P(1)+aide >= s.A(1) else (s.p0+aide-s.m0)/(s.p1-s.m1/2)
    def best(s): t = np.linspace(0,1,300001); return t[s.S(t).argmax()]
    def avec(s, lam): t = np.linspace(s.eq(),1,300001); v = s.S(t)-lam*t*(s.A(t)-s.P(t)); i = v.argmax(); return [t[i], s.A(t[i])-s.P(t[i]), v[i]]
X = Marche(120,90,100,60)
P5, M5 = np.array([111,93,75,57,39.]), np.array([94,82,70,58,46.]); A5 = M5.cumsum()/np.arange(1,6)
c("voisins", A5, [94,88,82,76,70]); c("voisins gain", (P5-M5).cumsum(), [17,28,33,32,25]); c("discret=continu", [X.P(.1),X.M(.3)], [111,82])
c("marche", [X.eq(), X.P(X.eq()), X.S(X.eq()), X.best(), X.S(2/3), X.S(1), X.A(1), X.S(2/3)-X.S(1/3)], [1/3,90,5,2/3,6.667,5,70,1.667])
t = (np.arange(200000)+.5)/200000; g = np.where(t < 1/3, 20, X.P(t)-70); c("qui", [(g<0).mean(), g.min(), g.mean(), np.maximum(g,0).mean()], [.444,-40,0,8.889])
Y = Marche(120,90,95,60); c("moins cher", [Y.eq(), Y.S(Y.eq()), Y.S(1), Y.P((1+Y.eq())/2)-Y.M((1+Y.eq())/2), Y.best()], [.4167,7.813,10,3.75,.8333])
c("milieu", [m.S(1)-m.S(m.eq()) for m in (X,Y)], [(1-m.eq())*(m.P((1+m.eq())/2)-m.M((1+m.eq())/2)) for m in (X,Y)])
c("aide", [X.eq(20), X.P(2/3), X.A(2/3), 2/3*20], [2/3,60,80,13.333]); c("aide10", [X.eq(10), X.S(.5), .5*10], [.5,6.25,5]); c("chere", X.avec(.3), [.3939,3.636,5.121]); c("chere1", X.avec(.1), [.5238,11.43,5.762]); c("aide20 chere", 6.667-.3*13.333, 2.667)
z = 60*t-20; k = t >= 1/3; v = X.S(t)+.3*z*(1-t); c("amende chere", [t[k][v[k].argmax()], v[k].max()], [2/3,8.667]); c("correction", X.A(2/3)-X.M(2/3), 20)
# aide financee par tous = amende rendue a tous
for s in (10,20): u = X.eq(s); a = np.where(t<u, X.P(t)-X.A(u)+s, 0)-s*u; b = np.where(t<u, X.P(t)-X.A(u), -s)+s*(1-u); c("equivalence", a[::5000], b[::5000])
Z = Marche(100,60,40,-20); c("envers", [Z.eq(), Z.best(), Z.S(Z.eq()), Z.S(.75), Z.S(1), Z.P(.75)-Z.A(.75), Z.P(Z.eq()), Z.M(Z.eq()), Z.M(.75)], [.857,.75,22.04,22.5,20,7.5,48.57,57.14,55]); c("taxe", .75*7.5, 5.625)
c("deuxprix", [(.5*X.A(.5)-X.A(1/3)/3)/(1/6), X.M(5/12), X.P(.5), X.A(.5)], [75,75,75,85]); c("e16", [(4/9*X.A(4/9)-30)/(1/9), X.A(4/9), X.P(4/9)], [76.67,86.67,80])
c("e15", (.4*75-.2*70)/.2, 80)
# base obligatoire
def base(h, I): r = (1+h)/4; x = sqrt(64+(.5-r)*I); mp = 82-(r-.25)*I; w = (-x+sqrt(x*x+4*(mp-x*x)))/2; return [x*x, x+w/2, (x+w)**2, (x-w)**2]
def meil(h): I = np.linspace(0,72,7201); u = [base(h,i)[1] for i in I]; j = int(np.argmax(u)); return [I[j], u[j]]
c("base20", [*meil(.2), 19.23/72, .3*19.23, *base(.2,19.23)], [19.23,8.9233,.267,5.77,67.85,8.9233,92.35,47.12], .012); c("base10", [*meil(.1), 48.18/72, .275*48.18, *base(.1,48.18)], [48.18,8.9715,.669,13.25,74.84,8.9715,86.34,64.16], .012); c("base30", meil(.3), [0,8.9155])
c("e17", base(.2,10)[:2], [66,8.9215], 5e-4); c("e19", base(.3,10)[:2], [65.75,8.907], 5e-4); c("base72", [base(.2,72)[0], base(.2,72)[1]], [78.4,8.854]); c("transfert", [.2*19.23, .05*19.23], [3.846,.96])
T = 8.9155; f = lambda h: [100-72*(1+h)/4, sqrt(100-72*(1+h)/4), (1-h)*T+8*h, ((1-h)*T+8*h)**2]
c("voile", f(.5)+f(.3)[:3]+f(.2)[:3], [73,8.544,8.458,71.53,76.6,8.752,8.641,78.4,8.854,8.732]); c("voile base", .8*8.9233+.2*sqrt(67.85), 8.786); c("argent", .5*(73-64)-.5*(T*T-73), 1.26)
c("savent", [(10+sqrt(28))/2, ((10+sqrt(28))/2)**2, sqrt(64)], [7.646,58.46,8]); c("secours", [(10+6)/2, 64-18, sqrt(50), (10+4)/2, (2*sqrt(50)-10)**2, (10+5)/2], [8,46,7.071,7,17.16,7.5]); c("secours2", [50+14, 18-14], [64,4])
# exercices
B, C = np.array([100,85,70,55,40.]), np.array([80,70,60,50,40.]); c("e1", [*(C.cumsum()/np.arange(1,6)), *(B-C).cumsum()], [80,75,70,65,60,20,35,45,50,50])
E3 = Marche(100,50,80,40); c("e3", [E3.eq(), E3.P(E3.eq()), E3.S(1), E3.S(E3.eq())], [2/3,66.67,15,11.11]); c("e4", Marche(100,20,80,40).eq(), 1)
E5 = Marche(120,90,100,50); c("e5", [E5.eq(), E5.best(), E5.S(1), E5.S(E5.eq())], [.3077,.5,0,4.26]); c("e8", [30+40, X.S(1)+70], [70,75])
E14 = Marche(110,50,50,-30); c("e14", [E14.eq(), E14.best(), E14.S(E14.eq()), E14.S(.75), E14.S(1)], [.923,.75,21.30,22.5,20])
K = Marche(150,100,110,60); K2 = Marche(150,100,120,60); c("coop", [K.eq(), K.P(K.eq()), K.best(), K.S(1), K.S(K.eq())], [.5714,92.86,1,20,16.33]); c("coop2", [K2.eq(), K2.P(K2.eq()), K2.best(), K2.S(1), K2.S(K2.eq()), K2.A(1), K2.A(.75)-K2.P(.75), K2.S(.75)], [.4286,107.14,.75,10,9.184,90,22.5,11.25]); c("coop3", K2.avec(.2), [.5294,7.059,9.529])
c("compl", [Marche(90,50,70,50).eq(), X.eq(40)], [.8,1])
c("taxe hopital", [(sqrt(82)+sqrt(18))/2, ((sqrt(82)+sqrt(18))/2)**2], [6.649,44.21]); c("amendes", [(X.eq(z), X.A(X.eq(z)), X.S(X.eq(z))) for z in (0,10,20,30,40)], [(1/3,90,5),(.5,85,6.25),(2/3,80,6.667),(5/6,75,6.25),(1,70,5)])
print(ok, "bons,", ko, "écarts")
