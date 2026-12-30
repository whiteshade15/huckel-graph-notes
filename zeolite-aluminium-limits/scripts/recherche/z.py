import re,glob,itertools,math,os,sys,numpy as np
from fractions import Fraction as Fr
def cif(fn):
    s=open(fn,errors='ignore').read(); g=lambda k: float(re.search(k+r'\s+([-\d.]+)',s)[1])
    cell=[g('_cell_length_'+c) for c in 'abc']+[g('_cell_angle_'+c) for c in('alpha','beta','gamma')]
    a,b,c=cell[:3]; al,be,ga=[math.radians(x) for x in cell[3:]]
    cx=c*math.cos(be); cy=c*(math.cos(al)-math.cos(be)*math.cos(ga))/math.sin(ga)
    A=np.array([[a,0,0],[b*math.cos(ga),b*math.sin(ga),0],[cx,cy,math.sqrt(c*c-cx*cx-cy*cy)]])
    ops=[];atoms=[]
    for bl in re.split(r'\bloop_',s)[1:]:
        L=[x.strip() for x in bl.strip().split('\n')]; h=[x.split()[0] for x in L if x.startswith('_')]; rows=[]
        st=0
        for x in L:
            if x.startswith('_'):
                if st: break
                continue
            if not x or x.startswith('#'): 
                if st: break
                continue
            st=1; rows.append(x)
        if any('xyz' in k or 'operation' in k for k in h):
            for r in rows:
                m=re.search(r"([-+xyzXYZ0-9/.\s]+,[-+xyzXYZ0-9/.\s]+,[-+xyzXYZ0-9/.\s]+)",r)
                if m: ops.append(m[1].strip().lower().replace(' ',''))
        if '_atom_site_fract_x' in h:
            ix=[h.index('_atom_site_fract_'+c) for c in 'xyz']; it=h.index('_atom_site_type_symbol') if '_atom_site_type_symbol' in h else h.index('_atom_site_label'); lb=h.index('_atom_site_label')
            for r in rows:
                w=r.split()
                if len(w)>=len(h): atoms.append((w[lb],w[it],[float(w[i].split('(')[0]) for i in ix]))
    if not ops: ops=['x,y,z']
    def ap(op,p):
        o=[]
        for e in op.split(','):
            e=re.sub(r'(\d+)/(\d+)',r'(\1/\2)',e); o.append(eval(e,{},dict(x=p[0],y=p[1],z=p[2])))
        return o
    ops=[re.sub(r'^\d+(?=[-+]?[xyz])','',o) for o in ops]
    T=[];ty=[]
    for lab,t,p in atoms:
        if not re.match(r'(Si|Al|P|T|Ge|Ga)\d*',lab) or re.match(r'O',lab): continue
        for o in ops:
            q=np.array(ap(o,p))%1.0
            if all(np.linalg.norm(((q-r+.5)%1-.5)@A)>0.5 for r in T): T.append(q); ty.append(lab)
    return A,np.array(T),ty
def net(fn):
    A,T,ty=cif(fn); n=len(T); N=[]
    sh=[np.array(t) for t in itertools.product((-1,0,1),repeat=3)]
    for i in range(n):
        L=sorted((float(np.linalg.norm((T[j]+s-T[i])@A)),j,tuple(int(x) for x in s)) for j in range(n) for s in sh); L=[x for x in L if x[0]>.1]
        if not(L[3][0]<3.6 and L[4][0]>L[3][0]+.2): raise ValueError('coord %s %s'%(ty[i],[round(x[0],2) for x in L[:6]]))
        N.append([(j,t) for _,j,t in L[:4]])
    for i in range(n):
        for j,t in N[i]: assert (i,tuple(-x for x in t)) in N[j]
    return n,N,ty,T,A
add=lambda a,b: tuple(x+y for x,y in zip(a,b)); neg=lambda a: tuple(-x for x in a)
def rings(n,N,Lmax=7):
    F=set()
    for i in range(n):
        def rec(ch):
            v,t=ch[-1]
            for j,s in N[v]:
                w=(j,add(t,s))
                if w==ch[0]:
                    if 3<=len(ch): F.add(min(tuple(sorted((a,add(b,neg(ch[k][1]))) for a,b in ch)) for k in range(len(ch))))
                elif len(ch)<Lmax and w not in ch: rec(ch+[w])
        rec([(i,(0,0,0))])
    return F
