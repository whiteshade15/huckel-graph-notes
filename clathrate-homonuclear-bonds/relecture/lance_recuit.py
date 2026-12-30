import sys;sys.argv=['x','1']
from minimum import *; import subprocess,concurrent.futures as cf
S='./recuit'
def go(a):
    nom,H,B,R=a; cells,E,f=quotient(H); ix={v:i for i,v in enumerate(itertools.product(range(46),cells))}
    inp=f'{len(ix)} {len(E)}\n'+'\n'.join(f'{ix[a]} {ix[b]}' for a,b in E); o=int(subprocess.run([S,'5',str(B),str(R)],input=inp,capture_output=True,text=True).stdout); return nom,len(cells),o,round(o/len(cells),3)
D=lambda a,b,c:((a,0,0),(0,b,0),(0,0,c))
J=[('periode 4 (note)',((1,0,1),(0,1,1),(0,0,4)),20000,60),('2x2x2',D(2,2,2),40000,20),('2x2x2 centre I',((1,1,1),(0,2,0),(0,0,2)),20000,60),('3x3x3',D(3,3,3),40000,6),('4x4x4',D(4,4,4),40000,2),('4x4x4 b',D(4,4,4),80000,1),('5x5x5',D(5,5,5),20000,2),('6x6x6',D(6,6,6),20000,1),('8x8x4',D(8,8,4),20000,1)]
with cf.ThreadPoolExecutor(2) as p:
    for r in p.map(go,J): print(*r,flush=True)
