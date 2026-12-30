"""C60 : cherche un étiquetage valide à k types (faisabilité seule)."""
import sys,pickle
from pot import Solver
from grands import D
s=Solver(D['C60']()); s.many=6
r=s.solve(limit=float(sys.argv[2]),maxk=int(sys.argv[1]),opt=False); print('k <=',sys.argv[1],r)
if r and r[0]!='?': print('B3(C60) <=',r[0],'tuiles',len(set(s.tiles(r[1]))),'solutions de taille 60 :',s.nsol)
