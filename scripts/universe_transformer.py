"""One training example = one whole mock universe (131 galaxies on SPARC visible matter).
The network must learn that universe's law from the galaxies themselves, then report how much
per-galaxy halo scatter is left: s = 0 none, s = 1 LCDM-size.
Compares attention between galaxies with plain pooling (no attention), same training budget."""
import sys,time,functools,numpy as np
D=sys.argv[1]; MODE=sys.argv[2]; TMAX=float(sys.argv[3]); 
import hidden_state_forecast as F
import jax,jax.numpy as jnp,optax
gs=F.load(); K=24; NG=len(gs); NB=8
def sub(t):
    i=np.unique(np.linspace(0,len(t['R'])-1,K).round().astype(int)); m=np.zeros(K); m[:len(i)]=1; j=np.r_[i,np.full(K-len(i),i[-1])]; return j,m
J=[sub(t) for t in gs]; P=lambda k:np.array([t[k][j] for t,(j,_) in zip(gs,J)]); S=lambda k:np.array([t[k] for t in gs])[:,None]
R,eV,Vg,Vd,Vb=map(P,('R','eV','Vg','Vd','Vb')); mask=np.array([m for _,m in J])
Di,eD,inc,ei,L,Reff,Rd,MHI=map(S,('D','eD','i','ei','L','Reff','Rd','MHI')); Rd=np.maximum(Rd,.2)
W=[]
for t,(j,_) in zip(gs,J):
    d=np.subtract.outer(t['R'][j],t['R'][j])/max(t['Rd'],.3); W.append(np.linalg.cholesky(np.exp(-.5*d*d)+1e-4*np.eye(K)))
W=np.array(W,dtype=np.float32)
A0=F.A0; G=F.G; LM,LS=F.LM,F.LS; SM=np.array([F.sigMh(l) for l in LS])
gbc=np.maximum((np.sign(Vg)*Vg**2+.5*Vd**2+.7*Vb**2)/R,1e-3*A0); rar=np.log10(gbc/(1-np.exp(-np.sqrt(gbc/A0))))
binid=np.array([np.minimum((np.arange(K)*NB/max(m.sum(),1)).astype(int),NB-1) for m in mask]); 
OH=(np.eye(NB)[binid]*mask[...,None]).astype(np.float32)     # NG,K,NB
cnt=OH.sum(1); bavg=lambda x:np.einsum('gkb,gk->gb',OH,x)/np.maximum(cnt,1)
static=np.concatenate([bavg(np.log10(gbc/A0)),bavg(np.log10(R/Rd)),(cnt>0),np.log10(L/1e10),np.log10(Reff/3),np.log10(MHI/1e9),np.log10(Rd/3),
   eD/Di*5,2*ei*np.pi/180/np.tan(np.radians(inc))*10,(Vb**2).sum(1,keepdims=True)/(Vd**2+Vb**2+1).sum(1,keepdims=True)],1).astype(np.float32)
