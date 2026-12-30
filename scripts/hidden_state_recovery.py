"""Blind-recovery test for hidden_state_forecast.py.
Draw non-linear mock catalogues from each universe, then run ONE analysis that is not told which it is:
flexible mean from visible quantities + error covariances + lam * halo-shaped covariance (REML)."""
import sys, numpy as np
from scipy.optimize import minimize
from hidden_state_forecast import *
from multiprocessing import Pool
gs=load(); LG=[np.log10(gbcat(t)/A0) for t in gs]
def efe(t,q,e):
    di,dD,ld,lb,lg=q[:5]; f=max(1+dD*t['eD']/t['D'],.3)
    inc=np.radians(np.clip(t['i']+di*t['ei'],12,90)); s=np.sin(inc)/np.sin(np.radians(t['i']))
    gb=(np.sign(t['Vg'])*t['Vg']**2*10**(.04*lg)+.5*10**(.1*ld)*t['Vd']**2+.7*10**(.1*lb)*t['Vb']**2)/t['R']
    z=np.maximum(gb,1e-3*A0)/A0; A=e*(1+e/2)/(1+e); B=1+e
    return np.log10(z*A0*(.5-A/z+np.sqrt((.5-A/z)**2+B/z))*s*s*f)
def draw(t,u,r,big):
    q=r.normal(size=7)
    if big: q[:5]*=big                                      # errors larger than the catalogue says
    m=efe(t,q,10**r.normal(-1.5,.4)) if u=='law+field' else model(t,u,q)
    L=np.linalg.cholesky(wig(t)+1e-8*np.eye(len(m)))
    return m+L@r.normal(size=len(m))+noise(t,'law' if u=='law+field' else u)*r.normal(size=len(m))
kn=np.quantile(np.concatenate(LG),[.05,.25,.5,.75,.95])
def basis(t,x):
    o=np.ones_like(x); a=np.log10(t['L']/1e10); b=np.log10(t['Reff']/3); c=np.log10(np.maximum(t['R'],.05)/max(t['Rd'],.2))
    d=np.log10(max(t['MHI'],1e6)/1e9)
    B=[o,x]+[np.maximum(x-k,0)**2 for k in kn]+[a*o,a*a,b*o,c,c*c,d*o,a*x,b*x,c*x,a*c,b*c,d*x]
    return np.array([np.broadcast_to(z,x.shape) for z in B]).T
BB=[basis(t,x) for t,x in zip(gs,LG)]
CC=[]
for t in gs:
    P,H=comps(t,'law'); CC.append(np.array(P+[H]))
W=[np.linalg.norm(1) for _ in gs]
def fit(y,rep):
    idx=np.tile(np.arange(len(gs)),rep)
    def nll(p):
        v=np.exp(p); XtX=0;Xty=0;yy=0;ld=0
        for j,i in enumerate(idx):
            S=np.tensordot(v,CC[i],1)+1e-7*np.eye(CC[i].shape[1]); 
            try: L=np.linalg.cholesky(S)
            except np.linalg.LinAlgError: return 1e9
            Z=np.linalg.solve(L,np.c_[BB[i],y[j]]); XtX=XtX+Z[:,:-1].T@Z[:,:-1]; Xty=Xty+Z[:,:-1].T@Z[:,-1]; yy+=Z[:,-1]@Z[:,-1]; ld+=2*np.log(np.diag(L)).sum()
        A=XtX+1e-6*np.eye(len(Xty)); b=np.linalg.solve(A,Xty)
        return .5*(ld+yy-Xty@b+np.linalg.slogdet(A)[1])+np.sum((p[:5]/(2*.3))**2)/2   # error sizes known to ~30%
    best=min((minimize(nll,[0,0,0,0,0,s],method='L-BFGS-B',bounds=[(-2,2)]*5+[(-7,3)],options=dict(maxiter=60)) for s in(-3,0)),key=lambda r:r.fun)
    return np.exp(best.x)
def job(a):
    u,seed,rep,big=a; r=np.random.default_rng(seed)
    return fit([draw(t,u,r,big) for _ in range(rep) for t in gs],rep)
if __name__=='__main__':
    n=int(sys.argv[2])
    with Pool(2) as p:
        for rep,big in((1,None),(1,1.5),(3,None)):
            print(f'\nN = {rep*len(gs)} galaxies, inclination/distance/M-L errors x{big or 1}, {n} mocks each')
            for u in('law','law+field','slaved','halo','cored'):
                x=np.array(p.map(job,[(u,100+s,rep,big) for s in range(n)])); l=x[:,5]
                print(f'  {u:10s} lam median {np.median(l):.2f}  16-84% {np.quantile(l,.16):.2f}-{np.quantile(l,.84):.2f}   >0.5: {np.mean(l>.5):.2f}',flush=True)
