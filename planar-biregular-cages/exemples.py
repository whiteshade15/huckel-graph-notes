# Reprend les 6 cas d'existence, écrit un graphe par m (liste d'arêtes) et le vérifie avec networkx (planarité, degrés, triangle, connexité)
import subprocess, sys, ast, networkx as nx
P=sys.argv[1]; out=open('exemples.txt','w')
for m,n in [(8,18),(9,20),(10,22),(11,24),(12,25),(13,26)]:
    txt=subprocess.run(['python3','cages_plantri.py',P,str(m),str(n)],capture_output=True,text=True).stdout.splitlines()
    adj=ast.literal_eval(txt[2].split('T adj ',1)[1]); rem=ast.literal_eval(txt[1].split('aretes retirees ')[1].split(' connexe')[0])
    G=nx.Graph(); G.add_edges_from((u,v) for u in range(n) for v in adj[u]); G.remove_edges_from(rem)
    degs=sorted(set(d for _,d in G.degree()))
    ok=nx.check_planarity(G)[0] and degs==[5,m] and G.number_of_nodes()==n and sum(nx.triangles(G).values())>0 and nx.is_connected(G)
    line='m=%d n=%d planaire=%s degres=%s triangles>0=%s connexe=%s OK=%s'%(m,n,nx.check_planarity(G)[0],degs,sum(nx.triangles(G).values())>0,nx.is_connected(G),ok)
    print(line); out.write(line+'\n'+' '.join('%d-%d'%e for e in sorted(G.edges()))+'\n')
