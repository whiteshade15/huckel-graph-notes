# Builds the extremal graphs and counts their paths vertex by vertex, without any formula.
import networkx as nx, random, sys
from check import f
def leaf(G,m):
    i=G.number_of_nodes(); v=list(range(i,i+m))
    H=nx.from_graph6_bytes({5:b'D]w',7:b'FQjR_',9:None}[m]) if m<9 else None
    if m<9: G.add_edges_from((v[a],v[b]) for a,b in H.edges()); return v[[x for x in H if H.degree(x)==2][0]]
    r,a,b,x=v[:4]; G.add_nodes_from(v[:4]); G.add_edges_from([(r,a),(r,b),(a,b),(a,x),(b,x)]); G.add_edge(x,leaf(G,5)); return r
def tree(t):
    if t==0:return nx.path_graph(2)
    T=nx.star_graph(3)
    for _ in range(t-1):
        l=random.choice([v for v in T if T.degree(v)==1]);n=T.number_of_nodes();T.add_edges_from([(l,n),(l,n+1)])
    return T
def build(t,sizes):
    T=tree(t);G=nx.Graph();m={};s=list(sizes);random.shuffle(s)
    for v in T:
        if T.degree(v)==1:m[v]=leaf(G,s.pop())
        else:m[v]=G.number_of_nodes();G.add_node(m[v])
    G.add_edges_from((m[a],m[b]) for a,b in T.edges());return G
def pn(G):
    def go(u,S):return 1+sum(go(w,S|{w}) for w in G[u] if w not in S)
    n=len(G);return (sum(go(u,{u}) for u in G)+n)//2
for n in range(10,54,2):
    t,r=divmod(n-10,6)
    if r==4 and n<32: s=[5]*(t+1)+[9]
    else: s=[5]*(t+2-r//2)+[7]*(r//2)
    G=build(t,s);assert len(G)==n and nx.is_connected(G) and all(d==3 for _,d in G.degree());assert pn(G)==f(n),(n,pn(G),f(n))
print('extremal graphs, n = 10..52: direct count = formula')
