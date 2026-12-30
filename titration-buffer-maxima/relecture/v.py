from ex import *;import sympy as sp,random
x=sp.symbols('x');random.seed(5);bad=0
for _ in range(150):
    p=[1]
    for _ in range(random.randint(1,4)):
        q=[random.randint(-9,9) for _ in range(random.randint(2,4))]
        while q[-1]==0:q[-1]=random.randint(-9,9)
        for _ in range(random.randint(1,3)):p=mul(p,q)
    r=sp.roots;P=sp.Poly(list(reversed(p)),x);n=0
    for f,m in P.factor_list()[1]:
        if m%2:n+=sum(1 for z in f.real_roots() if z>0)
    bad+=n!=changes(p)
print('compteur contre sympy : desaccords',bad,'/150')
# contre-exemple {0,1,5}
a=[10,37,0,0,0,26];f=[0,20,0,0,0,19];print('0,1,5 :',changes(ders([u*v for u,v in zip(a,f)],a,2)[2]))
# point de passage t=2 sigma i et non 4 sigma i
s,i,t=sp.symbols('s i t');h=lambda j:j*t-s*j**2;print(sp.solve(sp.expand(h(i+1)-h(i-1)),t), sp.expand(h(i-1)-h(i+1)))
