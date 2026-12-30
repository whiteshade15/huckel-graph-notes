# maille centree I (1,1,1),(0,2,0),(0,0,2) : preuve directe h>=68 ? (CP-SAT, aretes + coupes de pentagone parite seulement)
import sys;sys.argv=['x','1']
from minimum import *
import time
H=((1,1,1),(0,2,0),(0,0,2)); t=time.time(); r=resout(H,540); print(H,r[:4],f'{time.time()-t:.0f}s')
