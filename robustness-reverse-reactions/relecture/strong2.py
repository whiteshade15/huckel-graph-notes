from strong import *
import time
mp.mp.dps=50
def solve(T,U,e,y0,b0):
    e=mp.mpf(e)
    a=lambda b:b*(1+e*b)/(e+b)
    F=lambda b,y:(a(b)*(1+y)+b*(1+y+y**2+y**3)-T, y+a(b)*y+b*(y+2*y**2+3*y**3)-U)
    b,y=mp.findroot(F,(b0,y0),tol=1e-40); return a(b),b,y
for T,U in [(18,38),(40,90)]:
    a0=aend(T,U); y0=U-T+a0; S=1+y0+y0**2+y0**3
    for e in ('1e-7','1e-8','1e-10'):
        b0=float(e)*a0/(1-a0)
        res=[]
        for (bb,yy) in [(b0,y0)]+interior(T,U):
            try:
                a,b,y=solve(T,U,e,yy,bb); x=np.array([float(v) for v in (a,b,y,a*y,b*y,b*y**2,b*y**3)])
                Jm=ff(float(e))[1](0,x); ev=sorted(red(Jm).real)[::-1]
                res.append(('a=%s'%mp.nstr(a,9),'b=%s'%mp.nstr(b,5),'y=%s'%mp.nstr(y,7),'maxRe=%.4g'%ev[0]))
            except Exception as E: res.append(str(E)[:40])
        print(T,U,e,*res,sep='\n   ',flush=True)
T,U=18,38; e=1e-8; f,J,_=ff(e)
for name,x in [('sans B libre (tout A+Y)',np.array([18.,0,38,0,0,0,0])),('A=17.999,B=.001',np.array([17.999,1e-3,38,0,0,0,0])),('A=9,B=9',np.array([9.,9,38,0,0,0,0])),('A=1,B=17',np.array([1.,17,38,0,0,0,0]))]:
    t=time.time(); s=solve_ivp(f,(0,3e7),x,method='Radau',jac=J,rtol=1e-8,atol=1e-14); z=s.y[:,-1]; print('ODE',name,'->',z.round(8),'residu lois',W@z-[T,U],'%.1fs'%(time.time()-t),flush=True)
