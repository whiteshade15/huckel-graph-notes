from math import isqrt
D=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def tri(p):
    x,y=p;return [(x,y,0),(x-1,y,0),(x,y-1,0),(x-1,y,1),(x,y-1,1),(x-1,y-1,1)]
def nb(t):
    x,y,d=t;return [(x,y,0),(x+1,y,0),(x,y+1,0)] if d else [(x,y,1),(x-1,y,1),(x,y-1,1)]
def verts(t):
    x,y,d=t;return [(x+1,y),(x,y+1),(x+1,y+1)] if d else [(x,y),(x+1,y),(x,y+1)]
def per(S):return sum(q not in S for t in S for q in nb(t))
def p(N):
    r=0
    while r*r<6*N or (r-N)%2:r+=1
    return r
def ring(H):
    """bord de la reunion d'hexagones H : cycle de sites, ou None"""
    adj={}
    for a in H:
        for i in range(6):
            if add(a,D[i]) in H:continue
            # cote du nid d'abeilles entre les triangles (a,Di,Di-1) et (a,Di,Di+1)
            def T(u,v,w):
                x=min(u[0],v[0],w[0]);y=min(u[1],v[1],w[1]);
                return (x,y,0) if (x,y) in(u,v,w) else (x,y,1)
            b=add(a,D[i]);t1=T(a,b,add(a,D[i-1]));t2=T(a,b,add(a,D[(i+1)%6]))
            assert t2 in nb(t1)
            adj.setdefault(t1,[]).append(t2);adj.setdefault(t2,[]).append(t1)
    if any(len(v)!=2 for v in adj.values()):return None
    s=next(iter(adj));c=[s];pr=None;cur=s
    while 1:
        n=[q for q in adj[cur] if q!=pr];q=n[0]
        if q==s:break
        c.append(q);pr,cur=cur,q
    return c if len(c)==len(adj) else None
def contacts(c,cyc):
    ix={t:i for i,t in enumerate(c)};n=len(c);assert len(ix)==n
    k=0
    for t in c:
        for q in nb(t):
            if q in ix:
                d=abs(ix[t]-ix[q])
                if d!=1 and not(cyc and d==n-1):k+=1
    for i in range(n-1):assert c[i+1] in nb(c[i])
    if cyc:assert c[0] in nb(c[-1])
    return k//2
