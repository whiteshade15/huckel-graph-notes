# Relecture : verification formelle des polynomes (k et q quelconques) de la section 4
import sympy as sp
k,p,q,m,n,t,a,b,N,j=sp.symbols('k p q m n t a b N j')
R=sp.Rational; C2=lambda x:x*(x-1)/2
print('C racine', sp.factor(379+2*(((m+1)/2)**2-64)-(m**2+2*m+503)/2))
print('C accroissement', sp.expand(C2(N-2)+(2*N-3)*(N/2+2)+2))
print('T(N)>=N^3/4 :', sp.expand(R(3,2)*N**2-1-(N**3-(N-2)**3)/4),'; 50:',50**2/4-8*50-198,' 48:',48**2/4-8*48-198)
g1=sp.expand(23*((m**2+2*m+503)/2-4*m-55)+m*(m-1)*(m+3)/4+m-(4*m+55)**2/2)
print('etape1 gain',g1,' -annonce=',sp.expand(g1-(m**3/4+4*m**2-289*m+3000)),' m=17:',g1.subs(m,17), 'annonce m=17:',(m**3/4+4*m**2-289*m+3000).subs(m,17))
def tree(tv,leaves):
    W=tv+sum(r for r,_ in leaves);return W,sp.expand(tv+sum(T for _,T in leaves)+(W**2-tv-sum(r*r for r,_ in leaves))/2)
L5,L7,L9=(23,57),(57,176),(103,333)
print('--- etape 2 : polynomes exacts en p, q=3j+r')
def tr(tv,n5,extra):  # n5 symbolique
    W=tv+23*n5+sum(r for r,_ in extra);return W,tv+57*n5+sum(T for _,T in extra)+(W**2-tv-529*n5-sum(r*r for r,_ in extra))/2
for r,ex in ((0,[]),(1,[L7]),(2,[L9])):
    Q=3*j+r;w,T=tr(p+j,j-(1 if r else 0),ex);nb=p+2*Q;rho=1+(Q+1)*(nb-1);TB=nb+(Q+1)*C2(nb)
    br=sp.expand(2*(rho-w)+23*Q*(p+1));g=sp.expand(23*(p+2)*br/2+TB-T)
    P=sp.Poly(g,p);print('r',r,'crochet',sp.factor(sp.expand(br.subs(p,0))),'+p*',sp.factor(br.coeff(p,1)),'| p2:',P.coeff_monomial(p**2),'| p1:',sp.expand(P.coeff_monomial(p)),'| p0:',sp.expand(P.coeff_monomial(1)))
    print('   p0 pour j=1..6:',[P.coeff_monomial(1).subs(j,i) for i in range(1,7)],' p1:',[P.coeff_monomial(p).subs(j,i) for i in range(1,4)],'racines reelles p0:',[sp.N(x,4) for x in sp.Poly(P.coeff_monomial(1),j).nroots()],'racines p1',[sp.N(x,4) for x in sp.Poly(P.coeff_monomial(p),j).nroots()])
print('--- etape 3')
def e2(l7): # l7 branches a 57, k-l7 a 23
    S=57*l7+23*(k-l7);return S,(S**2-l7*57**2-(k-l7)*529)/2
S,e=e2(0);PT=(k-2)+C2(k-2)
print('3a B5->B7 :',sp.factor(sp.expand(S*(k+1)+e+k*k-PT-34*(S+k-25)-119)), [sp.expand(S*(k+1)+e+k*k-PT-34*(S+k-25)-119).subs(k,i) for i in (3,4,5)])
def T1(): return tr(k-1,1,[])
w,Tn=T1();S,e=e2(2);S0,e0=e2(0)
g=sp.expand(S*(2*k-1)+2*e+k*k-S0*w-e0-Tn);print('3a B7,B7 :',g,[g.subs(k,i) for i in (3,4)],'avec baisse des T internes negligee')
S,e=e2(1);nb=k+2;TB=nb+3*C2(nb)
g=sp.expand(S*(3*k+4)+3*e+TB-S0*w-e0-Tn);print('3b B7 :',g,[g.subs(k,i) for i in (3,4)])
S,e=e2(0);g=sp.expand(S*(2*k+6)+2*e+TB-PT-80*(S+k-25)-276);print('3b B5 :',sp.factor(g),[g.subs(k,i) for i in (3,4,5)])
print('3c :',sp.factor(sp.expand(4*a*b+11*(a+b)+23-(a*b+80*(a+b-23)+276))))
g=sp.expand(11*(a+b)+4*a*b+23-24*(a+b-34)-a*(b-34)-(57+1+23));print('3c B7 :',g,g.subs({a:23,b:57}))
print('--- bilan');
for nm,off,lv in (('4',10,(t+2,[])),('0',12,(t+1,[L7])),('2 B7B7',14,(t,[L7,L7])),('2 los',14,(t+1,[L9]))):
    f=sp.expand(tr(t,*lv)[1]);print(nm,f,'=',sp.expand(2*f.subs(t,(n-off)/6)),'/2')
