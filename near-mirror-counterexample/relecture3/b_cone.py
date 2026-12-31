"""6.5 : isometrie de P (plusieurs L), et construction combinatoire de tous les T' avec m=5, L = n racine(3)."""
import cmath,math
from carte import rotation,canon
e=lambda d:cmath.exp(1j*math.radians(d))
X=lambda a,b:(a.conjugate()*b).imag
print("A. produit vectoriel sur chaque morceau, angle total par periode, |z|=|z-u|")
for L in (1e-3,.1,.5,1,math.sqrt(3),2.7,10,1000):
    u=e(30); z=1j+L*e(120); p=0; tot=0; vals=[]
    for d,l in((30,1),(-30,.5),(60,L),(150,.5)):
        vals.append(X(p-z,e(d))); q=p+l*e(d); tot+=cmath.phase((q-z)/(p-z)); p=q
    att=(math.sqrt(3)/2+L,L/2,1.5+L*math.sqrt(3)/2,L/2)
    assert all(abs(a-b)<1e-9*(1+L) for a,b in zip(vals,att)); assert abs(p-(u+L*e(60)))<1e-9*(1+L)
    assert abs((0-z)*e(60)-(p-z))<1e-9*(1+L)
    print("  L=%-8.4g angle/periode=%.9f  ecart mediatrice %.1e"%(L,math.degrees(tot),abs(abs(z)-abs(z-u))))
def Tprime(n):
    # cone : (k,a,b), a>=1,b>=0, position a*e(60k)+b*e(60(k+1)); N=0. NO_k=(n+1,n)_k, NE_k=(n,n+1)_k
    def V(k,a,b):
        k%=5
        if a==0 and b==0: return 'N'
        if a==0: return ((k+1)%5,b,0)
        return (k,a,b)
    def pos(k,a,b): return a+b*e(60)       # dans le repere du secteur k
    L=n*math.sqrt(3)
    NO=pos(0,n+1,n); NE=pos(0,n,n+1)
    # contour, a partir de NO_k jusqu'a NO_{k+1}; angles depuis N
    dirs=(120,60,150,240); base=[NO]; 
    for d,l in zip(dirs,(1,.5,L,.5)): base.append(base[-1]+l*e(d))
    assert abs(base[-1]-NO*e(60))<1e-9
    cot=0
    def loc(k,a,b):
        """-1 dedans/bord hors E, 0 sur E, 1 dehors ; h=dist a E si dans le coin de E"""
        p=pos(k,a,b); 
        for s in(0,-1):
            for j in range(4):
                A=base[j]*e(60*s);B=base[j+1]*e(60*s)
                if X(A,p)>-1e-9 and X(p,B)>-1e-9:
                    v=X(B-A,p-A)
                    if j==2: return (0 if abs(v)<1e-9*(1+L) else(-1 if v>0 else 1))
                    return -1 if v>-1e-9 else 1
        raise Exception
    R=3*n+4; tri=[]
    st={'N':-1}
    for k in range(5):
        for a in range(1,R):
            for b in range(R): st[(k,a,b)]=loc(k,a,b)
    S=lambda v:('S',v) if st[v]==-1 else v
    cross=[]
    for k in range(5):
        for a in range(R-2):
            for b in range(R-2):
                for t in(((a,b),(a+1,b),(a,b+1)),((a+1,b),(a+1,b+1),(a,b+1))):
                    vs=[V(k,*c) for c in t]; ss=[st[v] for v in vs]
                    if 1 not in ss: tri.append(tuple(vs)); tri.append(tuple(S(v) for v in reversed(vs)))
    # triangles a cheval sur E : (v,w,mu v) ou w sur E et vw brin de bord nord
    nx={(t[i],t[(i+1)%3]):t for t in tri for i in range(3)}
    for (x,y) in list(nx):
        if (y,x) in nx: continue
        if st.get(x)==-1 and st.get(y)==0: tri.append((y,x,S(x)))
        if st.get(x)==0 and st.get(y)==-1: tri.append((y,x,S(y)))
    q=[((k,n+1,n),(k,n,n+1),('S',(k,n,n+1)),('S',(k,n+1,n))) for k in range(5)] # NO NE SE SO
    # quadrilateres : cotes N dans tri dans le sens NO->NE => le quad les parcourt a l'envers
    return tri,q
print("B. T' pour m=5, L=n*racine(3) : les 32 choix de cordes")
for n in range(1,5):
    tri,q=Tprime(n); res=set(); iso=0; asym=0; mn=99
    for bits in range(32):
        def build(b):
            t=list(tri)
            for k,(NO,NE,SE,SO) in enumerate(q):
                t+= [(NE,NO,SE),(SE,NO,SO)] if b>>k&1 else [(NE,NO,SO),(NE,SO,SE)]
            return rotation(t)
        R=build(bits); nv=len(R); ne=sum(map(len,R.values()))//2
        assert nv-ne+len(tri)+10==2
        deg=sorted(map(len,R.values())); 
        assert set(deg)<={5,6} and deg.count(5)==12
        c,A=canon(R); orient=sum(1 for s,_ in A if s==A[0][0]); res.add((len(A),orient)); mn=min(mn,orient)
    print("  n=%d faces=%d atomes=%d ; (|Aut|,|Aut+|) possibles %s ; min |Aut+|=%d"%(n,nv,2*nv-4,sorted(res),mn))
