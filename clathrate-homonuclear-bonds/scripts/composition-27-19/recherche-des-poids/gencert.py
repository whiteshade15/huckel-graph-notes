from cert import *
sys.path.insert(0,'../..')
import reseau as R
def m(t):
    c=ctr(t)+.5; best=min((float(np.linalg.norm(np.array(p)+g-c)),i,g) for i,p in enumerate(R.P) for g in itertools.product((-1,0,1,2),repeat=3)); assert best[0]<.03,best; return best[1],best[2]
for mu in (Fr(1),Fr(13,10)):
    L=L3(C['T1']).prep(); M=20+19*mu; ok=None
    for den in (16,64,720,5040,50000):
        try: ok=cert(L,mu,float(M),T=25,den=den)
        except Exception as ex: print(ex)
        if ok: break
    q,D=ok; id={t:m(t) for t in L.S}; assert len(set(id.values()))==88
    for a,b in L.ed:
        (i,g),(j,h)=id[a],id[b]; assert (j,tuple(y-x for x,y in zip(g,h))) in R.N[i]
    json.dump(dict(mu=[mu.numerator,mu.denominator],D=int(D),sites=[[*id[t],int(q[L.cv[t]]*D)] for t in L.S],aretes=[[L.S.index(a),L.S.index(b),int(q[L.ce[frozenset((a,b))]]*D)] for a,b in L.ed]),open(f'c_{mu.numerator}_{mu.denominator}.json','w'))
