"""Controle separe (numpy + entiers Python). Sortie attendue : check.txt. Duree ~20 s.
1) G_m : inverse exacte = suite de Narayana, degre<=3, planarite, connexite, couplage parfait unique, ecart, constante.
2) majorant du theoreme B sur matrices aleatoires + egalite pour Fano ; 3) theoreme A sur matrices triangulaires aleatoires."""
import numpy as np, random, math, networkx as nx
random.seed(1); np.random.seed(1)
psi=1.4655712318767680
a=[0,1,1,1]
while len(a)<200: a.append(a[-1]+a[-3])
def Bm(m):
    return [[1 if i-j in (0,1,3) else 0 for j in range(m)] for i in range(m)]
def inv_tri(B):
    m=len(B); X=[[0]*m for _ in range(m)]
    for i in range(m):
        for j in range(m): X[i][j]=(i==j)-sum(B[i][k]*X[k][j] for k in range(i))
    return X
def nbpm(B):
    m=len(B); d={0:1}
    for r in B:
        e={}
        for s,c in d.items():
            for j in range(m):
                if r[j] and not s>>j&1: e[s|1<<j]=e.get(s|1<<j,0)+c
        d=e
    return d.get((1<<m)-1,0)
alpha=a[150]/psi**150; C=2*(1-psi**-2)/alpha
print("alpha=%.6f  constante C=2(1-psi^-2)/alpha=%.6f"%(alpha,C))
for m in range(2,31):
    B=Bm(m); X=inv_tri(B)
    assert all(X[i][j]==((-1)**(i-j)*a[i-j+1] if i>=j else 0) for i in range(m) for j in range(m))
    A=np.array(B); assert A.sum(0).max()<=3 and A.sum(1).max()<=3
    G=nx.Graph([(('r',i),('c',j)) for i in range(m) for j in range(m) if B[i][j]])
    assert nx.is_connected(G) and nx.check_planarity(G)[0]
    if m<=14: assert nbpm(B)==1
    K=np.array([[abs(x) for x in r] for r in X],float); n=np.linalg.norm(K,2)
    print("m=%2d atomes=%2d ecart=%.3e ecart*psi^m=%.6f"%(m,2*m,2/n,2/n*psi**m))
F=np.array([[1 if (j-i)%7 in (0,1,3) else 0 for j in range(7)] for i in range(7)])
print("Fano |det|=%d, 24^(m/7) avec m=7 : 24"%round(abs(np.linalg.det(F))))
c=-(3.5-math.log(4.5))/49; y=np.linspace(1e-6,9,200001)
print("min(q-log) sur (0,9] = %.1e"%(math.log(2)+(y-2)/2+c*(y-2)**2-np.log(y)).min())
worst=0; t=0
while t<20000:
    m=random.randint(1,16); M=np.zeros((m,m),int)
    for _ in range(3*m*3):
        i,j=random.randrange(m),random.randrange(m)
        if not M[i,j] and M[i].sum()<3 and M[:,j].sum()<3: M[i,j]=1
    d=abs(np.linalg.det(M)); t+=1
    if d>.5: worst=max(worst,math.log(d)/m)
print("max |det|^(1/m) aleatoire = %.4f <= 24^(1/7) = %.4f"%(math.exp(worst),24**(1/7)))
t=0; eg=0
for _ in range(3000):
    m=random.randint(4,30); B=[[int(i==j) for j in range(m)] for i in range(m)]
    for i in range(1,m):
        for k in random.sample(range(max(0,i-5),i),min(i,5,2)): B[i][k]=1
    X=inv_tri(B)
    for i in range(m):
        for j in range(i+1): assert abs(X[i][j])<=a[i-j+1]; t+=1
print("theoreme A : %d coefficients verifies, aucune violation"%t)
