# Relecture : chaque remplacement de la section 4 applique a de vrais graphes aleatoires, pn compte directement (C, sommet par sommet).
import random, ctypes, subprocess, sys, itertools, os, tempfile, time
import networkx as nx
from math import comb
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
d=tempfile.mkdtemp();open(d+'/p.c','w').write('''
static int n,A[256][3],D[256];static char S[256];static long long c;static void w(int u){c++;S[u]=1;for(int j=0;j<D[u];j++)if(!S[A[u][j]])w(A[u][j]);S[u]=0;}
long long from(int n_,int*d,int*a,int u){n=n_;for(int i=0;i<n;i++){D[i]=d[i];S[i]=0;for(int j=0;j<3;j++)A[i][j]=a[3*i+j];}c=0;w(u);return c;}
long long tot(int n_,int*d,int*a){long long z=0;for(int i=0;i<n_;i++)z+=from(n_,d,a,i);return (z+n_)/2;}''')
subprocess.check_call(['gcc','-O3','-shared','-fPIC','-o',d+'/p.so',d+'/p.c']);lib=ctypes.CDLL(d+'/p.so');lib.from_=getattr(lib,'from');lib.from_.restype=lib.tot.restype=ctypes.c_longlong
def raw(G):
    n=len(G);dg=(ctypes.c_int*n)(*[G.degree(i) for i in range(n)]);a=(ctypes.c_int*(3*n))()
    for i in range(n):
        for j,w in enumerate(G[i]):a[3*i+j]=w
    return n,dg,a
def pn(G):return lib.tot(*raw(G))
def RT(G,r):return lib.from_(*raw(G),r),pn(G)
Bdir='/usr/local/lib/python3.13/dist-packages/sage_wheels/bin/geng'
def g6(m,args): return [nx.from_graph6_bytes(l) for l in subprocess.run([Bdir,'-q','-C','-d2','-D3',str(m)]+args,capture_output=True).stdout.split()]
# morceaux (k,q) : tous les 2-connexes simples a degres 2/3
PC={}
for nb in range(3,12):
    for q in range(1,7):
        k=nb+2-2*q
        if k>=1 and nb+q-1>=nb and (k==1 or k<=5): 
            l=g6(nb,[f'{nb+q-1}:{nb+q-1}'])
            if l:PC[k,q]=[(H,[v for v in H if H.degree(v)==2]) for H in l]
def leafp(name):
    if name=='B5':return PC[1,3][0]
    if name=='B7':return next(x for x in PC[1,4] if RT(x[0],x[1][0])==(57,176))
B={'B5':leafp('B5'),'B7':leafp('B7')}
V=(nx.empty_graph(1),[0,0,0])
def L(x):return ('p',B[x],[],x)
def losange(t):return ('p',PC[2,2][0],[t],'los')
def vert(a,b):return ('p',V,[a,b],'v')
def D9():return losange(L('B5'))
def Dg(m):
    t,i=divmod(m-5,6);i//=2
    if i==2 and t==0:return D9()
    ls=[L('B7')]*i+[L('B5')]*(t+1-i);random.shuffle(ls)
    while len(ls)>1:
        a=ls.pop(random.randrange(len(ls)));b=ls.pop(random.randrange(len(ls)));ls.append(vert(a,b))
    return ls[0]
def put(G,t):
    (H,ports),ch=t[1],t[2];s=len(G);G.add_nodes_from(range(s,s+len(H)));G.add_edges_from((s+a,s+b) for a,b in H.edges())
    P=[s+x for x in ports]
    for p,c in zip(P[1:],ch):G.add_edge(p,put(G,c))
    assert len(P)==len(ch)+1;return P[0]
def graph(t):
    G=nx.Graph();r=put(G,t);return G,r
def whole(piece,brs):
    G=nx.Graph();H,ports=piece;G.add_nodes_from(range(len(H)));G.add_edges_from(H.edges());P=list(ports);random.shuffle(P)
    assert len(P)==len(brs)
    for p,b in zip(P,brs):G.add_edge(p,put(G,b))
    chk(G);return G
def join(a,b):
    G=nx.Graph();x=put(G,a);y=put(G,b);assert not G.has_edge(x,y);G.add_edge(x,y);chk(G);return G
