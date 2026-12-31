import json,re,sys
import os
D=os.path.dirname(os.path.abspath(__file__))+'/'  # ordre de la permutation cachee, voir note, theoreme 1
txt=open(D+'sortie-attendue.txt').read()
def isos(A,S,W):
    n=len(A);V=[x for x in range(n) if x not in S];G=lambda x,R:[y for y in A[x] if y not in R]
    order=[V[0]];par={};
    for x in order:
        for y in G(x,S):
            if y not in order: order.append(y);par[y]=x
    out=[]
    sys.setrecursionlimit(5000)
    def rec(k,f,used):
        if k==len(order): out.append(dict(f));return
        x=order[k]
        for c in ([v for v in range(n) if v not in W] if k==0 else G(f[par[x]],W)):
            if c in used or len(G(c,W))!=len(G(x,S)):continue
            if all(f[y] in A[c] for y in G(x,S) if y in f):
                f[x]=c;used.add(c);rec(k+1,f,used);del f[x];used.discard(c)
    rec(0,{},set());return out
for c in('128A','128B','198A','198B'):
    A=json.load(open(D+'cage%s.json'%c))['voisins']
    b=txt.split('cage'+c)[1].split('CONTRE')[0]
    M=[]
    for q in re.findall(r'\((\d+), (\d+)\) -> \((\d+), (\d+)\)',b):
        q=list(map(int,q)); M+=[(q,f) for f in isos(A,set(q[:2]),set(q[2:])) if any(f[x]!=x for x in f)]
    # permutation de reference
    best=[]
    for q0,f0 in M:
      for s in(0,1):
        P=dict(f0);P[q0[0]],P[q0[1]]=q0[2+s],q0[3-s]
        I={v:k for k,v in P.items()}
        o=1;Q=dict(P)
        while any(Q[x]!=x for x in Q): Q={x:P[Q[x]] for x in Q};o+=1
        best.append((sorted(min(sum(f[x]!=R[x] for x in f) for R in(P,I)) for q,f in M),o))
    print(c,len(M),sorted(set(map(str,best))))
