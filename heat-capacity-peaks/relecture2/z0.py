# polynomes de trois_niveaux : partie z^0 non nulle ? (extremites p=5/4, 3/2)
s=open('t3copy.py').read()
s=s.replace("pos=lambda Q:all(c>0 for c in Q.coeffs()) ","""def pos(Q):
    ok=all(c>0 for c in Q.coeffs())
    if ok: LOG.append(z not in Q.gens or any(m[Q.gens.index(z)]==0 for m in Q.monoms()))
    return ok
#""").replace("import sympy as S","import sympy as S\nLOG=[]",1)
open('t3z.py','w').write(s+"\nprint('tests pos',len(LOG),'avec terme z^0',sum(LOG))\n")
