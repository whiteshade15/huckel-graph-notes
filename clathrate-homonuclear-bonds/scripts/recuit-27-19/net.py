import sys; sys.path.insert(0,'..'); from reseau import *
H=eval(sys.argv[1])
def red(t):
    t=list(t)
    for k in range(3):
        q=t[k]//H[k][k]; t=[x-q*y for x,y in zip(t,H[k])]
    return tuple(t)
G=list(itertools.product(*[range(H[k][k]) for k in range(3)])); ix={g:n for n,g in enumerate(G)}
print(46*len(G))
for g in G:
    for i in range(46): print(*[46*ix[red(tuple(a+b for a,b in zip(g,t)))]+j for j,t in N[i]])
