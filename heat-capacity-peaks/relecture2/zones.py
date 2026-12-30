# verifie zone 0<t<t_M : 1 montee, 1 descente ; ecarts O(...) hors t_M
import mpmath as mp, random
mp.mp.dps=60; random.seed(3)
bad=0;tot=0;mx=0
for tr in range(60):
    n=random.randint(1,4); F=[mp.mpf(0)]+[mp.mpf(v) for v in sorted(random.uniform(.2,5) for _ in range(n-1))]
    b=[mp.e**random.gauss(0,1.5) for _ in F]; l=mp.mpf(random.choice([.05,.3,1,3,8])); k=1+l; c=mp.e**random.gauss(0,1.5)
    for lM in (12,30,80):
        M=mp.mpf(10)**lM; tM=(k+4)*mp.log(M)/M
        def y(t):
            Z=sum(b[i]*mp.e**(-F[i]*t) for i in range(n)); m=sum(b[i]*F[i]*mp.e**(-F[i]*t) for i in range(n))/Z
            v=sum(b[i]*(F[i]-m)**2*mp.e**(-F[i]*t) for i in range(n))/Z
            o=c*M**k*mp.e**(-M*t)/Z; p=o/(1+o); q=1/(1+o)
            return p*q*(t*M)**2*(1-m/M)**2+q*t*t*v, t*t*v
        N=1500; s=[]
        for j in range(1,N+1):
            s.append(y(tM*j/N)[0]>l)
        ch=sum(s[i]!=s[i+1] for i in range(N-1)); tot+=1
        if not(ch==2 and not s[0] and not s[-1]): bad+=1; print('ECART',n,l,lM,ch,s[0],s[-1])
        for j in range(0,40):
            t=tM*mp.e**(mp.mpf(j)*.8); a,bq=y(t); mx=max(mx,abs(a-bq)*M**3/mp.log(M)**2/(k+4)**2/c) if j<3 else mx
print('cas',tot,'mauvais',bad,'|y-yQ| normalise max',mp.nstr(mx,5))
