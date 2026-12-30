"""Toy forecast: can rotation curves tell "a law" from "a thing with its own history"?

Mock galaxies are built on the VISIBLE matter, radii and quoted errors of SPARC.
The measured velocities are never read into the analysis (blind).

Universes
  law     g_obs is a fixed function of visible matter (the RAR / MOND-like form)
  halo    NFW halo; mass and concentration scatter independently at fixed stellar mass
  cored   as halo, with an inner core tied to stellar size
  slaved  halo fully fixed by stellar mass (matter, but no independent history)

Residual covariance of one galaxy's log10(g_obs), given its visible matter:
  Sigma = noise + inclination + distance + M/L + gas + local wiggles + lam * halo scatter
lam = 0: nothing hidden.  lam = 1: halo scatter of the assumed LCDM size.
Usage: python hidden_state_forecast.py /path/to/RARinterpret/data
"""
import sys, numpy as np
from scipy.optimize import minimize
D=sys.argv[1]; G=4.30091e-6; KMS2=3.0857e16/1e3            # kpc km^2/s^2/Msun
A0=1.2e-10*3.0857e19/1e6                                    # km^2/s^2/kpc
rng=np.random.default_rng(7); ln10=np.log(10)
def load():
    T={}
    for l in open(D+'/SPARC_Lelli2016c.txt').read().split('\n')[98:]:
        p=l.split()
        if len(p)<18: continue
        T[p[0]]=dict(D=float(p[2]),eD=float(p[3]),i=float(p[5]),ei=float(p[6]),L=float(p[7])*1e9,
                     Reff=float(p[9]),Rd=float(p[11]),MHI=float(p[13])*1e9,Q=int(p[17]))
    R={}
    for l in open(D+'/MassModels_Lelli2016c.txt').read().split('\n')[25:]:
        p=l.split()
        if len(p)<10: continue
        R.setdefault(p[0],[]).append([float(p[2]),float(p[4]),float(p[5]),float(p[6]),float(p[7])]) # skips Vobs
    out=[]
    for n,r in R.items():
        if n not in T: continue
        t=T[n]; r=np.array(r)
        if t['Q']>2 or t['i']<30 or len(r)<8: continue
        t=dict(t,name=n,R=r[:,0],eV=r[:,1],Vg=r[:,2],Vd=r[:,3],Vb=r[:,4]); out.append(t)
    return out
# --- physics
def moster(lm):                                             # log Mhalo -> log Mstar
    M=10**(lm-11.59); return lm+np.log10(2*.0351)-np.log10(M**-1.376+M**.608)
LM=np.linspace(9.5,15,2000); LS=moster(LM)
def inv(ls): return np.interp(ls,LS,LM)
def sigMh(ls,sig=.15):
    m=inv(ls); s=(moster(m+.05)-moster(m-.05))/.1; return min(sig/s,.25)
def ghalo(R,lm,dlc,core=None):
    M=10**lm; c=10**(.905-.101*(lm-12+np.log10(.7))+dlc); r200=(G*M/(100*.07**2))**(1/3.)
    x=R*c/r200; m=np.log(1+x)-x/(1+x); mc=np.log(1+c)-c/(1+c); g=G*M*m/mc/R**2
    return g if core is None else g*np.tanh(R/core)
def model(t,u,q):
    """noise-free log10 g_obs as catalogued. q: di,dD,dMLd,dMLb,dgas,dMh,dc"""
    di,dD,ld,lb,lg,dm,dc=q; f=max(1+dD*t['eD']/t['D'],.3)
    inc=np.radians(np.clip(t['i']+di*t['ei'],12,90)); s=np.sin(inc)/np.sin(np.radians(t['i']))
    gb=(np.sign(t['Vg'])*t['Vg']**2*10**(.04*lg)+.5*10**(.1*ld)*t['Vd']**2+.7*10**(.1*lb)*t['Vb']**2)/t['R']
    gb=np.maximum(gb,1e-3*A0)                               # g_bar does not depend on distance
    if u=='law': g=gb/(1-np.exp(-np.sqrt(gb/A0)))
    else:
        ls=np.log10(.5*10**(.1*ld)*t['L']*f*f); sm=sigMh(ls)
        k=0. if u=='slaved' else 1.
        g=gb+ghalo(t['R']*f,inv(ls)+k*dm*sm,k*dc*.11,2*t['Reff']*f if u=='cored' else None)
    return np.log10(g*s*s*f)                                # V^2/R with catalogue D and i
