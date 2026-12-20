import kernel as K
from kernel import *
for line in (P/'SHA256.txt').read_text().splitlines():
 digest,name=line.split('  ');assert sha(P/name)==digest
for a in read('parity.csv'):
 n=int(a['N']);data=json.loads((P/f'inputs{n}.json').read_text())
 assert sha(P/f'geometry{n}.npz')==data['sha']
 tab=read(f'certified{n}.csv');segments=[]
 assert len(tab)==int(a['squares'])==len(set(t['id'] for t in tab))
 for t in tab:
  k,x,y=[int(t[key]) for key in ('level','ix','iy')]
  assert 0<=x<2**k and 0<=y<2**k
  ind=sum(((x>>u&1)+2*(y>>u&1))*4**u for u in range(k))
  segments.append((F(ind,4**k),F(ind+1,4**k)))
  h=R.pi()/2**k;v=R(float(t['sigma']))-rr(a['delta'])-R(float(t['error']))
  if int(t['rank']):
   den=R(float(t['denominator']));assert den>0
   z=R(data['B'])*h*h
   v-=h*R(float(t['ll']))+z+(h*R(float(t['cross']))+z)**2/den
  else:v-=h*R(data['L'])
  assert v>0 and float(t['margin'])>0
 last=0
 for l,r in sorted(segments):assert last==l;last=r
 assert last==1
 ns=[]
 for key in ['00','10','01','11']:
  q=json.loads((P/f'{n}_n{key}.json').read_text());ns.append(q['nminus'])
  assert ns[-1]==int(a['n'+key]) and q['min_congruence_dominance']>0
 assert len({i%2 for i in ns})==1 and sum(i//2 for i in ns)%2==1
 print(n,len(tab),ns,'PASS')
 if len(sys.argv)>1 and int(sys.argv[1])==n:
  args=model(n);K.coords=data['coordinates'];K.box=data['box'];K.disps={(2*i,2*j):(x,y) for i,j,x,y,*_ in data['edges']}
  if sys.argv[2]=='parity':
   for key in ['00','10','01','11']:
    v=K.one(n,args[1],args[3],np.load(P/f"geometry{n}.npz")["inversion"],list(map(int,key)));assert v['nminus']==int(a['n'+key]);print(v)
  else:
   T=tab if sys.argv[2]=='all' else [tab[int(sys.argv[2])]]
   for t in T:
    v=verify(args,[int(t[f]) for f in ['id','level','ix','iy']]);assert v['margin']>0;print(v,flush=True)