O=dict(size=0.,err=1.,wig=1.)      # stress tests: changes never seen in training
RES=np.log10(Reff)-np.polyval(np.polyfit(np.log10(L)[:,0],np.log10(Reff)[:,0],1),np.log10(L))
FAM=('law','law+field','slaved','halo')
def universe(key,fam=None,s=None):
    k=jax.random.split(key,8); n=jax.random.normal(k[0],(24,)); u=jax.random.uniform(k[1],(6,))
    f=jnp.searchsorted(jnp.array([.2,.32,.55]),u[0]) if fam is None else fam
    s=jnp.where(f==3,u[1]*1.5 if s is None else s,0.)
    e=jnp.exp(.3*n[:6])*jnp.r_[O['err'],O['err'],O['err'],O['wig'],1.,1.]; q=jax.random.normal(k[2],(7,NG,1))*jnp.r_[e[0],e[1],e[2],e[2],e[2],1,1][:,None,None]
    fd=jnp.maximum(1+q[1]*eD/Di,.3); si=jnp.sin(jnp.radians(jnp.clip(inc+q[0]*ei,12,90)))/jnp.sin(jnp.radians(inc)); mlg=.05*n[6]
    gb=jnp.maximum((jnp.sign(Vg)*Vg**2*10**(.04*q[4])+.5*10**(mlg+.1*q[2])*Vd**2+.7*10**(mlg+.1*q[3])*Vb**2)/R,1e-3*A0)
    z=gb/(A0*10**(.08*n[7])); p=.7+1.3*u[2]; g1=gb*(1-jnp.exp(-z**(p/2)))**(-1/p)                    # varied law
    ex=10**(-1.5+.3*n[8]+.4*jax.random.normal(k[3],(NG,1))); A=ex*(1+ex/2)/(1+ex); g2=gb*(.5-A/z+jnp.sqrt((.5-A/z)**2+(1+ex)/z))
    ls=jnp.log10(.5*L*fd*fd)+mlg+.1*q[2]; l2=ls+.08*n[9]*(ls-10); lm=jnp.interp(l2,LS,LM)+.15*n[10]+O['size']*RES     # varied halo recipe
    lm=lm+s*q[5]*jnp.interp(l2,LS,SM)*jnp.exp(.2*n[11]); c=10**(.905+.1*n[12]+(-.101+.03*n[13])*(lm-12.155)+s*.11*q[6]*jnp.exp(.2*n[14]))
    M=10**lm; rr=R*fd; r200=(G*M/.49)**(1/3.); x=rr*c/r200; nf=lambda x:jnp.log1p(x)-x/(1+x)
    gh=G*M*nf(x)/nf(c)/rr**2; kap=10**(-.3+.9*u[4]); gh=jnp.where(u[3]<.5,gh,gh*jnp.tanh(rr/(kap*Reff*fd)))
    g=jnp.where(f==0,g1,jnp.where(f==1,g2,gb+gh)); m=jnp.log10(g*si*si*fd)
    sig=2/2.302585*jnp.hypot(eV,1.)/jnp.sqrt(10**m*R)
    y=m+.03*e[3]*jnp.einsum('gij,gj->gi',W,jax.random.normal(k[4],(NG,K)))+e[4]*sig*jax.random.normal(k[5],(NG,K))
    av=lambda a:jnp.einsum('gkb,gk->gb',OH,a)/jnp.maximum(cnt,1)
    return jnp.concatenate([5*av(y-rar),jnp.sqrt(av(sig**2))*10,static],1),s,f
D0=NB*2+static.shape[1]; H=64
def init(key):
    ks=iter(jax.random.split(key,60)); d=lambda a,b,g=1.:(jax.random.normal(next(ks),(a,b))*g/np.sqrt(a),jnp.zeros(b))
    return dict(e1=d(D0,128),e2=d(128,H),bl=[dict(q=d(H,H),k=d(H,H),v=d(H,H),o=d(H,H,.1),m1=d(H,128),m2=d(128,H,.1)) for _ in range(3)],p1=d(2*H,64),p2=d(64,2,.1))