def chk(G):assert nx.is_connected(G) and all(d==3 for _,d in G.degree()) and not any(G.has_edge(u,u) for u in G)
def cat(brs,ins=()):
    """chenille a k-2 sommets portant brs, avec des sommets (bouts ins) inseres sur des aretes au hasard : graphe entier"""
    T=nx.Graph();k=len(brs);x=[('v',i) for i in range(k-2)]
    if k==2:T.add_edge(('b',0),('b',1))
    else:
        nx.add_path(T,x);T.add_node(x[0]);T.add_edges_from([(('b',0),x[0]),(('b',k-1),x[-1])]+[(('b',i),x[i-1]) for i in range(1,k-1)])
    for j,l in enumerate(ins):
        main=[e for e in T.edges() if not(e[0][0]=='l' or e[1][0]=='l')];u,v=random.choice(main);T.remove_edge(u,v);T.add_edges_from([(u,('w',j)),(('w',j),v),(('w',j),('l',j))])
    G=nx.Graph();id={}
    for u in T:
        if u[0]=='b':id[u]=put(G,brs[u[1]])
        elif u[0]=='l':id[u]=put(G,ins[u[1]])
        else:id[u]=len(G);G.add_node(len(G))
    G.add_edges_from((id[a],id[b]) for a,b in T.edges());chk(G);return G
def clean(d=2,pool=('B5','B5','B7')):
    if d==0 or random.random()<.5:return L(random.choice(pool))
    return vert(clean(d-1,pool),clean(d-1,pool))
def dirty(d=2):
    r=random.random()
    if d==0 or r<.2:return L(random.choice(['B5','B7']))
    if r<.4:return vert(dirty(d-1),dirty(d-1))
    if r<.6:return losange(dirty(d-1))
    k,q=random.choice([(3,1),(4,1),(3,2),(2,3),(3,3),(4,2)]);H,p=random.choice(PC[k,q]);return ('p',(H,random.sample(p,len(p))),[dirty(0) for _ in range(k-1)],'x')
def has(t,x):return t[3]==x or any(has(c,x) for c in t[2])
def swap(t,x,new):
    """remplace UNE occurrence au hasard du bout x"""
    if t[3]==x:return new
    c=[i for i,s in enumerate(t[2]) if has(s,x)];i=random.choice(c);return (t[0],t[1],[swap(s,x,new) if j==i else s for j,s in enumerate(t[2])],t[3])
A=lambda t:RT(*graph(t))[0]
e2=lambda a:(sum(a)**2-sum(x*x for x in a))//2
P=lambda k:k-2+comb(k-2,2)
cnt={};mn={}
def ok(nm,G,G2,bound):
    assert len(G)==len(G2),(nm,len(G),len(G2));g=pn(G)-pn(G2);assert g>=bound,(nm,g,bound);assert g>0,(nm,g);cnt[nm]=cnt.get(nm,0)+1;mn[nm]=min(mn.get(nm,10**18),g)
# formules morceaux : lemme A
for (k,q),l in PC.items():
    for H,p in l:
        n=len(H);r=[RT(H,x)[0] for x in p];qq=q
        assert n==k-2+2*q and pn(H)>=n+(q+1)*comb(n,2) and min(r)>=1+(q+1)*(n-1)