N=1300
A=[(0,0)];d=0;corner=set();s=0;dirs=[None]
while len(A)<N:
    s+=1
    for i in range((s+2)//3):A.append(add(A[-1],D[d]));dirs.append(d)
    corner.add(len(A));d=(d-1)%6
F=lambda q:q*(q-1)//6
assert {F(q)+1 for q in range(3,400) if F(q)+1<=len(A)}==corner
print("F(q+1)-F(q)=floor(q/3) :",[q for q in range(3,30) if F(q+1)-F(q)!=q//3][:8],"ecarts ; floor((q+1)/3) :",[q for q in range(3,3000) if F(q+1)-F(q)!=(q+1)//3])
# spirale : arbre, variations
S=set();prev=0;H=set();q2=[0]
for m in range(1,N+1):
    a=A[m-1];v=[b for b in (add(a,e) for e in D) if b in H];assert v==([A[m-2]] if m>1 else []),m
    H.add(a);new=[t for t in tri(a) if t not in S]
    if m>1:
        assert len(new)==4
        c=sum((q in S) for t in new for q in nb(t) if a not in (set(verts(t))&set(verts(q))))
        assert c==(0 if m in corner else 1),(m,c)
    delta=sum(3 for t in new);S|=set(new)
    # perimetre incremental
    ds=3*len(new)-2*sum(1 for t in new for q in nb(t) if q in S and q not in new)-sum(1 for t in new for q in nb(t) if q in new)
    prev+=ds;q2.append(prev)
    if m>1:assert ds==(2 if m in corner else 0)
    if m%50==0 or m<60:assert per(S)==prev
    q=1
    while q*(q-1)<6*m:q+=1
    assert prev==2*q
print("spirale ok jusqu'a h =",N)
bad=0
HM=600
for h in range(1,HM+1):
    c=ring(set(A[:h]));assert c and len(c)==4*h+2
    q=q2[h]//2;assert contacts(c,True)==2*h+1-q
print("theoreme B construit h<=",HM,"n<=",4*HM+2)
def T(P):return
types={};tips=[];nogroove=[]
for h in range(3,HM+1):
    B=A[:h-1];BS=set(B);q=q2[h-1]//2;n=4*h;P0=p(4*h+1)
    sq=(2*q-1)**2
    assert (2*q-3)**2<24*h-23<=sq
    if sq>=24*h+25:
        assert h not in corner and h+1 not in corner
        dd=dirs[h-1];assert dirs[h]==dd
        e=D[dd];f4=D[(dd+4)%6];f5=D[(dd+5)%6]
        # base (1,0)->e,(0,1)->D[dd+1]
        t=B[-1];z=add(add(t,add(e,e)),f4);W=[add(z,f4),add(z,f5)]
        assert all(w in BS for w in W)
        cas='sillon';exp=P0+3;assert P0==2*q-1;ex=2*q+2
        if (h-1) in corner:tips.append(h)
    else:
        dd=dirs[h-2];z=add(B[-2],D[(dd+1)%6]);W=[B[-1],B[-2]];ex=2*q+4
        if sq==24*h+9:cas='except';assert P0==2*q-1;exp=P0+5;k=(2*q-1-3)//6;assert 4*h==6*k*(k+1);types.setdefault('k',[]).append((k,n))
        else:cas='ext';assert sq in(24*h-23,24*h-15,24*h+1);assert P0==2*q+1,(h);exp=P0+3
    nn=[x for x in(add(z,u) for u in D) if x in BS];assert sorted(nn)==sorted(W) and z not in BS,(h,cas,nn)
    c=ring(BS|{z});assert c and len(c)==n,(h,cas)
    assert per(set(c))==ex==exp,(h,cas,per(set(c)),ex,exp)
    eps=1 if any(4*h==6*k*(k+1) for k in range(2,60)) else 0
    assert contacts(c,True)==(4*h-3-P0)//2-eps
    types[cas]=types.get(cas,0)+1;types.setdefault('min_'+cas,h)
print("theoreme C construit 3<=h<=",HM,types,"pointe=coin:",tips[:6],len(tips))
# theoreme A
def hexchain(NN):
    # hexagone 1 puis bandes : simule par demi-plans
    c=[];S=set()
    ts=[(0,0,0)];cur=(0,0,0)
    o=(0,0)
    around=[]
    for i in range(6):
        pts=[o,D[i],D[(i+1)%6]];x=min(u[0] for u in pts);y=min(u[1] for u in pts);around.append((x,y,0) if (x,y) in pts else (x,y,1))
    return around
# bandes : hexagone = {alpha_i<=m_i}, i=0..5 sur centres (x3)
def cen(t):
    x,y,d=t;return (3*x+1+d,3*y+1+d)
form=[lambda X:X[0],lambda X:X[0]+X[1],lambda X:X[1],lambda X:-X[0],lambda X:-X[0]-X[1],lambda X:-X[1]]
# test : ordre, sens et depart de chaque bande
def build(NN):
    c=hexchain(NN);m=[1]*6
    R=60
    allt=[(x,y,d) for x in range(-R,R) for y in range(-R,R) for d in(0,1)]
    # forme i vaut (en unites) floor/ceil : couche = ceil(form/3)
    lay={t:[-((-form[i](cen(t)))//3) for i in range(6)] for t in allt}
    for rot in range(6):
        for cc in(c,c[::-1]):
            pass
    path=None
    import itertools
    for sgn in(1,-1):
      for st in range(6):
        for ro in range(6):
          for rev in(0,1):
            cc=(c[ro:]+c[:ro]);cc=cc[::-1] if rev else cc
            m=[1]*6;P=list(cc);ok=True;i=st;S=set(P)
            while len(P)<NN and ok:
                m[i]+=1
                band=[t for t in cand(m,i,R) if all(lay[t][j]<=m[j] for j in range(6)) and t not in S]
                # ordre le long de la bande, depart voisin du dernier
                bs=set(band);start=[t for t in nb(P[-1]) if t in bs]
                if not start:ok=False;break
                u=start[0];seq=[u];bs.discard(u)
                while bs:
                    w=[t for t in nb(seq[-1]) if t in bs]
                    if len(w)!=1:ok=False;break
                    seq.append(w[0]);bs.discard(w[0])
                P+=seq;S|=set(seq);i=(i+sgn)%6
            if ok:return P[:NN]
    return None
def cand(m,i,R):
    M=max(m)+2
    return [(x,y,d) for x in range(-M,M+1) for y in range(-M,M+1) for d in(0,1)]
NN=2400
P=build(NN);assert P,"pas de chemin"
S=set();pe=0
for N0,t in enumerate(P,1):
    pe+=3-2*sum(q in S for q in nb(t));S.add(t)
    assert pe==p(N0),(N0,pe,p(N0))
    if N0>1:assert t in nb(P[N0-2])
    if N0<200 or N0%97==0:assert contacts(P[:N0],False)==(N0-p(N0))//2+1
print("theoreme A construit n<=",NN)
