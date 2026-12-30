from loc import *
def verts(kind):
    return {min((t for t in T if TYP[t]==kind),key=lambda t:(np.linalg.norm(np.mean([xyz(c) for c in t],axis=0)-2),sorted(t)))}
C={}
e=iiedge(); C['ii1']=grow(e)
hexs=[F for F in allF if len(F)==6 and all(sum(abs(v) for v in c[1])<=1 for t in F for c in t)]
C['hex']=set(hexs[0]); C['hex1']=grow(hexs[0])
for k in 'cik': C[k+'1']=grow(verts(k)); C[k+'2']=grow(C[k+'1'])
C['D']=set(cells[(0,O)]); C['D1']=grow(C['D']); C['T']=set(cells[(2,O)]); C['T1']=grow(C['T'])
import sys
if __name__=="__main__":
    for n in sys.argv[2].split(','):
        L=Loc(C[n]); 
        if not L.ok: print(n,len(C[n]),'types manquants'); continue
        for mu in eval(sys.argv[1]): print(n,end=' '); b=L.solve(mu,T=float(sys.argv[3])); print('   h(19)>=',round(b-19*mu,3),flush=True)
