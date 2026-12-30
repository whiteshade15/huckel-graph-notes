# Relecture finale : toutes les economies de l'etape 1-6 en polynomes exacts (sympy), sans check.py ni symb.py.
from sympy import *
k,q,j,p,t,m,N,n=symbols('k q j p t m N n',positive=True)
ex=expand
def C2(x): return x*(x-1)/2
def tree(sing,leaves):  # (W, T) ; leaves=[(mult,R,T)] ; liaisons uniques
    W=sing+sum(c*R for c,R,_ in leaves); S2=sing+sum(c*R**2 for c,R,_ in leaves)
    return ex(W), ex(sing+sum(c*T for c,_,T in leaves)+(W**2-S2)/2)
B5,B7,D9=(23,57),(57,176),(103,333)
print('D11,13,15',[tree(1,[(2-i,*B5),(i,*B7)]) for i in(0,1,2)])
# etape 1
for i in(0,1,2):
    W,T=tree(t,[(t+1-i,*B5),(i,*B7)]); print('D(m) i=',i,'R=',W,' (4m+55)^2/2-T =',ex((4*(6*t+5+2*i)+55)**2/2-T),' 4m+55-R=',ex(4*(6*t+5+2*i)+55-W))
print('gain1-annonce',ex(23*((m**2+2*m+503)/2-4*m-55)+m+m*(m-1)*(m+3)/4-(4*m+55)**2/2-(m**3/4+4*m**2-289*m+3000)))
# lemme 3
print('Tinc',ex(C2(N-2)+(2*N-3)*(N/2+2)+2-(3*N**2/2-1)),'Rinc',ex((m-3)+(m+3)-2*m), 'inc - inc(N^3/4)',ex(3*N**2/2-1-(N**3-(N-2)**3)/4))
print('N^3/4 - (8N^2+198N) racine',solve(N**3/4-8*N**2-198*N,N))
# etape 2
for r,(ls,add) in enumerate([([(j,*B5)],0),([(j-1,*B5),(1,*B7)],34),([(j-1,*B5),(1,*D9)],80)]):
    Q=3*j+r; K=p+2; nb=K-2+2*Q
    w,Tn=tree(K-2+j,ls); assert ex(w-(K-2+24*j+add))==0
    br=ex(2*(1+(Q+1)*(nb-1)-w)+23*Q*(K-1)); g=ex(br*23*K/2+nb+(Q+1)*C2(nb)-Tn)
    print('r',r,'crochet',br,'| gain',Poly(g,p).all_coeffs(), '| crochet-(4q2+9q-128+25pq)=',ex(br-(4*Q**2+9*Q-128+25*p*Q)))
    P=Poly(g,p).all_coeffs(); q_=Q
    print('   note.md : p2 - (287.5q+q/2)=',ex(P[0]-(Rational(575,2)*q_+q_/2)),' p1 - minorant=',ex(P[1]-(Rational(23,2)*(4*q_**2+9*q_-128)+575*q_+(q_+1)*(4*q_-1)/2-8*q_-Rational(129,2))),' p0 - minorant=',ex(P[2]-(2*q_**3+61*q_**2-Rational(613,2)*q_-4992)))
# etape 3 : S = somme, e2 fonctions de a1,a2,reste ; derivees
def e2(L): return (sum(L)**2-sum(x**2 for x in L))/2
a1,a2,x=symbols('a1 a2 x',positive=True) # k-2 autres branches toutes = x
S=a1+a2+(k-2)*x; E=lambda u,v:u*v+(u+v)*(k-2)*x+x**2*C2(k-2)
def show(nm,g,pt): print(nm,'| d/da1 =',factor(diff(g,a1)),'| coin',factor(ex(g.subs(pt))))
g=(2*k-1)*S+2*E(a1,a2)+k**2-((k-2)*S+E(a1,a2)+tree(k-2,[])[1])-34*(S+k-2-23)-119
show('q1 B5->B7',g,{a1:23,a2:23,x:23})
w,Tn=tree(k-1,[(1,*B5)])
g=(2*k-1)*S+2*E(a1,a2)+k**2-(w*(S-68)+E(a1-34,a2-34)+Tn); show('q1 2xB7',g,{a1:57,a2:57,x:23}); print('  d/dx/(k-2)',factor(diff(g,x)/(k-2)))
nb=k+2;TB=nb+3*C2(nb)
g=(3*k+4)*S+3*E(a1,a2)+TB-(w*(S-34)+E(a1-34,a2)+Tn); show('q2 B7',g,{a1:57,a2:23,x:23}); print('  d/da2',factor(diff(g,a2)))
g=(3*k+4)*S+3*E(a1,a2)+TB-((k-2)*S+E(a1,a2)+tree(k-2,[])[1])-80*(S+k-2-23)-276; show('q2 B5->D9',g,{a1:23,a2:23,x:23})
a,b=symbols('a b'); w,Tn=tree(1,[(1,*B5)])
g=ex(23+11*(a+b)+4*a*b-(Tn+w*(a+b-34)+a*(b-34)));print('q2k2 B7',g,g.subs({a:23,b:57}),diff(g,a),diff(g,b))
print('q2k2 B5',factor(4*a*b+11*(a+b)+23-(a*b+80*(a+b-23)+276)))
# etape 6
for nm,s,ls,sh,f in [('B5',t,[(t+2,*B5)],10,16*n**2-21*n-104),('1B7',t,[(t+1,*B5),(1,*B7)],12,16*n**2+187*n-1460),('2B7',t,[(t,*B5),(2,*B7)],14,16*n**2+395*n-1464),('D9',t,[(t+1,*B5),(1,*D9)],14,None)]:
    T=tree(s,ls)[1]; print(nm,T,'' if f is None else ex(T-f.subs(n,6*t+sh)/2))
# lemme 3(b) petites valeurs, depart 18 puis 16
def val(n):
    if n in(14,20,26): return {14:2759,20:5864,26:9545}[n]
    return {4:(16*n*n-21*n-104)//2,0:(16*n*n+187*n-1460)//2,2:(16*n*n+395*n-1464)//2}[n%6]
for s,v in((18,9735),(16,5502)):
    bad=[]
    for M in range(s+2,400,2):
        v+=3*M*M//2-1
        if v<=val(M): bad.append(M)
    print('depart',s,'echecs',bad)
