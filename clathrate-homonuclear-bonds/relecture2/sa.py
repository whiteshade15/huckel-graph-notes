import subprocess,sys,random
from concurrent.futures import ThreadPoolExecutor
from corr import *
SC='./'
r=random.Random(int(sys.argv[1])); sec=sys.argv[2]
def hnf(n):
    while True:
        a=r.choice([d for d in range(1,n+1) if n%d==0]); b=r.choice([d for d in range(1,n//a+1) if (n//a)%d==0]); c=n//a//b
        H=[[a,r.randrange(b),r.randrange(c)],[0,b,r.randrange(c)],[0,0,c]]; return H
HS=[[[1,0,0],[0,1,0],[0,0,2]],[[1,0,1],[0,1,1],[0,0,2]],[[1,0,1],[0,1,1],[0,0,4]],[[1,1,1],[0,2,0],[0,0,2]],[[2,0,0],[0,2,0],[0,0,2]],[[3,0,0],[0,3,0],[0,0,3]],[[2,0,0],[0,2,0],[0,0,4]]]+[hnf(n) for n in (3,4,5,5,6,6,7,8,8,9,10,11,12,12,14,16)]
jobs=[]
for H in HS:
    S=Super(H); inp=f"{S.N} {len(S.edges)} {S.n}\n"+'\n'.join('%d %d'%e for e in S.edges)
    for mo,mu in ((0,0),(1,10),(1,13)): jobs.append((H,mo,mu,inp))
def go(j):
    H,mo,mu,inp=j; o=subprocess.run([SC+'sa',sec,str(mo),str(mu),str(r.randrange(10**6))],input=inp,text=True,capture_output=True).stdout.strip(); return H,mo,mu,o
bad=0
with ThreadPoolExecutor(4) as ex:
    for H,mo,mu,o in ex.map(go,jobs):
        v=float(o.split('maille=')[1].split()[0]); lim={(0,0):20,(1,10):39,(1,13):44.7}[(mo,mu)]; b=v<lim-1e-3; bad+=b
        print('P=19 ' if mo==0 else f'mu={mu/10}',H,o,'borne',lim,'VIOLATION' if b else '')
print('violations',bad)
