import json
from corr import *
d=json.load(open('../scripts/composition-27-19/ordre-222.json'));U={(A2M[i],tuple(t)) for i,t in d['Pn']}
for v in itertools.product((0,1),repeat=3):
    if {(i,tuple((a+b)%2 for a,b in zip(t,v))) for i,t in U}==U: print('translation de maille conservee',v)
