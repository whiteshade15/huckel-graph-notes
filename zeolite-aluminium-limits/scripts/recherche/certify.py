# certificat exact : poids rationnels sur un amas, minimum exact (elimination), valeur visee g (rationnel)
from cl import *; from auto import orbits; import json
def elim(m,w,C):
    """max exact de sum w_i x_i sous sum_{S} x <= b (S,b dans C), balayage par frontiere"""
    nb=[set() for _ in range(m)]
    for S,b in C:
        for a in S: nb[a]|=set(S)-{a}
    left=set(range(m)); fr=set(); order=[]
    while left:
        v=min(left,key=lambda v:(len((fr|nb[v]|{v})-set(order)-{v} if 0 else {u for u in fr|{v} if (nb[u]&(left-{v}))}),-len(nb[v]&fr),v)); order.append(v); left.discard(v); fr.add(v); fr={u for u in fr if nb[u]&left}
    pos={v:k for k,v in enumerate(order)}; end=[[] for _ in range(m)]
    last=[max([pos[u] for u in nb[v]]+[pos[v]]) for v in range(m)]
    for S,b in C: end[max(pos[v] for v in S)].append((S,b))
    st={frozenset():0}; mx=0
    for k,v in enumerate(order):
        new={}
        for s,val in st.items():
            for x in (0,1):
                t=s|{v} if x else s
                if x and any(sum(u in t for u in S)>b for S,b in end[k]): continue
                if any(sum(u in t for u in S)>b for S,b in end[k]): continue
                t2=frozenset(u for u in t if last[u]>k); q=val+(w[v] if x else 0)
                if new.get(t2,-1)<q: new[t2]=q
        st=new; mx=max(mx,len(st))
    return max(st.values()),mx
def loc(V,cons):
    ix={v:k for k,v in enumerate(V)}; C={}
    R=range(-7,8)
    for c,b in cons:
        for a,t in c:
            pass
        T0=set()
        for a,t in c:
            for v in V:
                if v[0]==a: T0.add(tuple(x-y for x,y in zip(v[1],t)))
        for g in T0:
            w=tuple(sorted(ix[x] for x in ((a,add(t,g)) for a,t in c) if x in ix))
            if len(w)>b: C[w]=min(b,C.get(w,99))
    return sorted(C.items())
def rat(a,V,ty,orb,g,C):
    for D in (1,2,3,4,5,6,8,10,12,15,16,18,20,24,30,36,40,48,60,72,84,90,96,120,144,180,240,360,480,720,840,1260,2520,5040,20160):
        q=[Fr(round(float(x)*D),D) for x in a]
        for t in orb:
            I=[k for k,v in enumerate(V) if ty[v[0]]==t]; d=orb[t]-sum(q[k] for k in I)
            if d: 
                k=max(I,key=lambda k:q[k]); q[k]+=d
        if min(q)<0 or max(abs(float(x)-float(y)) for x,y in zip(q,a))>.6/D*3+1e-6: continue
        w=[int(x*D) for x in q]; M,mx=elim(len(V),w,C)
        if Fr(M,D)==g: return D,w,mx
def charge(f):
    if os.path.exists(D+f+'.cif'): return load(f+'.cif')
    import extra; n,N,T,A,dm=extra.get(f); A=A*(3.1/min(x[0] for x in dm)); L,Tk,_=extra.cons_(n,N); return n,N,None,T,A,L,Tk
if __name__=="__main__":
    f,kind,g,tl=sys.argv[1],sys.argv[2],Fr(sys.argv[3]),float(sys.argv[4]); t0=time.time()
    n,N,ty,T,A,L,Tk=charge(f); cons=L if kind=='L' else Tk; _,ty=orbits(n,N); orb=Counter(ty)
    for rad in (4.5,5.5,6.5,7.5,8.5):
        seen=set()
        for p in itertools.product(range(4),repeat=3):
            if time.time()-t0>tl: sys.exit(print(f,kind,'temps'))
            V=cluster(n,T,A,np.array(p)/4,rad); sig=(len(V),tuple(sorted(Counter(ty[v[0]] for v in V).items())))
            if sig in seen or len(V)<8 or any(not any(ty[v[0]]==t for v in V) for t in orb): continue
            seen.add(sig); r=bound(n,ty,V,cons,12)
            if r and r[0]<float(g)+2e-3:
                C=loc(V,cons); z=rat(r[4],V,ty,orb,g,C)
                print(f,kind,g,'rayon',rad,'amas',len(V),'borne %.4f'%r[0],'exact',z and (z[0],z[2]),flush=True)
                if z: json.dump(dict(reseau=f,regle=kind,n=n,valeur=[g.numerator,g.denominator],voisins=[[[j,list(t)] for j,t in x] for x in N],orbites=ty,D=z[0],amas=[[v[0],list(v[1])] for v in V],poids=z[1]),open(f'cert/{f}-{kind}.json','w')); sys.exit()
