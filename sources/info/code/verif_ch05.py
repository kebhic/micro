# Contrôles numériques du chapitre 5 : python code/verif_ch05.py
import numpy as np
ok = ko = 0
def c(nom, a, b, tol=6e-3):
    global ok, ko
    if np.allclose(np.array(a, float), np.array(b, float), atol=tol): ok += 1
    else: ko += 1; print("ECART", nom, a, b)
N = 200000; T = (np.arange(N)+.5)/N*100; S = 100*np.sqrt(T/100)
def silence(t, cout=0., pi=1., n=0., bas=None):
    """prix du silence : point fixe, par bissection (croissance de x - moyenne)"""
    mu = t.mean(); lo, hi = t.min(), mu if pi < 1 or n > 0 or cout > 0 else t.max()
    def moy(s):
        k = t <= s+cout
        num = (1-pi)*mu+pi*(t*k).mean(); den = (1-pi)+pi*k.mean()
        return n*mu+(1-n)*(num/den if den > 0 else t.min())
    lo, hi = t.min(), t.max()
    for _ in range(80):
        m = (lo+hi)/2
        if moy(m) >= m: lo = m
        else: hi = m
    return lo
# 5.1
c("cascade", [100/2**k for k in range(1,8)], [50,25,12.5,6.25,3.125,1.5625,.78125]); c("fin", silence(T), 0, .01)
q = np.array([20,50,80.]); c("trois", [q.mean(), q[:2].mean(), q[:1].mean()], [50,35,20])
c("e2", [40+60/2**k for k in range(1,5)], [70,55,47.5,43.75]); c("e4", [(50+80)/2, 65-50, 65-20], [65,15,45])
c("e3", [3, (1+2)/2., np.mean([1,2,3])], [3,1.5,2])
# 5.2
def cout(k, t=T): s = silence(t, k); f = (t > s+k).mean(); return [s, s+k, f, f*k]
c("c10", cout(10), [10,20,.8,8], .01); c("c15", cout(15), [15,30,.7,10.5], .01); c("c20", cout(20), [20,40,.6,12], .02)
g = np.maximum(T-10, 10); c("gagnent", [(g > 50).mean(), g.mean()], [.4,42], .01)
z = np.linspace(0,50,5001); w = z*(1-z/50); c("gaspille", [z[w.argmax()], w.max()], [25,12.5]); c("carre", cout(10,S), [20,30,.91,9.1], .01); c("carre max", 100-S.mean(), 33.33, .01)
c("obliger", [50-10, 50-8], [40,42])
# 5.3
f = lambda p: 100*np.sqrt(1-p)/(1+np.sqrt(1-p))
for p, s in ((.5,41.42),(.8,30.90),(.9,24.03),(.75,33.33),(.36,44.44),(8/9,25)): c("dye", [silence(T,0,p), f(p)], [s,s], .01)
s = f(.5); c("montrent", [.5*(1-s/100), .5*s/100, .5*(50-s), .5*np.maximum(s-T,0).mean(), 50-s], [.2929,.2071,4.289,4.289,8.579], .003)
c("soupcon", [.5*s/100/(.5+.5*s/100)], [.2929], .001); c("cache moyen", s-s/2, 20.71)
G = lambda t, p: ((1-p)*50+p*t*t/200)/((1-p)+p*t/100); tt = np.linspace(0,100,100001)
c("minimum", [tt[G(tt,.5).argmin()], G(tt,.5).min(), G(20,.5), G(70,.5)], [s,s,43.33,43.82], .01)
c("deux", [100*(1-.5)/(2-.5), 100*.2/1.2], [33.33,16.67]); c("e11", 40+60*s/100, 64.85); c("visible", [s+(100-s)**2/200, (s+s+(100-s)**2/200)/2], [58.58,50])
# 5.4
g = lambda s: np.maximum(T-s,0).mean()
c("test", [g(50), g(0)], [12.5,50]); c("devier", [g(50)-20, 50+g(50)-20, 50-20], [-7.5,42.5,30]); r = np.sqrt(50/20)-1; c("tiers", [r, 1-r*r, f(1-r*r), g(f(1-r*r))], [.5811,.6623,36.75,20], .01)
c("e14", [g(50)-10, 40], [2.5,40]); c("tests50", [g(f(p)) for p in (.25,.5,.75)], [14.36,17.16,22.22], .01)
c("utile", [50+25-20, np.maximum(T+15,50).mean()-50, 50+15-20], [55,21.125,45], .01)
# 5.5
for n, x in ((.25,20),(.5,33.33),(.2,16.67),(.6,37.5),(.75,42.86)): c("naifs", [silence(T,0,1,n), 100*n/(1+n)], [x,x], .01)
x = 100/3; c("perte", [x/2, 50-x/2, x/100*.5*(50-x/2), np.maximum(x-T,0).mean()], [16.67,33.33,5.556,5.556], .01); c("e18a", [.2*.25*40, 20*20/200], [2,2])
xs = silence(T,10,1,.5); c("e19", [xs, xs+10, .5*(xs+10)/100*(50-(xs+10)/2), 10*(1-(xs+10)/100)], [36.67,46.67,6.222,5.333], .01)
# 5.6
R = z*(1-2*z/100); c("certif", [z[R.argmax()], R.max(), 1-2*25/100], [25,12.5,.5]); c("deux certif", [5*(1-.1), 50-5], [4.5,45])
c("seuil", [50*(1-.2), (20+100)/2-20/2, 50*.5], [40,50,25]); R = (z-10)*(1-z/50); c("examen", [z[R.argmax()], R.max()], [30,8])
# 5.7
c("sante", [50**.5, .5*10, (10+8)/2, 82**.5], [7.071,5,9,9.055]); 
def avec4(k, a=20):  # vente du chapitre 4, avec preuve au prix k
    lo, hi = 0., 200.
    for _ in range(80):
        p = (lo+hi)/2; m = (T <= p-a+k) & (T <= p) if k < a else T <= p
        if m.any() and T[m].mean()+a >= p or not m.any(): lo = p
        else: hi = p
    p = lo; m = (T <= p-a+k) & (T <= p); return [p, m.mean(), a*m.mean()+(a-k)*(~m).mean()]
c("cree5", avec4(5), [25,.1,15.5], .01); c("cree10", avec4(10), [30,.2,12], .01)
for k in range(1,20,2): c("cree", avec4(k)[2], 20-k+k*k/50, .02)
c("racines", [20-20+400/50, 20-30+900/50], [8,8])
# 24
u = T/5; c("notes", [silence(u), *cout(2,u), silence(u,0,.5), silence(u,0,1,.5), 10], [0,2,4,.8,1.6,8.284,6.667,10], .01)
c("notes couts", [.5*np.maximum(8.284-u,0).mean(), 10-8.284], [.858,1.716], .003); c("compl", [10/2**k for k in range(1,5)], [5,2.5,1.25,.625])
print(ok, "bons,", ko, "écarts")
