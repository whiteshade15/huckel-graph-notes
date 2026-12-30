from scan import *
D='/root/zeo/x/RASPA2-2.0.4/structures/zeolites/cif/'
def load(f):
    n,N,ty,T,A=net(D+f); R=rings(n,N,7); E=[((i,(0,0,0)),(j,t)) for i in range(n) for j,t in N[i] if (i,(0,0,0))<(j,t)]
    L=[(e,1) for e in E]+[(r,len(r)//2) for r in R if len(r)%2]; Tk=[(e,1) for e in E]+[(r,1 if len(r)==5 else len(r)//2) for r in R if len(r)%2]
    return n,N,ty,T,A,L,Tk
if __name__=="__main__":
    f=sys.argv[1]; n,N,ty,T,A,L,Tk=load(f)
    print(f,[round(float(np.linalg.norm(a)),1) for a in A],'LP7',round(lp(n,L),4),round(lp(n,Tk),4))
    for H in [(2,1,1),(1,2,1),(1,1,2),(1,1,3),(2,2,2)]:
        if n*H[0]*H[1]*H[2]>400: continue
        print(H,'L',ip(n,L,H,8),'T',ip(n,Tk,H,8),flush=True)
