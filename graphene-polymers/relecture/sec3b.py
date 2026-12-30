import random
src=open('sec3.py').read();src=src[:src.index('for d in(0,1):go(')];exec(src)
random.seed(5);A=None;tot=0
for z in range(3000):
    N=random.randint(8,60);H={(0,0)};mode=random.random();R=random.choice([3,4,5,8])
    for _ in range(20*N):
        if len(H)>=N:break
        a=random.choice(sorted(H));b=add(a,random.choice(D))
        if b in H or max(abs(b[0]),abs(b[1]),abs(b[0]+b[1]))>R:continue
        nbr=[add(b,d) in H for d in D];runs=sum(nbr[k] and not nbr[k-1] for k in range(6))
        if runs!=1 or (sum(nbr)>1 and random.random()<mode):continue
        H.add(b)
    c=ring(H);assert c and inside(c)==H
    check(c);tot+=1
agg=Counter()
for (n,a,b),v in st.items():agg[a,b]+=v
print(tot,dict(agg),"n max",max(k[0] for k in st))
