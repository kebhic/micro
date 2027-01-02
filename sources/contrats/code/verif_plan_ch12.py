# Plan du chapitre 12 : nombres et enonces, par recherche directe.
import numpy as np
ok=ko=0
def v(n,b):
    global ok,ko
    if b: ok+=1
    else: ko+=1; print('ECART',n)
pr=lambda a,b,d=.01:np.allclose(a,b,atol=d)
p,q,X,B,I=.8,.5,150,15,100
W=np.linspace(0,400,400001)
# la plus petite recompense (si reussite) qui fait travailler
w=W[np.argmax(p*W>=q*W+B-1e-9)]; v('promettre',pr(p*(X-w),80) and p*X-I==20 and q*X+B<I)
v('levier',pr(1/(1-.8),5) and pr(5*.2,1))
# deux projets : paye seulement si les deux reussissent ; on compare 0, 1 ou 2 paresses
g=(p*p*W>=p*q*W+B-1e-9)&(p*p*W>=q*q*W+2*B-1e-9); w2=W[np.argmax(g)]
v('deux projets',pr(w2,76.92) and pr(p*p*w2,49.23) and pr(2*I-(2*p*X-p*p*w2),9.23))
# surveiller : la tentation tombe a 9 ; surveiller coute 3, et doit etre prouve par un enjeu
wb=9/.3; wm=3/.3; v('surveiller',pr(p*(X-wb-wm),88) and pr(p*wm-3,5) and pr(I-88-5,7) and p*X-I-3==17)
# un coup dur : 60 au depart, puis 100 de plus une fois sur quatre
v('tenir',60+.25*100==85 and 85-80==5 and 120-85==35 and .75*80==60 and .75*120-60==30 and 80<100<120)
# qui decide : (argent, attachement) selon l'etat et l'action
bon={'garder':(100,40),'vendre':(110,0)}; mal={'garder':(20,40),'vendre':(70,0)}
inv=lambda e:max(e.values(),key=lambda z:z[0]); best=lambda e:max(e.values(),key=sum)
v('qui decide',inv(bon)==(110,0) and best(bon)==(100,40) and inv(mal)==best(mal)==(70,0) and .5*110+.5*70==90 and .5*100+.5*(70-40)==65 and .5*100+.5*70==85 and .5*140+.5*70==105)
# trop de dettes : 100 une fois sur deux, dette 80, projet sur : 30 rapporte 40
pat=lambda D,inv:.5*max(100+40*inv-D,0)+.5*max(40*inv-D,0)-30*inv; cre=lambda D,inv:.5*min(100+40*inv,D)+.5*min(40*inv,D)
v('dettes',pat(80,0)==10 and pat(80,1)==0 and cre(80,0)==40 and pat(50,1)==15 and cre(50,1)==45)
v('bornes',cre(40,1)==40 and pat(60,1)==10)
print(ok,'bons,',ko,'ecart')
