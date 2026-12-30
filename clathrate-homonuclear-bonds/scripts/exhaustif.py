# toutes les supermailles de n mailles, n <= NMAX : existe-t-il un arrangement a 17 ? (utilise la caracterisation de l'egalite)
import sys; from cherche import *
for n in range(1,int(sys.argv[1])+1):
    oui=[];tot=0
    for a in range(1,n+1):
        for d in range(1,n+1):
            if n%(a*d): continue
            f=n//(a*d)
            for b,c,e in itertools.product(range(d),range(f),range(f)):
                K=[[a,b,c],[0,d,e],[0,0,f]]; tot+=1; r=resout(K)
                if r: oui.append((K,sum(r.values()),[q for q in range(46*n+1) if q!=23*n and resout(K,q)] if n<=4 else None))
    print(n,"mailles :",tot,"supermailles, avec solution :",len(oui),oui,flush=True)
