# Enquete : cages prises au hasard (enroulements C3 et C5 de l'auteur comme simple source, puis marches de bascules), structure de tout F_e ~ F.
import sys,random,itertools,time; sys.dont_write_bytecode=True
P='/mnt/project-files/fullerenes-presque-miroirs/'
sys.path[:0]=[P+'scripts',P+'relecture']
from cartes import *
from recherche import wind,embed
from collections import Counter
mode,lo,hi,tmax=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); random.seed(lo); t0=time.time()
cnt=Counter(); vu=set(); nb=Counter()
def note(R,n):
    I=isole(R); aut,o=analyse(R); nb[(I,aut==1)]+=1
    for e,x in o:
        if aut==1 and x["ordre"]==6: print("ORDRE 6 ASYM n",n,"IPR",I,e,flush=True)
        cnt[('IPR' if I else 'non IPR','asym' if aut==1 else 'sym',x['sens'],'ordre',x['ordre'],'r',x['r'],'c',x['c'],'connexe' if x['connexe'] else 'NON connexe','disj' if x['disjointes'] else 'NON DISJ')]+=1
        if aut==1 and I: assert x['connexe'] and x['disjointes'] and x['c']==1 and x['ordre'] in (2,6) and x['sens']==-1
def inv(R):   # code canonique
    b=None; d=min(map(len,R))
    for v,r in enumerate(R):
        if len(r)!=5: continue
        for j in range(5):
            for s in (1,-1):
                num={v:0}; q=[(v,j)]; code=[]
                for x,k in q:
                    a=R[x]; code.append(len(a))
                    for t in range(len(a)):
                        y=a[(k+s*t)%len(a)]
                        if y not in num: num[y]=len(num); q.append((y,R[y].index(x)))
                        code.append(num[y])
                code=tuple(code)
                if b is None or code<b: b=code
    return b
def src(n):
    nf=n//2+2
    for st,en in (('h','h'),('h','v'),('v','h'),('v','v')):
        r=nf-(st=='h')-(en=='h')
        if r%3: continue
        L=list(itertools.combinations(range(r//3),4)); random.shuffle(L)
        for Q in L:
            d=[6]*(r//3)
            for p in Q: d[p]=5
            E=wind(d,st,en); K=embed(E) if E else None
            if K: yield K
if mode=='c3':       # chaque cage C3 IPR et toutes ses bascules, et bascules de deux liaisons
    for n in range(lo,hi+1,2):
        for K in src(n):
            if time.time()-t0>tmax: break
            if not isole(K): continue
            for S in [K]+[bascule(K,*e)[0] for e in basculables(K)]:
                h=hash(inv(S))
                if h in vu: continue
                vu.add(h); note(S,n)
elif mode=='marche': # exploration par bascules depuis une source, avec ou sans IPR
    for n in range(lo,hi+1,2):
        t1=time.time(); part=tmax/((hi-lo)//2+1); q=[]
        for K in src(n):
            q.append(K)
            if len(q)>30: break
        random.shuffle(q)
        while q and time.time()-t1<part:
            K=q.pop(random.randrange(len(q))); h=hash(inv(K))
            if h in vu: continue
            vu.add(h); note(K,n)
            for e in basculables(K):
                x=bascule(K,*e)
                if x: q.append(x[0])
print(mode,lo,hi,'cages (IPR?,asym?) :',dict(nb))
for k,v in sorted(cnt.items(),key=str): print('  ',v,k)
