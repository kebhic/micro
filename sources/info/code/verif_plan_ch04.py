# Nombres du plan du chapitre 4
import numpy as np
# deux qualités : vendeur 60/20, acheteur 80/30
print('part de bonnes nécessaire', (60-30)/(80-30), 'moyenne a 0,5', .5*80+.5*30)
# continu : theta uniforme 0-100, acheteur theta+20 : p = p/2+20
for a in (10,20,30,50): print('bonus',a,'prix',2*a,'part vendue',min(1,2*a/100),'gain',a*min(1,2*a/100),'sur',a)
# proportionnel : k theta
for k in (1.5,2,2.5): print('k',k,'valeur moyenne au prix p',k/2,'p')
# trois qualites a parts egales
s=[20,50,90]; b=[40,80,110]
for p in range(0,121,10):
    T=[i for i in range(3) if s[i]<=p]
    if T: print(p, 'vendus',len(T),'valeur moyenne',round(np.mean([b[i] for i in T]),1))
print('gain eq bas',20/3,'eq haut',(20+30)/3,'tout',(20+30+20)/3)
# subvention : prix 90 pour tous
print('deficit par vente au prix 90', 90-230/3)
# attendre : deux periodes, bonus 20, patience d
for d in (0,.1,.25,.4,.5,.9):
    t1=max(0,40-80*d); p1=t1/2+20; t2=t1+40
    print('d',d,'t1',t1,'p1',p1,'t2=p2',t2,'vendus',t2,'gain',round((t1*20+d*(t2-t1)*20)/100,2),'sans attendre 8')
# en savoir plus : personne ne sait -> tout se vend au prix 70 ; vendeur sait -> 40 %
print('ignorance commune : vendeur 50, acheteur 70, gain 20 ; vendeur informe : gain 8')
# vendeur qui ne sait que "sous ou au-dessus de x" (theta uniforme, bonus 20)
for x in (20,40,60,80):
    lo,hi=x/2,(x+100)/2; tous=70>=hi
    print('seuil',x,'garde du bon lot',hi,'prix si tous',70,'tous vendent',tous,'gain',20 if tous else 20*x/100)
# l'Etat rachete les moins bons (types 0 a t) au prix t+40, bonus 20
for t in (0,10,20,40,60): print('rachat',t,'prix',t+40,'vendus',t+40,'gain cree',(t+40)*20/100,'cout net',t*(t+40-(t/2+20))/100)
# assurance : perte 100, risque uniforme, pret a payer 1,5 fois sa perte moyenne
P=50/(1-1/3); print('assurance : prix',P,'assures : risque au moins',P/150)
