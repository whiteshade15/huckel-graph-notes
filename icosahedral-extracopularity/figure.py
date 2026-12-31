# Dessin : icosaèdre en projection (arêtes = classe 63,43°, 30 paires) et histogrammes des multiplicités.
import itertools, math
phi=(1+5**.5)/2
P=[(0,s1,s2*phi) for s1 in (1,-1) for s2 in (1,-1)]+[(s1,s2*phi,0) for s1 in (1,-1) for s2 in (1,-1)]+[(s2*phi,0,s1) for s1 in (1,-1) for s2 in (1,-1)]
a,b=0.35,0.5  # rotation pour éviter les recouvrements
def rot(p):
    x,y,z=p; x,z=x*math.cos(a)+z*math.sin(a),-x*math.sin(a)+z*math.cos(a); y,z=y*math.cos(b)-z*math.sin(b),y*math.sin(b)+z*math.cos(b); return x,y,z
R=[rot(p) for p in P]
E=[(i,j) for i,j in itertools.combinations(range(12),2) if abs(sum((P[i][t]-P[j][t])**2 for t in range(3))-4)<1e-9]
assert len(E)==30
L=[r"\begin{tikzpicture}[scale=1.05]"]
for i,j in E:
    z=(R[i][2]+R[j][2])/2; st="black!35,dashed" if z<-0.3 else "black,thick"
    L.append(rf"\draw[{st}] ({R[i][0]:.3f},{R[i][1]:.3f})--({R[j][0]:.3f},{R[j][1]:.3f});")
for x,y,z in R: L.append(rf"\fill[{'black!40' if z<-0.3 else 'black'}] ({x:.3f},{y:.3f}) circle (1.6pt);")
L.append(r"\node at (0,-2.45) {\small regular icosahedron};")
# histogrammes
def bars(x0,ms,name,E):
    out=[]; w=0.42
    for t,m in enumerate(ms):
        out.append(rf"\fill[black!{70-15*t}] ({x0+t*w:.2f},-1.9) rectangle ({x0+t*w+0.34:.2f},{-1.9+m*0.11:.2f}); \node[above,font=\scriptsize] at ({x0+t*w+0.17:.2f},{-1.9+m*0.11:.2f}) {{{m}}};")
    out.append(rf"\node[font=\small,align=center] at ({x0+len(ms)*w/2-0.04:.2f},-2.45) {{{name}\\ $E={E}$}};")
    return out
L+=bars(3.0,[30,30,6],"icosahedron","4.696")
L+=bars(5.0,[24,24,12,6],"cuboctahedron","4.221")
L.append(r"\draw (2.85,-1.9)--(6.85,-1.9);")
L.append(r"\end{tikzpicture}")
open("fig.tex","w").write("\n".join(L)+"\n")
