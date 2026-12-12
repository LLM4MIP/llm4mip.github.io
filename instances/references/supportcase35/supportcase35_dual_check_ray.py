"""Standalone exact literal-MPS proof of an unbounded feasible ray. No solver needed."""
import argparse,gzip,pathlib,hashlib,json,time,os
from fractions import Fraction
F=Fraction
p=argparse.ArgumentParser();p.add_argument('model');p.add_argument('out');a=p.parse_args();out=pathlib.Path(a.out);out.mkdir(parents=True,exist_ok=True);compressed=pathlib.Path(a.model).read_bytes();raw=gzip.decompress(compressed)if str(a.model).endswith('.gz')else compressed
rowtype={};coef={};rhs={};rng={};bounds={};types={};objrow=None;section=None;sense='MIN';intmode=False;sets={};seen_sections=[]
allowed={'NAME','ROWS','COLUMNS','RHS','RANGES','BOUNDS','ENDATA','OBJSENSE','OBJNAME'}
for line in raw.decode('ascii').splitlines():
 if not line.strip()or line.startswith('*'):continue
 w=line.split()
 if not line[0].isspace():
  section=w[0];assert section in allowed,('unsupported extra section',section);seen_sections.append(section)
  if section=='OBJSENSE'and len(w)>1:sense=w[1].upper()
  elif section=='OBJNAME'and len(w)>1:objrow=w[1]
  continue
 if section=='OBJSENSE':sense=w[0].upper();continue
 if section=='OBJNAME':objrow=w[0];continue
 if section=='ROWS':
  assert w[0]in['N','E','L','G']and w[1]not in rowtype;rowtype[w[1]]=w[0]
  if w[0]=='N':assert objrow is None or objrow==w[1];objrow=w[1]
 elif section=='COLUMNS':
  if len(w)>1 and w[1].strip("'")=='MARKER':assert w[2].strip("'")in['INTORG','INTEND'];intmode=w[2].strip("'")=='INTORG';continue
  n=w[0]
  if n not in coef:coef[n]={};bounds[n]=[F(0),None];types[n]='I'if intmode else'C'
  assert len(w)in[3,5]
  for j in range(1,len(w),2):assert w[j]in rowtype;coef[n][w[j]]=coef[n].get(w[j],F(0))+F(w[j+1])
 elif section in['RHS','RANGES']:
  if section not in sets:sets[section]=w[0]
  assert sets[section]==w[0],'multiple sets require explicit selection';dest=rhs if section=='RHS'else rng
  for j in range(1,len(w),2):assert w[j]in rowtype and w[j]not in dest;dest[w[j]]=F(w[j+1])
 elif section=='BOUNDS':
  kind,bset,n=w[:3];assert n in coef
  if section not in sets:sets[section]=bset
  assert sets[section]==bset;value=F(w[3])if len(w)>3 else None
  if kind=='LO':bounds[n][0]=value
  elif kind=='UP':bounds[n][1]=value
  elif kind=='FX':bounds[n]=[value,value]
  elif kind=='FR':bounds[n]=[None,None]
  elif kind=='MI':bounds[n][0]=None
  elif kind=='PL':bounds[n][1]=None
  elif kind=='BV':bounds[n]=[F(0),F(1)];types[n]='B'
  elif kind=='LI':bounds[n][0]=value;types[n]='I'
  elif kind=='UI':bounds[n][1]=value;types[n]='I'
  else:raise ValueError('unsupported bound '+kind)
 elif section not in['NAME','ENDATA']:raise ValueError(section)
assert sense in['MIN','MINIMIZE'];assert objrow in rowtype and rowtype[objrow]=='N';assert sum(v=='N'for v in rowtype.values())==1;assert seen_sections[-1]=='ENDATA'
ray={n:F(int(n in{'x12199','x7858','x7838','x7818','x1459'}))for n in coef};assert sum(ray.values())==5;base={n:F(0)for n in coef};baseact={rr:F(0)for rr in rowtype};rayact=baseact.copy();domain_checks=[]
for n,col in coef.items():
 lo,hi=bounds[n];x,d=base[n],ray[n];assert(lo is None or lo<=x)and(hi is None or x<=hi);assert(lo is None or d>=0)and(hi is None or d<=0)
 if types[n]!='C':assert x.denominator==1 and d==0
 for rr,c in col.items():baseact[rr]+=c*x;rayact[rr]+=c*d
 if d:domain_checks.append({'variable':n,'type':types[n],'lower':str(lo),'upper':None if hi is None else str(hi),'direction':str(d),'objective_coefficient':str(col.get(objrow,F(0))),'column':{rr:str(c)for rr,c in col.items()}})
row_checks=[]
for rr,typ in rowtype.items():
 if typ=='N':continue
 b=rhs.get(rr,F(0));lo=None if typ=='L'else b;hi=None if typ=='G'else b
 if rr in rng:
  v=rng[rr]
  if typ=='L':lo=b-abs(v)
  elif typ=='G':hi=b+abs(v)
  elif v>=0:hi=b+v
  else:lo=b+v
 x,d=baseact[rr],rayact[rr];assert(lo is None or lo<=x)and(hi is None or x<=hi);assert(lo is None or d>=0)and(hi is None or d<=0);assert d==0
 row_checks.append({'row':rr,'lower':None if lo is None else str(lo),'upper':None if hi is None else str(hi),'base_activity':str(x),'ray_activity':str(d)})
baseobj=baseact[objrow]-rhs.get(objrow,F(0));slope=rayact[objrow];assert baseobj==0 and slope==F(-35762787,50000000000000);assert slope<0
(out/'base.sol').write_text(''.join(f'{n} 0\n'for n in coef));(out/'ray.sol').write_text(''.join(f'{n} {ray[n]}\n'for n in coef));lam=10**15;(out/'example_lambda_1e15.sol').write_text(''.join(f'{n} {lam*ray[n]}\n'for n in coef));(out/'all_row_checks.json').write_text(json.dumps(row_checks,indent=2));record={'passed':True,'conclusion':'original rational MIP is unbounded below','sense':sense,'objective_row':objrow,'objective_rhs_constant':str(rhs.get(objrow,F(0))),'sections':seen_sections,'model_sha256':hashlib.sha256(raw).hexdigest(),'compressed_model_sha256':hashlib.sha256(compressed).hexdigest(),'variables':len(coef),'constraints':len(row_checks),'base_objective':str(baseobj),'exact_objective_slope':str(slope),'example_lambda':lam,'example_objective':str(lam*slope),'all_original_rows_Ad_zero':True,'all_original_base_rows_exact_feasible':True,'all_domains_ray_feasible_for_every_real_lambda_ge_zero':True,'all_integer_and_binary_directions_zero':True,'ray_nonzero_variables':domain_checks,'base_sha256':hashlib.sha256((out/'base.sol').read_bytes()).hexdigest(),'ray_sha256':hashlib.sha256((out/'ray.sol').read_bytes()).hexdigest(),'checker_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'epoch':time.time(),'affinity':sorted(os.sched_getaffinity(0))if hasattr(os,'sched_getaffinity')else None};(out/'certificate.json').write_text(json.dumps(record,indent=2));print(json.dumps(record))
