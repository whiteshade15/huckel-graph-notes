# python3 somme.py N : additionne les 4 sorties et compare aux suites OEIS
import sys,collections
N=int(sys.argv[1]); d='journaux/'
H=collections.Counter(); T=collections.Counter(); K=collections.Counter()
for p in range(4):
    for l in open(d+'benz_%d_%d.txt'%(N,p)):
        s=l.split()
        if s[0]=='H':
            for j in (2,3,4): H[int(s[1]),j]+=int(s[j])
        else:
            h,k,t,kk=map(int,s); T[h,k]+=t; K[h,k]+=kk
def div(x):
    assert x%12==0; return x//12
print('fixes   ',[H[h,2] for h in range(1,N+1)])
print('libres  ',[div(H[h,3]) for h in range(1,N+1)])
print('sanstrou',[div(H[h,4]) for h in range(1,N+1)])
print('ni=1 tous',[div(T[h,1]) for h in range(3,N+1)])
oeis={0:('cata',[]),2:('A141786',[1,3,13,62,287,1352,6256,28737,130665]),4:('A141787',[2,9,58,333,1907,10552,57019,300833]),
 6:('A141788',[1,8,46,337,2191,13805,83376]),8:('A141789',[3,34,264,2085,14896,653556]),10:('A141790',[1,20,213,1836,14693])}
for k in range(0,2*N,2):
    v=[div(K[h,k]) for h in range(1,N+1)]
    while v and v[0]==0: v.pop(0)
    if not v: continue
    name,ref=oeis.get(k,('',[]))
    h0=min(h for h in range(1,N+1) if K[h,k])
    print('ni=%d Kekule, depuis h=%d %s'%(k,h0,name),v)
    if ref:
        m=min(len(ref),len(v)); print('   OEIS',ref,'accord' if ref[:m]==v[:m] else 'DESACCORD', 'nouveaux:',v[len(ref):])
    print('   tous (Kekule ou non):',[div(T[h,k]) for h in range(h0,N+1)])
