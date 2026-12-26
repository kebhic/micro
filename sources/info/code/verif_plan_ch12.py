# Nombres du plan du chapitre 12 : deux puits, un seul est bon ; chacun a raison deux fois sur trois
from fractions import Fraction as F
from math import comb
p=F(2,3); q=1-p
maj=lambda n,p=p: sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(n//2+1,n+1))
print('vote',[(n,round(float(maj(n)),4)) for n in (1,3,11,101)])
print('file fausse',q*q/(p*p+q*q),'attente moyenne',2/(p*p+q*q)); print('selon p',[(x,round((1-x)**2/(x*x+(1-x)**2),3)) for x in (.55,.6,2/3,.8,.9)])
# file de N personnes : gain total (nombre de bons choix), n premiers isoles, puis chacun voit tout
def suite(N,n):   # loi de k apres n choix isoles, puis regle ordinaire (|k|>=2 : on suit)
    P={0:F(1)}; tot=F(0)
    for i in range(N):
        Q={}
        for k,w in P.items():
            if i<n or abs(k)<2:
                tot+=w*p; Q[k+1]=Q.get(k+1,0)+w*p; Q[k-1]=Q.get(k-1,0)+w*q
            else: tot+=w*(k>0); Q[k]=Q.get(k,0)+w
        P=Q
    return float(tot)
N=100; T=[(suite(N,n),n) for n in range(0,40)]; print('N=100 sans regle',T[0][0],'meilleur',max(T),'n=11',T[11][0])
# expert en premier (0,8) puis novices : le deuxieme suit toujours
print('expert premier 0.8'); 
# deux novices, puis l'expert : l'expert suit son avis si k=0 ; si |k|=2 cote 4 contre 4 : egalite, il suit son avis
r=F(4,5); bon=F(0)
for a,pa in ((1,p),(-1,q)):
    for b,pb in ((1,p),(-1,q)):
        for e,pe in ((2,r),(-2,1-r)):   # le poids de l'expert vaut deux avis de novice (cote 4)
            k=a+b+e; w=pa*pb*pe
            if abs(k)>=2: bon+=w*(k>0)
            else: # k=0 : on repart, file ordinaire
                bon+=w*(p*p/(p*p+q*q))
print('expert troisieme, foule finale juste',bon,float(bon))
# annonce publique contraire, aussi sure qu'un avis : cote 4 -> 2 ; avis contraire -> 1 : la file se defait
print('cote',4/2,4/2/2)
# un sur vingt sait vraiment : chance que la fausse file dure encore apres n
print('durer',[(n,round(.95**n,3)) for n in (20,60,100)])
# prix : 80 ou 120, avis public pi, chacun suit son avis
for pi in (.5,.8,.98): g=lambda s:pi*s/(pi*s+(1-pi)*(1-s)); print(pi,80+40*pi,80+40*g(2/3),80+40*g(1/3))
