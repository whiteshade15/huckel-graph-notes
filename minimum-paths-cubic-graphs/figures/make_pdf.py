# Draws the extremal graphs, checks every drawn graph (cubic, connected, path count = formula), and builds note.html
# usage: python3 make_pdf.py ; node print.js        needs: pandoc, networkx, playwright
import math, re, subprocess, networkx as nx
NOTE='../note.md'
RED,BLUE,GREEN,INK='#c0392b','#1f5fa8','#1e8449','#222'
# blocks in local coordinates: root at (0,0), growing along +y
B5=([(0,0),(-1,1.05),(1,1.05),(0,.5),(0,1.6)],[(0,1),(0,2),(1,3),(1,4),(2,3),(2,4),(3,4)])
B7=([(0,0),(-.62,.7),(.62,.7),(-1.05,1.75),(1.05,1.75),(0,2.3),(0,1.2)],
    [(0,1),(0,2),(1,2),(1,3),(2,4),(3,5),(3,6),(4,5),(4,6),(5,6)])
DI=([(0,0),(-.75,.75),(.75,.75),(0,1.5)],[(0,1),(0,2),(1,2),(1,3),(2,3)])
class Fig:
    def __init__(s): s.p=[];s.e=[];s.c=[]
    def v(s,x,y,c=INK): s.p.append((x,y));s.c.append(c);return len(s.p)-1
    def edge(s,a,b,c=INK): s.e.append((a,b,c))
    def block(s,B,at,ang,col):
        a=math.radians(ang-90);ids=[s.v(at[0]+x*math.cos(a)-y*math.sin(a),at[1]+x*math.sin(a)+y*math.cos(a),col) for x,y in B[0]]
        for i,j in B[1]: s.edge(ids[i],ids[j],col)
        return ids
    def arm(s,u,ang,kind,L=.95):
        d=(math.cos(math.radians(ang)),math.sin(math.radians(ang)));x,y=s.p[u];at=(x+L*d[0],y+L*d[1])
        if kind=='D':
            i=s.block(DI,at,ang,GREEN);s.edge(u,i[0]);return s.arm(i[3],ang,'5',.75)
        i=s.block(B5 if kind=='5' else B7,at,ang,BLUE if kind=='5' else RED);s.edge(u,i[0])
    def check(s,want):
        G=nx.Graph([(a,b) for a,b,_ in s.e]);n=len(s.p)
        assert len(G)==n and G.number_of_edges()==len(s.e) and nx.is_connected(G) and all(d==3 for _,d in G.degree())
        def go(u,S): return 1+sum(go(w,S|{w}) for w in G[u] if w not in S)
        c=(sum(go(u,{u}) for u in G)+n)//2
        assert c==want,(n,c,want); s.n,s.pn,s.G=n,c,G; print('n =',n,' paths counted =',c); return s
    def svg(s,u=15):
        xs=[p[0] for p in s.p];ys=[p[1] for p in s.p];m=.3;x0,y1=min(xs)-m,max(ys)+m
        w,h=(max(xs)+m-x0)*u,(y1-min(ys)+m)*u;P=[((x-x0)*u,(y1-y)*u) for x,y in s.p]
        o=f'<svg width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.1f} {h:.1f}">'
        for a,b,c in s.e:o+='<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.3"/>'%(*P[a],*P[b],c)
        for (x,y),c in zip(P,s.c):o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{c}"/>'
        return o+'</svg>'
def f(n):
    if n in(14,20,26):return {14:2759,20:5864,26:9545}[n]
    return {4:16*n*n-21*n-104,0:16*n*n+187*n-1460,2:16*n*n+395*n-1464}[n%6]//2
def star(k):
    g=Fig();c=g.v(0,0)
    for a,x in zip((90,210,330),k):g.arm(c,a,x)
    return g
def cat(k): # leaves: left up, left down, middle, right up, right down
    g=Fig();a,b,c=g.v(-1.9,0),g.v(0,0),g.v(1.9,0);g.edge(a,b);g.edge(b,c)
    for u,ang,x in zip((a,a,b,c,c),(135,225,90,45,315),k):g.arm(u,ang,x)
    return g
figs=[star('555').check(f(16)),star('755').check(f(18)),star('D55').check(f(20)),
      cat('55755').check(f(30)),cat('75555').check(f(30)),cat('75575').check(f(32))]
assert not nx.is_isomorphic(figs[3].G,figs[4].G)
def single(B,c): g=Fig();g.block(B,(0,0),90,c);return g.svg(26)
cap=['<b>n = 16</b> (n ≡ 4): all B<sub>5</sub>','<b>n = 18</b> (n ≡ 0): one B<sub>7</sub>','<b>n = 20</b> (exception): a diamond',
     '<b>n = 30</b>, first minimiser','<b>n = 30</b>, second minimiser','<b>n = 32</b> (n ≡ 2): two B<sub>7</sub>, one of 3 minimisers']
