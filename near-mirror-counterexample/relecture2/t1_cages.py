import sys; sys.dont_write_bytecode=True
from cartes import *
import glob
P='/mnt/project-files/fullerenes-presque-miroirs/'
for p in ['scripts/cage128A.json','scripts/cage128B.json','scripts/cage198A.json','scripts/cage198B.json','relecture/temoin_presque_miroir_98.json']:
    R=lire(P+p); a,o=analyse(R); L=list(basculables(R))
    print(p,'faces',len(R),'IPR',isole(R),'|Aut|',a,'basculables',len(L))
    for x in o: print('   ',x)