print('lemme A sur',sum(map(len,PC.values())),'morceaux; types',sorted(PC))
t0=time.time();LIM=float(sys.argv[2]) if len(sys.argv)>2 else 200
small={}
while time.time()-t0<LIM:
    u=random.random();mild=random.choice([0,1,2])
    if u<.15: # etape 1
        m=random.choice([7,9,11]);q=(m+1)//2;pl=random.choice(PC[1,q]);rest=dirty(2)
        if m==7 and RT(pl[0],pl[1][0])==(57,176):continue
        G=join(('p',pl,[],'z'),rest);ok('1 m=%d'%m,G,join(Dg(m) if m!=7 else L('B7'),rest),1)
    elif u<.45: # etape 2
        k,q=random.choice([x for x in PC if x[0]>=2 and x[1]>=3]);pl=random.choice(PC[k,q]);br=[dirty(mild if i<2 else 0) for i in range(k)]
        j,r=divmod(q,3);ins=[L('B5')]*(j-(r>0))+([L('B7')] if r==1 else [D9()] if r==2 else []);random.shuffle(ins)
        a=[A(b) for b in br];S=sum(a);nb=len(pl[0]);w=k-2+24*j+(0,34,80)[r]
        ok('2 k=%d q=%d'%(k,q),whole(pl,br),cat(br,ins),S*(2*(1+(q+1)*(nb-1)-w)+23*q*(k-1))/2+0)
    elif u<.6:
        k=random.choice([3,4,5]);pl=PC[k,1][0];br=[dirty(mild)]+[clean(mild) for _ in range(k-1)];a=[A(b) for b in br];S=sum(a)
        i=[i for i in range(1,k) if has(br[i],'B5')]
        if i:
            i=random.choice(i);b2=list(br);b2[i]=swap(br[i],'B5',L('B7'));random.shuffle(b2)
            g=S*(k+1)+e2(a)+k*k-P(k)-34*(S+k-25)-119;G,G2=whole(pl,br),cat(b2);assert pn(G)-pn(G2)==g;ok('3a B5',G,G2,g)
        else:
            i,j=random.sample(range(1,k),2);b2=list(br);b2[i]=swap(br[i],'B7',L('B5'));b2[j]=swap(br[j],'B7',L('B5'));ok('3a B7B7',whole(pl,br),cat(b2,[L('B5')]),1)
    elif u<.8:
        k=random.choice([3,3,4,5]);pl=random.choice(PC[k,2]);br=[dirty(mild)]+[clean(mild) for _ in range(k-1)];a=[A(b) for b in br];S=sum(a);nb=k+2;TB=nb+3*comb(nb,2)
        i=random.randrange(1,k);b2=list(br)
        if has(br[i],'B7'):b2[i]=swap(br[i],'B7',L('B5'));ok('3b B7',whole(pl,br),cat(b2,[L('B5')]),1)
        else:b2[i]=swap(br[i],'B5',D9());ok('3b B5 k=%d'%k,whole(pl,br),cat(b2),S*(2*k+6)+2*e2(a)+TB-P(k)-80*(S+k-25)-276)
    elif u<.93:
        x,y=dirty(mild),clean(mild);a,b=A(x),A(y);G=whole(PC[2,2][0],[x,y])
        if has(y,'B7'):ok('3c B7',G,cat([x,swap(y,'B7',L('B5'))],[L('B5')]),1)
        elif a>23 and b>23:
            G2=cat([x,swap(y,'B5',D9())]);assert pn(G)-pn(G2)==3*(a-23)*(b-23);ok('3c B5',G,G2,1)
    else:
        # etapes 4,5 : milieu quelconque (y compris vide)
        def mid(k,brs):
            if k==2 and random.random()<.3:return join(*brs)
            while 1:
                kk,q=random.choice([x for x in PC if x[0]>=k and x[1]<=3 and x[0]<=4]+[(3,0)]*4)
                if kk>=k:break
            pl=V if q==0 else random.choice(PC[kk,q]);ex=[dirty(1) for _ in range(kk-k)]
            return (pl,ex)
        def app(m,brs):
            H,p=m[0];G=nx.Graph();G.add_nodes_from(range(len(H)));G.add_edges_from(H.edges())
            for x,b in zip(p,list(brs)+m[1]):G.add_edge(x,put(G,b))
            chk(G);return G
        for nm,o,nw in (('4',[D9(),D9()],[L('B5'),Dg(13)]),('5a',[D9(),L('B7')],[L('B5'),Dg(11)]),('5b',[L('B7')]*3,[L('B5'),L('B5'),Dg(11)])):
            m=mid(len(o),o)
            if isinstance(m,nx.Graph):ok(nm+' vide',m,join(*nw),1)
            else:ok(nm,app(m,o),app(m,nw),1)
for x in sorted(cnt):print(x,'essais',cnt[x],'gain min',mn[x])
# graphes extremaux aleatoires
for n in range(10,71,2):
    t,r=divmod(n-10,6)
    s=[L('B5')]*(t+1)+[D9()] if n in(14,20,26) else [L('B5')]*(t+2-r//2)+[L('B7')]*(r//2)
    vals=set()
    for _ in range(4):
        ls=list(s);random.shuffle(ls)
        while len(ls)>2:
            a=ls.pop(random.randrange(len(ls)));b=ls.pop(random.randrange(len(ls)));ls.append(vert(a,b))
        G=join(*ls);assert len(G)==n;vals.add(pn(G))
    f={14:2759,20:5864,26:9545}.get(n) or {4:(16*n*n-21*n-104)//2,0:(16*n*n+187*n-1460)//2,2:(16*n*n+395*n-1464)//2}[n%6]
    assert vals=={f},(n,vals,f)
print('formule = comptage direct n=10..70, 4 formes au hasard par n')
G,r=graph(D9());print('D9',RT(G,r),[(m,RT(*graph(Dg(m)))) for m in (11,13,15)],'losange',RT(*PC[2,2][0][:1],PC[2,2][0][1][0]),lib.from_)
