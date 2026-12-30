D=[(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)] # rotation horaire
def spiral(N):
    x=y=0; A=[(0,0)]; d=0; seg=[1,1]; L=2
    lens=[1,1]
    while sum(lens)<N: lens+=[L]*3; L+=1
    for l in lens:
        for _ in range(l):
            x+=D[d][0]; y+=D[d][1]; A.append((x,y))
        d=(d+1)%6
    return A[:N]
def tris(p):
    x,y=p; return [(x,y,0),(x-1,y,0),(x,y-1,0),(x-1,y,1),(x,y-1,1),(x-1,y-1,1)]
def nbt(t):
    x,y,k=t
    return [(x,y,1),(x-1,y,1),(x,y-1,1)] if k==0 else [(x,y,0),(x+1,y,0),(x,y+1,0)]
if __name__=="__main__":
    N=30000; A=spiral(N); occ=set(); S=set(); per=0; q=3; bad=0
    for i,p in enumerate(A):
        nb=sum(((p[0]+dx,p[1]+dy) in occ) for dx,dy in D); assert nb==(1 if i else 0),i
        occ.add(p)
        for t in tris(p):
            if t not in S: per+=3-2*sum(u in S for u in nbt(t)); S.add(t)
        h=i+1
        while q*(q-1)<6*h: q+=1
        if per!=2*q: bad+=1; print(h,per,2*q) if bad<10 else None
    print("spirale ok jusqu'a",N,"echecs",bad)
