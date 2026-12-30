# controle : 2 log|det B| <= somme_v phi(v) sur matrices aleatoires, phi calcule directement (sans l'enumeration)
import random, math
from fractions import Fraction
exec(open('neighbourhoods.py').read().split("def canon")[0])
random.seed(3); K=math.log(1.5574); worst=-9; n=0; w2=-9
def comp(M):
    q=len(M); seen={0}; st=[0]
    while st:
        i=st.pop()
        for j in range(q):
            if j not in seen and any(M[i][c]&M[j][c] for c in range(q)): seen.add(j); st.append(j)
    return len(seen)==q
while n<4000:
    q=random.randint(4,16); M=[[0]*q for _ in range(q)]
    for _ in range(12*q):
        i,j=random.randrange(q),random.randrange(q)
        if not M[i][j] and sum(M[i])<3 and sum(r[j] for r in M)<3: M[i][j]=1
    d=abs(det(M))
    if d==0: continue
    n+=1; t=0
    for v in range(q):
        N=[u for u in range(q) if u!=v and any(a&b for a,b in zip(M[u],M[v]))]; I=[v]+N
        t+=phi([[sum(a&b for a,b in zip(M[x],M[y])) for y in I] for x in I],len(N))
    worst=max(worst,2*math.log(d)-t); 
    if q>7 and comp(M): w2=max(w2,math.log(d)/q)
print("max(2log|det|-somme phi) = %.3e (doit etre <=0) ; connexes q>7 : max |det|^(1/q)=%.4f"%(worst,math.exp(w2)))
