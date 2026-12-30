# Clathrate de type I (Pm-3n, 6c+16i+24k) construit depuis les coordonnees cristallographiques ; faces = pentagones et hexagones.
import itertools, math
Y,Zc,Xi=0.3077,0.1173,0.1837
def sites():
    S={}
    for sg in itertools.product((1,-1),repeat=3):
        for sh in (0,.5): S[tuple(round((s*Xi+sh)%1,4) for s in sg)]='i'
    for r in range(3):
        cyc=lambda v: tuple(round(v[(k-r)%3]%1,4) for k in range(3))
        for v in((.25,0,.5),(.75,0,.5)): S[cyc(v)]='c'
        for s,t in itertools.product((1,-1),repeat=2):
            S[cyc((0,s*Y,t*Zc))]='k'; S[cyc((.5,t*Zc+.5,s*Y+.5))]='k'
    return S
S=sites(); P=sorted(S); TY=[S[p] for p in P]
# (0,y,z) puis (1/2, z+1/2, y+1/2) : groupe Pm-3n
def voisins():
    N=[]
    for i,p in enumerate(P):
        L=[]
        for j,q in enumerate(P):
            for t in itertools.product((-1,0,1),repeat=3):
                d=math.dist(p,[a+b for a,b in zip(q,t)])
                if d>1e-6: L.append((d,j,t))
        L.sort(); assert L[3][0]<0.26 and L[4][0]>0.30,(p,TY[i],L[:6]); N.append([(j,t) for _,j,t in L[:4]])
    return N
N=voisins()
assert (TY.count('c'),TY.count('i'),TY.count('k'))==(6,16,24)
def cycles():
    F=set()
    plus=lambda a,b: tuple(x+y for x,y in zip(a,b))
    def rec(ch,L):
        i,t=ch[-1]
        for j,s in N[i]:
            w=(j,plus(t,s))
            if len(ch)==L:
                if w==ch[0]: yield tuple(ch)
            elif w not in ch: yield from rec(ch+[w],L)
    for L in (5,6):
        for i in range(46):
            for c in rec([(i,(0,0,0))],L):
                b=min(tuple(sorted((j,plus(t,tuple(-x for x in c[k][1]))) for j,t in c)) for k in range(L) for _ in (0,))
                F.add((L,b))
    out={}
    for L,b in F:
        s=set(b)
        if L==6:   # garder les faces : sans corde ni raccourci a distance 2 par un seul site exterieur
            pass
        out.setdefault(L,[]).append(b)
    return out
if __name__=="__main__":
    from collections import Counter
    C=cycles(); print({L:len(v) for L,v in C.items()}); print(Counter(tuple(sorted((TY[i],TY[j]))) for i in range(46) for j,_ in N[i]))
    print(Counter((L,''.join(sorted(TY[j] for j,_ in b))) for L in C for b in C[L]))
