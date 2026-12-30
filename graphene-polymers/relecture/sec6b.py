import sys; sys.path.insert(0,'./')
from constr_lib import add,tri,nb,verts,per
D=[(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]
L=lambda s:-(-s//3)
F=lambda q:q*(q-1)//6
SM=120
seg={};A=[(0,0)];sg=[0];corner={}
for s in range(1,SM+1):
    d=(s-1)%6;st=A[-1];pts=[st]
    for _ in range(L(s)):A.append(add(A[-1],D[d]));sg.append(s);pts.append(A[-1])
    seg[s]=pts;corner[len(A)]=s
def frame(s):  # rotation envoyant D_d sur (1,0), droite de s sur y=0
    d=(s-1)%6;O=seg[s][0]
    # base image : u=xD0+y(0,1)=x D0 + y D5 ; inverse : coord dans (D_d , D_{d+5})
    a,b=D[d],D[(d+5)%6];det=a[0]*b[1]-a[1]*b[0];assert abs(det)==1
    def f(p):
        x,y=p[0]-O[0],p[1]-O[1];return ((x*b[1]-y*b[0])*det,(a[0]*y-a[1]*x)*det)
    return f
for s in range(1,SM+1):
    f=frame(s);me=[f(p) for p in seg[s]];X=me[-1][0]
    assert me==[(i,0) for i in range(L(s)+1)]
    first=next(i for i,z in enumerate(sg) if z==s)
    old=[f(p) for p in A[:first]]
    assert all(y<=0 for x,y in old),("base/recurrence hauteur<=0",s)
    if s>=7:
        assert sorted(f(p) for p in seg[s-6])==[(x,-2) for x in range(X-L(s)+2,X+1)]
        assert f(seg[s-6][-1])==(X,-2)
        prev=[f(p) for i,p in enumerate(A[:first]) if sg[i]<s-1]
        assert all(y<=-2 for x,y in prev)
        hs=lambda t:[f(p)[1] for p in seg[t]]
        for t in(s-5,s-4):h=hs(t);assert all(h[i+1]==h[i]-1 for i in range(len(h)-1))
        assert len(set(hs(s-3)))==1
        for t in(s-2,s-1):h=hs(t);assert all(h[i+1]==h[i]+1 for i in range(len(h)-1))
        assert f(seg[s-1][-2])==(0,-1)
S=set();P=0
for m,a in enumerate(A,1):
    new=[t for t in tri(a) if t not in S]
    if m>1:
        assert len(new)==4 and [b for b in(add(a,e) for e in D) if b in set(A[:m-1])]==[A[m-2]] if m<900 else len(new)==4
        inn=sum(q in new for t in new for q in nb(t))//2;old=sum(q in S and a in verts(q) for t in new for q in nb(t));c=sum(q in S and a not in verts(q) for t in new for q in nb(t))
        assert (inn,old)==(3,2);v=12-2*(5+c);assert c==(0 if m in corner else 1)
        if sg[m-1]>=7 and m not in corner:
            f=frame(sg[m-1]);x,y=f(a);inv={f(p):p for p in [(a[0]+i,a[1]+j) for i in range(-4,5) for j in range(-4,5)]}
            T=[t for t in tri(a) if {f(v) for v in verts(t)}=={(x,0),(x,-1),(x+1,-1)}];assert len(T)==1 and T[0] in new
            o=[q for q in nb(T[0]) if a not in verts(q)][0];assert {f(v) for v in verts(o)}=={(x,-1),(x+1,-1),(x+1,-2)} and o in S and inv[(x+1,-2)] in seg[sg[m-1]-6]
        P+=v
    else:P=6
    S|=set(new)
    q=1
    while F(q)<m:q+=1
    assert P==2*q
    if m<80 or m%499==0:assert per(S)==P
for m,s in corner.items():assert m==F(s+2)+1
print("ok s<=",SM,"points",len(A),"non-coins s<=6:",[m for m in range(2,11) if m not in corner])