def gbcat(t): return np.maximum((np.sign(t['Vg'])*t['Vg']**2+.5*t['Vd']**2+.7*t['Vb']**2)/t['R'],1e-3*A0)
def jac(t,u,h=.5):
    J=[]
    for k in range(7):
        a=np.zeros(7);a[k]=h; J.append((model(t,u,a)-model(t,u,-a))/(2*h))
    return np.array(J)
def noise(t,u):
    V=np.sqrt(10**model(t,u,np.zeros(7))*t['R']); return 2/ln10*np.hypot(t['eV'],1.)/V
def wig(t):                                                 # bars, warps, streaming: 0.03 dex over 1 disc scale
    d=np.subtract.outer(t['R'],t['R'])/max(t['Rd'],.3); return .03**2*np.exp(-.5*d*d)
def comps(t,u,uh='halo'):
    J=jac(t,u); H=jac(t,uh)
    P=[np.diag(noise(t,u)**2),np.outer(J[0],J[0]),np.outer(J[1],J[1]),
       sum(np.outer(J[k],J[k]) for k in(2,3,4)),wig(t)]
    return P,np.outer(H[5],H[5])+np.outer(H[6],H[6])
def bits(S,n):                                              # I(inner;outer | visible)
    f=lambda M:np.linalg.slogdet(M)[1]
    return .5*(f(S[:n,:n])+f(S[n:,n:])-f(S))/np.log(2)
def fisher(gs,u,lam,uh='halo'):
    F=np.zeros((6,6))
    for t in gs:
        P,H=comps(t,u,uh); C=P+[H]; S=sum(P)+lam*H+1e-8*np.eye(len(H)); X=[np.linalg.solve(S,c) for c in C]
        F+=np.array([[.5*np.sum(a*b.T) for b in X] for a in X])
    return F
if __name__=='__main__':
    gs=load(); print('galaxies',len(gs),'points',sum(len(t['R']) for t in gs))
    print('\nInner-to-outer information per galaxy, median bits (idealised observer)')
    for u in('law','slaved','halo','cored'):
        b0=[];b1=[]
        for t in gs:
            P,H=comps(t,u if u!='law' else 'law','cored' if u=='cored' else 'halo'); n=len(H)//2; e=1e-8*np.eye(len(H))
            b0.append(bits(sum(P)+e,n)); b1.append(bits(sum(P)+(H if u in('halo','cored') else 0)+e,n))
        print(f'  {u:7s} measurement errors only {np.median(b0):.2f}   total {np.median(b1):.2f}')
    print('\nError on lam (0 = law, 1 = LCDM-size halo scatter)')
    for lam,u in((0,'law'),(1,'halo')):
        F=fisher(gs,u,lam); 
        known=F[5,5]**-.5; free=np.linalg.inv(F)[5,5]**.5
        pr=np.diag([1/.3**2]*4+[1/1.**2,0]); part=np.linalg.inv(F+pr)[5,5]**.5
        for N,l in((len(gs),'SPARC'),(423,'423'),(4000,'4000')):
            k=(len(gs)/N)**.5
            print(f'  truth lam={lam} N={N:5d}: errors known {known*k:.3f} | error sizes known to 30% {part if N==len(gs) else np.linalg.inv(F/k**2+pr)[5,5]**.5:.3f} | sizes free {free*k:.3f}')
