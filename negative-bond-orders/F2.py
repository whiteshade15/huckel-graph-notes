# F limite : noyaux qui peuvent etre leves par des sommets de degre <=2 ; decomposition fuite
import sys,subprocess,numpy as np,networkx as nx
import shutil;G=shutil.which('geng') or 'geng'
def F(B):
    U,s,V=np.linalg.svd(B);r=int((s>1e-8).sum())
    P=U[:,:r]@V[:r];K=U[:,r:];L=V[r:].T
    da=B.sum(1)<3;db=B.sum(0)<3
    for K_,d in((K,da),(L,db)):
        if K_.shape[1] and (d.sum()<K_.shape[1] or np.linalg.svd(K_[d],compute_uv=0)[-1]<1e-8): return None
    return np.where(B>0,P-np.outer(np.linalg.norm(K,axis=1),np.linalg.norm(L,axis=1)),9),r
if __name__=='__main__':
  for n in range(4,int(sys.argv[1])+1):
    best=[]
    for l in subprocess.Popen([G,'-cqb','-D3',str(n)],stdout=subprocess.PIPE).stdout:
        g=nx.from_graph6_bytes(l.strip());a,b=nx.bipartite.sets(g);a=sorted(a);b=sorted(b)
        B=nx.to_numpy_array(g)[np.ix_(a,b)]
        x=F(B)
        if x: best.append((round(float(x[0].min()),6),l.decode().strip(),len(a),len(b),x[1]))
    best.sort();print(n,best[:4],flush=True)
