"""Runs the simple (REML) analysis on the same varied mock universes used to test universe_transformer.py.
Usage: python simple_fit_comparison.py /path/to/RARinterpret/data N_MOCKS
Needs hidden_state_forecast.py, hidden_state_recovery.py and universe_transformer.py in the same folder."""
import sys,subprocess,pickle,os,numpy as np
D,N=sys.argv[1],int(sys.argv[2])
if len(sys.argv)==4:                                        # child process: draw mocks with JAX, then exit
    src=open('universe_transformer.py').read().replace("return jnp.concatenate([5*av(y-rar),jnp.sqrt(av(sig**2))*10,static],1),s,f","return y,s,f")
    sys.argv=['x',D,'attention','1','1']; ns={'__name__':'u'}; exec(compile(src,'u','exec'),ns); import jax
    Y={nm:np.array(jax.vmap(lambda k:ns['universe'](k,fa,s)[0])(jax.random.split(jax.random.PRNGKey(900),N)))
       for nm,fa,s in(('law',0,0.),('slaved',2,0.),('halo s=0.5',3,.5),('halo s=1',3,1.))}
    pickle.dump((Y,ns['J']),open('mocks.pkl','wb')); sys.exit()
if not os.path.exists('mocks.pkl'): subprocess.run([sys.executable,__file__,D,str(N),'draw'],check=True)
import hidden_state_recovery as r
from hidden_state_forecast import *
from multiprocessing import Pool
Z,J=pickle.load(open('mocks.pkl','rb')); n=[int(m.sum()) for _,m in J]
r.gs[:]=[dict(t,**{k:t[k][j[:c]] for k in('R','eV','Vg','Vd','Vb')}) for t,(j,_),c in zip(r.gs,J,n)]
r.BB[:]=[r.basis(t,np.log10(gbcat(t)/A0)) for t in r.gs]; r.CC[:]=[np.array(comps(t,'law')[0]+[comps(t,'law')[1]]) for t in r.gs]
def job(a): k,i=a; return np.sqrt(r.fit([Z[k][i][g][:n[g]].astype(float) for g in range(len(n))],1)[5])
if __name__=='__main__':
    res={}
    with Pool() as p:
        for k in Z:
            res[k]=np.array(p.map(job,[(k,i) for i in range(len(Z[k]))])); print(k,'s estimate %.2f (%.2f-%.2f)'%tuple(np.quantile(res[k],[.5,.16,.84])),flush=True)
    c=np.quantile(res['slaved'],.95); print('5%% false alarms on slaved: detects s=1 %.2f, s=0.5 %.2f'%(np.mean(res['halo s=1']>c),np.mean(res['halo s=0.5']>c)))
