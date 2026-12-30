def parts(n,m=None):
    m=m or n
    if n==0:yield ();return
    for i in range(min(n,m),0,-1):
        for r in parts(n-i,i):yield (i,)+r
