import json,time,sys,random
from corr import *
from pysat.solvers import Solver
from pysat.card import CardEnc
def base(S):
    hv=[S.N+1+i for i in range(len(S.edges))]; cl=[]
    for (a,b),h in zip(S.edges,hv):
        a+=1;b+=1
        if a==b: cl.append([h]); continue
        cl+=[[-a,-b,h],[a,b,h],[a,-b,-h],[-a,b,-h]]
    return hv,cl
def cond(S,hv):
    cl=[[-h] for h,t in zip(hv,S.etype) if t=='kk']
    for p in S.pent:
        for i,j in itertools.combinations(p,2): cl.append([-hv[i],-hv[j]])
        cl.append([hv[e] for e in p])
    ik={}
    for h,t,(a,b) in zip(hv,S.etype,S.edges):
        if t=='ik': ik.setdefault(a if TY[a%46]=='i' else b,[]).append(h)
    for h,t,(a,b) in zip(hv,S.etype,S.edges):
        if t=='ii':
            for s in(a,b):
                cl.append([h]+ik[s]); cl+=[[h,-x,-y] for x,y in itertools.combinations(ik[s],2)]
    return cl
def hnfs(n):
    for a in range(1,n+1):
        if n%a: continue
        for b in range(1,n//a+1):
            if (n//a)%b: continue
            c=n//a//b
            for x in range(b):
                for y in range(c):
                    for z in range(c): yield [[a,x,y],[0,b,z],[0,0,c]]
if __name__=='__main__':
    tot={}
    for n in range(1,9):
        g=[]
        for H in hnfs(n):
            S=Super(H); hv,cl=base(S); s=Solver('cadical153',bootstrap_with=cl+cond(S,hv))
            if s.solve():
                m=[int(v>0) for v in s.get_model()[:S.N]]; h,P,c=analyse(S,m); assert all(c) and h==17*S.n; g.append((H,P))
        tot[n]=len(g); print(n,'mailles, avec solution :',len(g),'P/n',sorted({P/n for _,P in g}),g[:6],flush=True)
    # enumeration complete sur les 4 supermailles de 4 mailles
    S=Super([[1,0,1],[0,1,1],[0,0,4]]); hv,cl=base(S); s=Solver('minisat22',bootstrap_with=cl+cond(S,hv)); k=0; sol=set(); Ps=Counter()
    t=time.time()
    while s.solve() and k<20000 and time.time()-t<40:
        m=tuple(int(v>0) for v in s.get_model()[:S.N]); h,P,c=analyse(S,m); assert all(c) and h==68; sol.add(m); Ps[P]+=1; k+=1; s.add_clause([-(i+1) if v else i+1 for i,v in enumerate(m)])
    print('4 mailles : solutions des 3 conditions',k,'complet' if not s.solve() else 'tronque','P',Ps)
    # condition 3 necessaire ? 1 et 2 seules
    for H in ([[1,0,0],[0,1,0],[0,0,1]],[[1,0,1],[0,1,1],[0,0,4]],[[2,0,0],[0,2,0],[0,0,2]]):
        S=Super(H); hv,cl=base(S); co=cond(S,hv); nn=sum(t=='kk' for t in S.etype)+len(S.pent)*11
        s=Solver('cadical153',bootstrap_with=cl+co[:nn]); 
        if s.solve():
            m=[int(v>0) for v in s.get_model()[:S.N]]; print('conditions 1+2 seules',H,analyse(S,m)[0]/S.n,analyse(S,m)[2])
        else: print('conditions 1+2 seules',H,'impossible')
