from spir import D,tris,nbt
import itertools
def path(lens,N):
    x=y=0;A=[(0,0)];d=0
    for l in lens:
        for _ in range(l):
            x+=D[d][0];y+=D[d][1];A.append((x,y))
            if len(A)==N:return A
        d=(d+1)%6
    return A
def test(A):
    occ=set();S=set();per=0;q=3
    for i,p in enumerate(A):
        if sum(((p[0]+dx,p[1]+dy) in occ) for dx,dy in D)!=(1 if i else 0): return i,'adj'
        occ.add(p)
        for t in tris(p):
            if t not in S: per+=3-2*sum(u in S for u in nbt(t)); S.add(t)
        while q*(q-1)<6*(i+1): q+=1
        if per!=2*q:return i,'per',per,2*q
    return len(A),'ok'
best=[]
def dfs(l,N):
    # etend tant que valide
    A=path(l,N); r=test(A)
    if r[1]!='ok':return
    if len(A)>=N: print(l);best.append(l);return
    for k in range(1,12): dfs(l+[k],N)
    
if __name__=="__main__":
    dfs([],200); print(len(best))
