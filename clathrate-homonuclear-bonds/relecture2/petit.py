"""Supermailles de 2 et 3 mailles : minimum exact de 10h+10P (front) => h minimal a P=19 ; note : 20 est-il possible avant 4 mailles ?"""
import subprocess
from egal import *
from concurrent.futures import ThreadPoolExecutor
SC='./'
def go(H):
    S=Super(H); assert all(a!=b for a,b in S.edges)
    r=subprocess.run([SC+'front'],input=f"{S.N} {len(S.edges)} 0\n{' '.join(['1']*S.N)}\n"+'\n'.join('%d %d 1'%e for e in S.edges),text=True,capture_output=True)
    return H,S.n,int(r.stdout.split()[1])/S.n if r.stdout else None,r.stderr.strip()
with ThreadPoolExecutor(2) as ex:
    for H,n,v,e in ex.map(go,[H for n in (2,3) for H in hnfs(n)]): print(n,H,'min(h+P)/maille =',v,e,flush=True)
