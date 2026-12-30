from mpmath import mp,mpf,exp,log
mp.dps=60
def cum(l,la,t):
    e=[x*t+y for x,y in zip(l,la)];m=max(e);p=[exp(x-m) for x in e];Z=sum(p);p=[x/Z for x in p]
    m=sum(a*b for a,b in zip(p,l));M=[sum(a*(b-m)**k for a,b in zip(p,l)) for k in range(5)]
    return M[2],M[3],M[4]-3*M[2]**2
def grid(l,la,N=60):
    g=[]
    for i in range(len(l)):
        for j in range(i):
            d=l[i]-l[j];c=(la[j]-la[i])/d
            g+=[c+mpf(k)*20/N/d for k in range(-N,N+1)]
    return sorted(g)
def ch(f,g):
    ls=0;z=[]
    for t in g:
        v=f(t);s=1 if v>0 else -1 if v<0 else 0
        if s and ls and s!=ls:z.append((float(t),s))
        if s:ls=s
    return z
def S(l,la):
    def f(t):
        a,b,c=cum(l,la,t);return c/a-mpf(3)/2*(b/a)**2
    return f
if __name__=="__main__":
    for l,la in [([0,0.068127945521203909,0.48228576366651787,3],[-5.1403528901400932,-0.86299040866522359,-1.0505468530934929,-3.1820301759079972]),([0,2.6151958333316854,2.9665168462518992,3],[0.086882438477234883,-10.098573530960726,-12.79324637925888,-12.081423919193524])]:
        l=[mpf(x) for x in l];la=[mpf(x) for x in la];g=grid(l,la)
        print(len(g),[(a,b) for a,b in ch(S(l,la),g)])
        f=S(l,la)
        for t in [g[0],-40,-20,-10,0,5,10,20,g[-1]]: print(float(t),float(f(t)))
