import numpy as np,shapely as sh,json,csv
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from pathlib import Path
from shapely import box,Polygon,Point,LineString
def solve(rev,h):
 d=json.loads(Path(f'gnd{rev}.json').read_text())
 layers=[0,6,2]; z=[0,1.34,1.565]; t=[.035,.0152,.035]
 shapes=[[Polygon(o).buffer(0) for o in d['zones'][str(l)]] for l in layers]
 pads={};holes=[]
 for name,l,(x,y),(w,a),(dr,dr2) in d['pads']:
  pads[name]=x,y
  for j in (range(3) if dr else [layers.index(l)]):shapes[j].append(box(x-w/2,y-a/2,x+w/2,y+a/2))
  if dr:holes.append((x,y,dr))
 for l,p,q,w in d['tracks']:shapes[layers.index(l)].append(LineString([p,q]).buffer(w/2))
 for x,y in d['vias']:
  holes.append((x,y,.3))
  for v in shapes:v.append(Point(x,y).buffer(.275))
 x=np.arange(83,117,h);y=np.arange(49.5,115.51,h)
 def ij(p):return int(round((p[1]-49.5)/h)),int(round((p[0]-83)/h))
 def raster(v):
  u=sh.union_all(v);sh.prepare(u);return sh.intersects_xy(u,x[None,:],y[:,None])
 cover=np.array([raster(v) for v in shapes])
 ids=np.full(cover.shape,-1,int);n=cover.sum();ids[cover]=np.arange(n)
 rows=[];cols=[];gs=[];rho=1.724e-5
 def edge(a,b,g):
  ok=(a>=0)&(b>=0);rows.extend(a[ok]);cols.extend(b[ok]);gs.extend(np.broadcast_to(g,a.shape)[ok])
 for j,m in enumerate(ids):
  edge(m[1:],m[:-1],t[j]/rho);edge(m[:,1:],m[:,:-1],t[j]/rho)
 for x0,y0,diam in holes:
  r,c=ij([x0,y0]);v=ids[:,r,c];assert min(v)>=0
  edge(v[:-1],v[1:],np.pi*diam*.020/(rho*np.diff(z)))
 g=sp.coo_matrix((gs,(rows,cols)),shape=(n,n)).tocsc();g=g+g.T
 A=sp.diags(np.asarray(g.sum(axis=1)).ravel()+1e-9,format='csc')-g
 def pin(name):
  r,c=ij(pads[name]);v=ids[2,r,c];assert v>=0;return v
 tests=[('USB','U2.2','J1.A1',.259),('Bateria','U1.5','J2.2',.030),('Pantalla','J4.4','J2.2',.100),('Boost','U4.2','C7.2',.100),('Sensor','U5.4','U1.5',.002),('LDO','U3.2','J2.2',.135)]
 A[pin('J2.2'),pin('J2.2')]+=1000
 B=np.zeros((n,len(tests)))
 for i,(_,a,b,_) in enumerate(tests):B[pin(a),i]=1;B[pin(b),i]=-1
 print(rev,h,n,flush=True)
 V=splu(A,permc_spec='MMD_AT_PLUS_A').solve(B)
 for i,(name,a,b,current) in enumerate(tests):
  r=(V[pin(a),i]-V[pin(b),i])*1000
  yield [rev,h,name,a,b,current,round(r,5),round(r*current*1000,3)]
with open('masa.csv','w') as f:
 w=csv.writer(f);w.writerow('Revision,Paso_mm,Prueba,Desde,Hasta,A,mOhm,uV'.split(','))
 for h in [.20,.125]:
  for rev in [0,12]:
   w.writerows(solve(rev,h));f.flush()
