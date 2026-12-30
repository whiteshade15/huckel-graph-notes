from sup import *; import heu,zipfile,gemmi; from auto import orbits; import json
def get(nm):
    if nm=='HEU': return heu.fromsg((17.72,17.90,7.43,90,116.4,90),'C 1 2/m 1',[(.179,.170,.095),(.213,.411,.503),(.208,.190,.714),(.066,.298,.414),(0,.215,0)])
    t=zipfile.ZipFile('/root/iza/p/pormake-0.2.3-py3-none-any.whl').read(f'pormake/database/topologies/{nm.lower()}.cgd').decode()
    g=re.search(r'GROUP (\S+)',t)[1]; g={'I12/m1':'I 1 2/m 1','Fd-3m:2':'F d -3 m:2','I41/amd:2':'I 41/a m d:2','P63/mmc':'P 63/m m c','Cmcm':'C m c m'}[g]
    return heu.fromsg([float(x) for x in re.search(r'CELL (.*)',t)[1].split()],g,[[float(x) for x in m.split()] for m in re.findall(r'^\s*NODE \d+ 4 (.*)$',t,re.M)])
def cons_(n,N):
    R=rings(n,N,5); E=[((i,(0,0,0)),(j,t)) for i in range(n) for j,t in N[i] if (i,(0,0,0))<(j,t)]
    return [(e,1) for e in E]+[(r,len(r)//2) for r in R if len(r)%2],[(e,1) for e in E]+[(r,1) for r in R if len(r)%2],Counter(map(len,R))
if __name__=="__main__":
    for nm in sys.argv[1:]:
        n,N,T,A,dm=get(nm); sym=all((i,neg(t)) in N[j] for i in range(n) for j,t in N[i]); gap=min(c-b for a,b,c in dm)
        L,Tk,C=cons_(n,N); g,r=orbits(n,N); print(nm,n,'sym',sym,'ecart 4e-5e %.2f'%gap,dict(C),'autos',g,sorted(Counter(r).values()))
        for k,c in (('L',L),('T',Tk)):
            print('  ',k,'LP %.4f'%lp(n,c),[ (H,)+ip(n,c,H,10)[:2] for H in ((1,1,1),(2,1,1),(1,2,1),(1,1,2)) if n<100 or H==(1,1,1)],flush=True)
