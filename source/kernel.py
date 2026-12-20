import os,sys,time,hashlib,csv,json,math
from pathlib import Path
from fractions import Fraction as F
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
import numpy as np
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P/'lib'))
import flint
from flint import arb as R,acb as C,acb_mat as M
flint.ctx.prec=112
assert __debug__
D=P
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def read(f):return list(csv.DictReader(open(D/f)))
def save(f,x):
 p=P/f;t=p.with_suffix('.tmp');t.write_text(json.dumps(x,indent=1,allow_nan=False));t.replace(p)
def rr(x):
 a=F(x);return R(a.numerator)/a.denominator
def up(x):
 y=math.nextafter(float(x.upper()),math.inf)
 assert math.isfinite(y) and R(y)>x
 return y
def lo(x):return -up(-x)
def norminf(a):return max(up(sum(abs(a[i,j]) for j in range(a.ncols()))) for i in range(a.nrows()))
def mx(l):return R(max(map(up,l)))
def model(n,write=False):
 f=D/f'geometry{n}.npz'
 row=next(a for a in read('parity.csv') if int(a['N'])==n)
 eps=rr(row['epsilon']);target=rr(row['delta'])
 with np.load(f) as z:r=z['r'];inv=z['inversion'];cell=z['cell']
 assert len(r)==n and np.all(inv[inv]==np.arange(n)) and np.all(inv!=np.arange(n))
 assert cell[0,0]==cell[1,1] and cell[0,1]==cell[1,0]==0
 den=2*max(F(x).denominator for x in [*r.flat,cell[0,0]])
 L=int(F(cell[0,0])*den)
 a=[tuple(int(F(x)*den) for x in p) for p in r]
 b=[tuple((x-y)//2 for x,y in zip(p,a[inv[i]])) for i,p in enumerate(a)]
 assert all(x==-y for i,p in enumerate(b) for x,y in zip(p,b[inv[i]]))
 seq=[R(0) for _ in range(n)];aa=seq.copy();bb=seq.copy();cc=seq.copy();change=seq.copy()
 edges=[];log=[]
 def hop(x,y):
  r=R(x*x+y*y).sqrt()/den;cx=R(x)/den/r;sy=R(y)/den/r
  z=(-3*(r-1)/2).exp()
  if 400*(x*x+y*y)>441*den**2:z*= (1+((20*r-21)/6).cos_pi())/2
  return (z*2*sy*sy/3,z*sy/R(3).sqrt(),z*(4*cx**3-3*cx)/5)
 for i in range(n):
  for j in range(i+1,n):
   ds=[];labs=[]
   for pts in (a,b):
    x,y=[(v-u+L//2)%L-L//2 for u,v in zip(pts[i],pts[j])]
    s=400*(x*x+y*y);assert s and s not in (441*den**2,729*den**2)
    labs.append((s>441*den**2)+(s>729*den**2));ds.append((x,y))
   assert labs[0]==labs[1]
   if labs[0]==2:continue
   assert all(2*abs(v)<L for d in ds for v in d)
   assert all(a[j][k]-a[i][k]-ds[0][k]==b[j][k]-b[i][k]-ds[1][k] for k in (0,1))
   X,Y,Z=hop(x,y);fx=R(x)/L;fy=R(y)/L
   dx,dy,dz=[v-w for v,w in zip((X,Y,Z),hop(*ds[0]))]
   diff=abs(dx)+abs(dy)+abs(dz)
   v=abs(X)+(Y*Y+Z*Z).nonnegative_part().sqrt();s=abs(fx)+abs(fy)
   for k in (i,j):
    aa[k]+=v*s;bb[k]+=v*s*s/2;cc[k]+=v;change[k]+=diff
   edges.append((2*i,2*j,fx,fy,Z,X+Y,X-Y))
   if write:log.append([i,j,x,y,*[[lo(w),up(w)] for w in (X,Y,Z,fx,fy,v)]])
 out=dict(N=n,sha=sha(f),epsilon=row['epsilon'],delta=row['delta'],L=up(mx(aa)),B=up(mx(bb)),Dnorm=up(1+abs(eps)+mx(cc)),correction=up(mx(change)),bonds=len(edges))
 if write:save(f'inputs{n}.json',dict(out,denominator=den,box=L,coordinates=b,edge_fields='i j dx dy X Y Z fx fy norm',edges=log))
 return out,eps,target,edges
def mat(z):return M(*z.shape,z.ravel().tolist())
def adj(z):return z.conjugate().transpose()
def eye(n):
 a=M(n,n)
 for i in range(n):a[i,i]=1
 return a
def polar(w):
 r=R(norminf(adj(w)*w-eye(w.ncols())))
 assert r<1
 return r/(1+(1-r).sqrt())
def op(w):
 # Hermitian Gram bounded in a numerically proposed basis
 g=adj(w)*w;k=g.nrows()
 _,q=np.linalg.eigh(np.array(g.tolist(),complex));q=mat(q)
 e=R(norminf(adj(q)*q-eye(k)));assert e<1
 return (R(norminf(adj(q)*g*q))/(1-e)).sqrt()
def verify(model,cell):
 start=time.time();cfg,eps,t,edges=model
 idx,k,i,j=cell;h=R.pi()/2**k
 m=2*cfg['N'];A=M(m,m);E=[M(m,m),M(m,m)];mid=np.zeros((m,m),complex)
 for p in range(m):
  A[p,p]=eps;mid[p,p]=float(eps);A[p,p^1]=1;mid[p,p^1]=1
 for p,q,x,y,z,b,c in edges:
  sn,cs=((x*(2*i+1)+y*(2*j+1))/2**k).sin_cos_pi()
  ph=C(cs,sn)
  for u,v,phase,sg,b1,c1 in [(p,q,ph,1,b,c),(q,p,ph.conjugate(),-1,c,b)]:
   for l,r,w in [(u,v,z*sg),(u+1,v+1,z*sg),(u,v+1,b1),(u+1,v,c1)]:
    d=phase*w;A[l,r]=d;mid[l,r]=complex(d)
    E[0][l,r]=d*1j*x*sg;E[1][l,r]=d*1j*y*sg
 U,S,Vh=np.linalg.svd(mid);V=Vh.conj().T
 assert np.all(S[:-1]>=S[1:]) and S[-1]>0
 W=mat(U);Q=mat(V);eu=polar(W);ev=polar(Q)
 # ||R||_2 <= sqrt(m)||R||_inf
 T=A*Q
 for l in range(m):
  s=R(float(S[l]))
  for r in range(m):T[r,l]-=W[r,l]*s
 res=R(m).sqrt()*R(norminf(T))
 err=res+R(cfg['Dnorm'])*ev+R(float(S[0]))*eu
 del W,Q,T,A
 g=R(float(S[-1]));L=R(cfg['L']);B=R(cfg['B']);rem=B*h*h
 best=lo(g-t-err-L*h);detail=None
 for rank in [16,8,4,2,1]:
  high=R(float(S[-rank-1]))-t-L*h-err
  if high<=0:continue
  a=mat(U[:,-rank:]);b=mat(V[:,-rank:]);ll=R(0);cross=R(0)
  for e in E:
   eb=e*b;ea=adj(e)*a;proj=adj(a)*eb
   ll+=op(proj)
   cross+=mx([op(eb-a*proj),op(ea-b*adj(proj))])
  eta=eu+ev
  ll+=2*L*eta*(2+eta)
  cross+=2*L*eta*(1+(2+eta)*(1+eta))
  val=lo(g-t-err-rem-h*ll-(h*cross+rem)**2/high)
  if val>best:best=val;detail=[rank,lo(high),up(ll),up(cross)]
  if best>1e-10:break
 return dict(cell=cell,sigma=float(S[-1]),eu=up(eu),ev=up(ev),res=up(res),err=up(err),schur=detail,margin=best,seconds=time.time()-start)
A=flint.arb_mat
def one(n,eps,edges,inv,xy):
 # parity in chiral basis has off-diagonal permutation J. Odd restriction = -D J.
 m=2*n
 def J(i):return 2*int(inv[i//2])+1-i%2
 assert all(J(J(i))==i for i in range(m))
 H=A(m,m)
 for i in range(m):H[i,J(i)]=-eps;H[i,J(i^1)]=-1
 for p,q,x,y,z,b,c in edges:
  w=[]
  for k,v in enumerate([x,y]):
   delta=v-(R(coords[q//2][k]-coords[p//2][k])/box)
   t=round(float(delta));assert delta.contains(t) and abs(delta-t)<rr('1e-20')
   assert t*box==disps[p,q][k]-coords[q//2][k]+coords[p//2][k]
   w.append(t)
  factor=-((-1)**((w[0]*xy[0]+w[1]*xy[1])%2))
  for i,j,s,r,t in [(p,q,z,b,c),(q,p,-z,c,b)]:
   for ii,jj,val in [(i,j,s),(i+1,j+1,s),(i,j+1,r),(i+1,j,t)]:H[ii,J(jj)]=factor*val
 assert H.overlaps(H.transpose())
 _,q=np.linalg.eigh(np.array(H.tolist(),float))
 Q=A(m,m,q.ravel().tolist())
 G=Q.transpose()*(H*Q)
 gaps=[];count=0
 for i in range(m):
  d=G[i,i];r=sum(abs(G[i,j]) for j in range(m) if i!=j)
  gap=lo(abs(d)-r);assert gap>0
  gaps.append(gap);count+=int(d<0)
 return dict(nminus=count,min_congruence_dominance=min(gaps),twist=xy)