ap=lambda w,x:x@w[0]+w[1]; ln=lambda x:(x-x.mean(-1,keepdims=True))/(x.std(-1,keepdims=True)+1e-5)
def net(p,x):
    h=ap(p['e2'],jax.nn.gelu(ap(p['e1'],x)))
    for b in p['bl']:
        z=ln(h)
        if MODE=='attention':
            sp=lambda a:a.reshape(NG,4,H//4).transpose(1,0,2); q,k,v=(sp(ap(b[c],z)) for c in'qkv')
            a=jax.nn.softmax(q@k.transpose(0,2,1)/np.sqrt(H/4),-1)@v; h=h+ap(b['o'],a.transpose(1,0,2).reshape(NG,H))
        else: h=h+ap(b['o'],jax.nn.gelu(ap(b['q'],z)+ap(b['k'],z)*ap(b['v'],z)))                      # same size, no mixing
        h=h+ap(b['m2'],jax.nn.gelu(ap(b['m1'],ln(h))))
    h=ln(h); return ap(p['p2'],jax.nn.gelu(ap(p['p1'],jnp.r_[h.mean(0),h.std(0)])))
def loss(p,key,B):
    x,s,_=jax.vmap(universe)(jax.random.split(key,B)); o=jax.vmap(net,(None,0))(p,x); ls=jnp.clip(o[:,1],-4,2)
    return jnp.mean(.5*((s-o[:,0]-.4)/jnp.exp(ls))**2+ls)
if __name__=='__main__':
    p=init(jax.random.PRNGKey(0)); B=32; N0=int(sys.argv[4]); opt=optax.chain(optax.clip_by_global_norm(1.),optax.adamw(optax.warmup_cosine_decay_schedule(1e-5,1.5e-3,300,N0,1e-5))); st=opt.init(p)
    @jax.jit
    def step(p,st,key):
        l,g=jax.value_and_grad(loss)(p,key,B); u,st=opt.update(g,st,p); return optax.apply_updates(p,u),st,l
    t=time.time(); key=jax.random.PRNGKey(1); ll=[]
    for i in range(N0):
        p,st,l=step(p,st,jax.random.fold_in(key,i)); ll.append(float(l))
        if i%1000==0 or i==N0-1: print(MODE,i,round(time.time()-t),'s loss',round(np.mean(ll[-300:]),3),flush=True)
        if time.time()-t>TMAX: print('time cap at',i); break
    np.save(f'params_{MODE}.npy',np.array(jax.tree_util.tree_leaves(p),dtype=object),allow_pickle=True)
    f=jax.jit(lambda k,fam,s:(lambda o:(o[:,0]+.4,jnp.exp(jnp.clip(o[:,1],-4,2))))(jax.vmap(net,(None,0))(p,jax.vmap(lambda q:universe(q,fam,s)[0])(k))))
    res={}
    for nm,fa,s in(('law',0,0.),('law+field',1,0.),('slaved',2,0.),('halo s=0.5',3,.5),('halo s=1',3,1.)):
        m=np.concatenate([np.array(f(jax.random.split(jax.random.PRNGKey(900+j),50),fa,s)[0]) for j in range(8)]); res[nm]=m
        print(f'{MODE:10s} {nm:11s} estimate {np.median(m):.2f}  16-84% {np.quantile(m,.16):.2f}-{np.quantile(m,.84):.2f}')
    for nul in('law','law+field','slaved'):
        c=np.quantile(res[nul],.95); print(f'{MODE:10s} 5% false alarms on {nul}: detects s=1 in {np.mean(res["halo s=1"]>c):.2f}, s=0.5 in {np.mean(res["halo s=0.5"]>c):.2f}')
    c=np.quantile(res['slaved'],.95)
    for nm,o,cases in(('halo mass also set by galaxy size',dict(size=.5),((2,0.),(3,1.))),('catalogue errors 1.5x too small',dict(err=1.5),((0,0.),(2,0.),(3,1.))),('non-circular motions doubled',dict(wig=2.),((0,0.),(2,0.),(3,1.)))):
        O.update(size=0.,err=1.,wig=1.); O.update(o)
        f2=jax.jit(lambda k,fam,s:jax.vmap(net,(None,0))(p,jax.vmap(lambda q:universe(q,fam,s)[0])(k))[:,0]+.4)
        for fa,s in cases:
            m=np.concatenate([np.array(f2(jax.random.split(jax.random.PRNGKey(700+j),50),fa,s)) for j in range(6)])
            print(f'STRESS {nm}: {FAM[fa]} s={s:.0f} estimate {np.median(m):.2f} ({np.quantile(m,.16):.2f}-{np.quantile(m,.84):.2f}), above threshold {np.mean(m>c):.2f}')
