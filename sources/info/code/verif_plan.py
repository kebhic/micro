from math import sqrt, log
from fractions import Fraction as F
from scipy.optimize import minimize_scalar, brentq
# 1 semer
def bulletin(q):  # juste avec proba q ; A 100/0, B 40
    return .5*max(100*q,40)+.5*max(100*(1-q),40)
print('bulletin', bulletin(.5),bulletin(.6),bulletin(.8),bulletin(1))
# 2 chercher
print('recherche', [ (c,sqrt(200*c)) for c in (2,8)])
# 3 persuader
print('persuader', .3/.5)
# 4 voitures
print('voitures 60-100', 36/.4,(90-60)/40)
# 5 preuve possible une fois sur deux
print('silence', -100+sqrt(20000))
# 6 assurance
W,L=2800,2400; u=sqrt
sep=.8*52+.2*28
print('H',W-.5*L,'L',52**2,28**2,'prime',W-52**2,'couverture',(W-52**2)/.2, 'incit', .5*52+.5*28)
print('sans',.8*u(W)+.2*u(W-L),'sep',sep,'secret leve',u(W-.2*L), 'H sans', .5*u(W)+.5*u(W-L))
def best(l): # l = part H, meilleur contrat commun pour B
    p=l*.5+(1-l)*.2
    f=lambda z:-(.8*u(W-p*z)+.2*u(W-L+z-p*z))
    r=minimize_scalar(f,bounds=(0,L),method='bounded'); return -r.fun,r.x
print('seuil part H', brentq(lambda l:best(l)[0]-sep,.001,.9)); print(best(.05),best(.5))
# 7 courbes
q=30/40; print('sante',q,100-60*q, 'cout moyen total',70-20, 'perte', 30*(1-q)-10*(1-q*q))
# 8 effort
print('effort', 2+sqrt(2304), .8*50+.2*40-3, u(W-.2*L)-3, .8*u(W)+.2*u(W-L)-3, 'prime',W-2500,'couv',(W-2500)/.2, 'incit',.3*10)
# 9 credit
g=lambda D:(.8*.9*(D<=130)+.2*.5*(D<=200))*D/ (.8*(D<=130)+.2)
print('credit',g(130),g(131),g(200)); print('dette',[(.95-sqrt(.9025-.75))/.005, 200-sqrt(40000-4*75*100)])
# 10 salaire
print('chomage', .05/(((60-50)/20)-.05))
# 11 prix
print('prix',[.5*log(1+1/(1+l*l)) for l in (0,.5,1)])
# 12 suivre
p=F(2,3); print('cascade fausse',(1-p)**2/(p*p+(1-p)**2))
