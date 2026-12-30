from constr_lib import *
# polyiamants fixes (a translation pres) : perimetre min
def norm(S):
    x=min(t[0] for t in S);y=min(t[1] for t in S);return frozenset((a-x,b-y,d) for a,b,d in S)
cur={frozenset([(0,0,0)]),frozenset([(0,0,1)])}
for n in range(1,14):
    m=min(per(S) for S in cur);assert m==p(n);print(n,len(cur),m,p(n))
    if n<13:cur={norm(S|{q}) for S in cur for t in S for q in nb(t) if q not in S}
