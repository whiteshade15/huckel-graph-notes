def g6decode(s):
    s=s.strip(); b=[ord(c)-63 for c in s]
    n=b[0]; bits=[]
    for x in b[1:]:
        for i in range(5,-1,-1): bits.append((x>>i)&1)
    adj=[0]*n; k=0; E=[]
    for j in range(1,n):
        for i in range(j):
            if bits[k]: adj[i]|=1<<j; adj[j]|=1<<i; E.append((i,j))
            k+=1
    return n,adj,E
