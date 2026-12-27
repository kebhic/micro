# Annexe A : le dossier des deux minoteries, recalcule. Lancer depuis le dossier du volume.
from scipy.optimize import minimize_scalar
ok=ko=0
def c(n,x,y,t=.06):
    global ok,ko
    if abs(x-y)<=t: ok+=1
    else: ko+=1; print('ECART',n,x,y)
q=lambda p,r:190-2*p+.8*r
best=lambda f:minimize_scalar(lambda p:-f(p),bounds=(66,140),method='bounded',options={'xatol':1e-10}).x
c('perte critique',.05/.4*100,12.5); c('elasticite',1/.35,2.9); c('ventes',q(100,100),70); c('seule, 100 est le mieux',best(lambda p:(p-65)*q(p,100)),100,1e-4)
c('report',.8/2,.4,1e-9); c('proportionnel',25/.75,33,.5); c('economie',35*.4/.6,23.3); c('part du cout',35*.4/.6/65*100,36,.5); c('sixieme',4/(35*.4/.6)*6,1,.05)
for e,p in((0,111.7),(4,109.7),(35*.4/.6,100)): c('unies',best(lambda x:(x-65+e)*q(x,x)),p)
c('a 108',q(108,108),60.4); assert (108-61)*2*q(108,108)>2*35*70; c('report 10 %',35*.1/.9,3.9); c('pente',2000*35,70000)
print(ok,'bons,',ko,'ecarts')
