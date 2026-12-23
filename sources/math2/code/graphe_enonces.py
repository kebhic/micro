"""Dépendances entre énoncés : cercles, renvois en avant, énoncés sans preuve.

À lancer depuis le dossier math2/.
"""
import re,glob,sys
sys.setrecursionlimit(9999)
K='thm|prp|lem|cor'
pos={};stm={};prf={};n=0
for f in sorted(glob.glob('chapitres/ch*.qmd')):
    L=open(f).read().split('\n'); i=0; last=None
    while i<len(L):
        m=re.match(r'(:{3,}) \{#((?:%s)-[\w-]+)'%K,L[i]); p=re.match(r'(:{3,}) \{\.proof',L[i])
        if m or p:
            c=(m or p)[1]; j=i+1
            while L[j].strip()!=c: j+=1
            t='\n'.join(L[i+1:j])
            if m: last=m[2]; n+=1; pos[last]=(n,f[10:14],i+1); stm[last]=t
            else: prf.setdefault(last,[]).append((n,i+1,t))
            i=j
        i+=1
print(len(stm),'énoncés',len(prf),'avec preuve')
print('sans preuve:',[(k,pos[k][1:]) for k in stm if k not in prf])
G={k:set(re.findall(r'@((?:%s)-[\w-]+)'%K,' '.join(t for _,_,t in v))) for k,v in prf.items()}
for k,s in G.items():
    for d in s:
        if d not in pos: print('??',k,d)
        elif pos[d][0]>=pos[k][0]: print('EN AVANT',k,pos[k],'->',d,pos[d])
st={}
def dfs(k,path):
    st[k]=1
    for d in G.get(k,()):
        if st.get(d)==1: print('CYCLE',path+[k,d])
        elif d not in st: dfs(d,path+[k])
    st[k]=2
for k in G:
    if k not in st: dfs(k,[])