cell=lambda i:f'<div class=c>{figs[i].svg(20 if i<3 else 18.5)}<p>{cap[i]}<br>{figs[i].pn} paths</p></div>'
page1=f'''<h1>The minimum number of paths in a connected cubic graph</h1>
<p class=by>Cyrus White (whiteshade15), 31 December 2026. Found and written with the help of an AI system (Claude). Not peer reviewed.<br>
Programs: github.com/whiteshade15/huckel-graph-notes, folder minimum-paths-cubic-graphs</p>
<p>pn(G) is the number of paths of a simple graph G, single vertices included, a path and its reverse being counted once. Cambie (arXiv 2608.23542, Theorem 2) disproved a conjecture of Knor, Sedlar, Škrekovski and Yang (arXiv 2503.00558, Conjecture 16) on the connected cubic graphs that minimise pn. He suggested that the sharp bound might be provable and that the extremal graphs might not be unique. This note confirms both points.</p>
<div class=th><p><b>Theorem.</b> For even n ≥ 10, the minimum of pn(G) over connected cubic graphs of order n, and the graphs that attain it, are as follows.</p>
<table><tr><th>n</th><th>minimum of pn</th><th>blocks at the leaves</th></tr>
<tr><td>n ≡ 4 (mod 6)</td><td>(16n² − 21n − 104)/2</td><td>all B<sub>5</sub></td></tr>
<tr><td>n ≡ 0 (mod 6)</td><td>(16n² + 187n − 1460)/2</td><td>one B<sub>7</sub>, the others B<sub>5</sub></td></tr>
<tr><td>n ≡ 2 (mod 6), n ≥ 32</td><td>(16n² + 395n − 1464)/2</td><td>two B<sub>7</sub>, the others B<sub>5</sub></td></tr>
<tr><td>n = 14, 20, 26</td><td>2759, 5864, 9545</td><td>all B<sub>5</sub>, and a diamond next to one of them</td></tr></table>
<p>The minimisers are exactly the graphs obtained from a tree with ⌊(n−10)/6⌋ internal vertices, all of degree 3, by replacing each leaf with a block. The shape of the tree and the places of the B<sub>7</sub> are free.</p></div>
<div class="row k"><div class=c>{single(B5,BLUE)}<p>B<sub>5</sub></p></div><div class=c>{single(B7,RED)}<p>B<sub>7</sub></p></div><div class=c>{single(DI,GREEN)}<p>diamond</p></div></div>
<div class=row>{cell(0)}{cell(1)}{cell(2)}</div><div class=row>{cell(3)}{cell(4)}{cell(5)}</div>
<p class=fc><b>Figure 1.</b> The blocks (root at the bottom) and some extremal graphs. Black vertices are the internal vertices of the tree.</p>'''
md=open(NOTE).read();i=md.index('## 2. Tools')
det='''## 1. Details of the statement

For n = 4, 6, 8 the minimum is 34, 135, 376. B5 is K4 with one edge subdivided, and B7 is the graph on 7 vertices with graph6 code `FQjR_`. The root of each is its vertex of degree 2. A tree with no internal vertex is a single edge. For n = 14, 20, 26 the diamond (K4 minus an edge) is inserted in the edge carrying one of the B5 blocks. The minimiser is unique for 10 ≤ n ≤ 28, and there are 2, 3, 2 minimisers for n = 30, 32, 34.

The proof is by hand except for one finite table (Lemma 2), which is an exhaustive computation.

'''
body=subprocess.run(['pandoc','-f','gfm+hard_line_breaks','-t','html'],input=det+md[i:],text=True,capture_output=True,check=True).stdout
body=re.sub(r'\b([nT])_B\b',r'\1<sub>B</sub>',body);body=re.sub(r'\ba_([ijk])\b',r'a<sub>\1</sub>',body);body=re.sub(r'\bB([57])\b',r'B<sub>\1</sub>',body)
css='''@page{size:A4;margin:17mm 18mm}body{font:10.6pt/1.36 "Liberation Serif","DejaVu Serif",serif;color:#111;margin:0}h1{font-size:17pt;margin:0 0 4px}
h2{font-size:13pt;margin:16px 0 6px;break-after:avoid}p{margin:6px 0}.by{font-size:9.3pt;color:#444}.th{border-left:3px solid #1f5fa8;padding:1px 0 1px 11px;margin:9px 0}
table{border-collapse:collapse;margin:7px 0;break-inside:avoid}td,th{border-bottom:1px solid #bbb;padding:3px 16px 3px 3px;text-align:left}
.row{display:flex;justify-content:space-around;align-items:flex-end;margin-top:7px}.k{justify-content:center;gap:60px}.c{text-align:center}.c p{font-size:9.2pt;margin:2px 0;line-height:1.25}.fc{font-size:9.5pt;text-align:center}
.rest{break-before:page;font-size:10.1pt;line-height:1.31}code{font-size:9pt}sub{line-height:0;font-size:72%;vertical-align:-.25em}'''
open('note.html','w').write(f'<!doctype html><html lang=en><meta charset=utf-8><title>The minimum number of paths in a connected cubic graph</title><style>{css}</style>{page1}<div class=rest>{body}</div></html>')
