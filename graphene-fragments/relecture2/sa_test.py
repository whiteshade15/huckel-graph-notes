import subprocess,sys
from th4 import Sa,lemD
B=sys.argv[1]; tot=0; imp=0; bad=[]
KK={1:40,2:40,3:40,4:36,5:36,6:24,7:24,8:26,9:26,10:22,11:22}
for p in range(1,12):
    for ka in (0,1,2,3):
        K=KK[p]; o=subprocess.run([B,str(p),str(ka),str(K)],capture_output=True,text=True).stdout.splitlines(); seen=set(); ni=0
        for l in o:
            A,C=l.split(':'); a=list(map(int,A.split())); C=list(map(int,C.split())); seen.add(tuple(a))
            if ka%2==0: k=ka//2; ce=(a[k],a[(k+3)%6]); ech=[a[(k+1)%6],a[(k+2)%6]]
            else: k=(ka-1)//2; ce=(0,0); ech=[a[(k-i)%6] for i in range(3)]
            t=Sa(ech,ce[0],ce[1],K); tot+=1; ni+=ce[0]%2 or ce[1]%2
            if t!=C: bad.append((p,ka,a,C[:12],t[:12]))
        # tous les types symetriques attendus sont-ils apparus ?
        import itertools
        att={a for a in itertools.product(range(p+1),repeat=6) if sum(a)==p and all(a[i]==a[(ka-i)%6] for i in range(6))} if p<=7 else None
        imp+=ni; print("p",p,"kappa",ka,"K",K,"types",len(seen),"centraux impairs",ni,"types manquants",None if att is None else len(att-seen),flush=True)
print("total",tot,"dont centraux impairs",imp,"desaccords",len(bad),bad[:5])
