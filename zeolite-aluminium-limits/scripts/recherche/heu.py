import sys; sys.path.insert(0,'/root/zeo')
from z import *; import gemmi
def fromsg(cell,sg,at,d0=3.6):
    c=gemmi.UnitCell(*cell); A=np.array([list(c.orthogonalize(gemmi.Fractional(*v))) for v in ((1,0,0),(0,1,0),(0,0,1))]) if hasattr(c,'orthogonalize') else None
    A=np.array([[getattr(c.orthogonalize(gemmi.Fractional(*v)),k) for k in 'xyz'] for v in ((1,0,0),(0,1,0),(0,0,1))])
    T=[]
    for p in at:
        for o in gemmi.find_spacegroup_by_name(sg).operations():
            q=np.array(o.apply_to_xyz(list(map(float,p))))%1
            if all(np.linalg.norm(((q-r+.5)%1-.5)@A)>.5 for r in T): T.append(q)
    T=np.array(T); n=len(T); sh=[np.array(t) for t in itertools.product((-1,0,1),repeat=3)]; N=[]; dm=[]
    for i in range(n):
        L=sorted((float(np.linalg.norm((T[j]+s-T[i])@A)),j,tuple(int(x) for x in s)) for j in range(n) for s in sh); L=[x for x in L if x[0]>.1]
        N.append([(j,t) for _,j,t in L[:4]]); dm.append((round(L[0][0],2),round(L[3][0],2),round(L[4][0],2)))
    return n,N,T,A,dm
if __name__=="__main__":
    n,N,T,A,dm=fromsg((17.72,17.90,7.43,90,116.4,90),'C 1 2/m 1',[(.179,.170,.095),(.213,.411,.503),(.208,.190,.714),(.066,.298,.414),(0,.215,0)])
    print(n,sorted(set(dm))); print(all((i,tuple(-x for x in t)) in N[j] for i in range(n) for j,t in N[i])); R=rings(n,N,5); from collections import Counter; print(Counter(map(len,R)))
