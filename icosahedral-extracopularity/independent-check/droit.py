import subprocess, itertools, sys
from g6 import g6decode
G='/tmp/revue-ico/src/pynauty-2.8.8.1/src/nauty2_8_8/geng'
best={}  # (k,d) -> max weight
for l in range(1,13):
    out=subprocess.run([G,'-fq',str(l)],capture_output=True,text=True).stdout.split()
    cnt=0
    for s in out:
        n,adj,E=g6decode(s); cnt+=1
        # independent check: any two vertices <= 1 common neighbour
        for i in range(n):
            for j in range(i+1,n):
                assert bin(adj[i]&adj[j]).count('1')<=1
        for d in range(0,min(l,12-l)+1):
            k=l+d; m=best.get((k,d),-1)
            for D in itertools.combinations(range(n),d):
                w=[1]*n
                for v in D: w[v]=2
                tot=sum(w[a]*w[b] for a,b in E)
                if tot>m: m=tot
            best[(k,d)]=m
    print("l",l,"graphs",cnt,flush=True)
for k in range(2,13):
    row=[(d,best[(k,d)]) for d in range(0,k//2+1) if (k,d) in best]
    print(k,max(v for _,v in row),row)
