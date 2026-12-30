import subprocess,sys,random
sys.path.insert(0,'./')
def hnf(n):
    for a in range(1,n+1):
        if n%a: continue
        for d in range(1,n//a+1):
            if (n//a)%d: continue
            f=n//a//d
            for b in range(d):
                for c in range(f):
                    for e in range(f): yield [[a,b,c],[0,d,e],[0,0,f]]
random.seed(int(sys.argv[1])); import time; t=time.time(); best={}
while time.time()-t<105:
    n=random.choice([3,4,5,6,8,12]); H=random.choice(list(hnf(n))); s=str(H).replace(' ','')
    x=subprocess.run(['python3','net.py',s],capture_output=True,text=True).stdout
    o=subprocess.run(['./an','19','4',str(random.randrange(10**6))],input=x,capture_output=True,text=True).stdout.strip().split('\n')[-1]
    v=float(o.split()[-1])
    if v<best.get(n,(9,))[0]: best[n]=(v,s)
print(best)
