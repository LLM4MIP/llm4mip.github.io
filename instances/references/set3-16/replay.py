"""Portable source/witness/compact/MIR/static-model checks; no optimization."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import argparse,json,hashlib,time,math
from fresh_linear_check import read_model
from fresh_streaming_check import verify
ROOT=Path(__file__).resolve().parents[1]
def terms(model):
 out={r:{}for r in model['intervals']}
 for n,col in model['columns'].items():
  for r,a in col.items():
   if r in out and a:out[r][n]=a
 return out
def floating(d):return {n:float(a)for n,a in d.items()if a}
def bounds64(b):return [float(x)if x is not None else None for x in b]
def check_mir(raw,rr):
 groups=json.loads((ROOT/'artifacts/mir/group_cuts.json').read_text());gm={g['name']:g for g in groups};gt={g['control']:g for g in groups}
 for q in groups:
  w=q['control'];r=q['capacity_row'];cap=rr[r];assert raw['rows'][r]=='L'and raw['domain'][w][:2]==[0,1]and raw['domain'][w][2]!='C';assert all(a>=0 and raw['domain'][n][0]>=0 for n,a in cap.items());U=raw['intervals'][r][1]-cap[w];assert U==F(q['capacity_after_own_setup']);co={w:-U}
  for x,(gate,link)in q['off_witnesses'].items():
   a=rr[gate];b=rr[link];assert raw['rows'][gate]==raw['rows'][link]=='L'and raw['intervals'][gate][1]==raw['intervals'][link][1]==0;ys=[v for v in a if v.startswith('y(')];assert len(ys)==1 and len(a)==2 and a[x]>0 and a[ys[0]]<0 and b=={ys[0]:1,w:-1};co[x]=cap[x]
  assert floating(co)==q['terms']
 chains=json.loads((ROOT/'artifacts/mir/chains.json').read_text())['chains'];parsed={}
 for key,z in chains.items():
  i=int(key);chain={int(j):F(a)for j,a in z['chain'].items()};root=z['root'];ratio=F(z['ratio']);assert chain[i]==1 and chain[root]==ratio and 1<=root<=6
  for t in range(1,17):
   co=defaultdict(F);rhs=F(0)
   for j,a in chain.items():
    r=(f'bal1({j})'if j<=6 else f'bal3({j})')if t==1 else(f'bal2({t},{j})'if j<=6 else f'bal4({t},{j})');assert raw['rows'][r]=='E';rhs+=a*raw['intervals'][r][0]
    for v,c in rr[r].items():co[v]+=a*c
   expected={f'x({t},{i})':F(1),f'b({t},{root})':ratio}
   if t>1:expected[f'b({t-1},{root})']=-ratio
   for j,a in chain.items():
    expected[f's({t},{j})']=-a
    if t>1:expected[f's({t-1},{j})']=a
   assert {v:a for v,a in co.items()if a}==expected;assert rhs==ratio*raw['intervals'][f'bal1({root})'if t==1 else f'bal2({t},{root})'][0]
  parsed[i]=(chain,root,ratio)
 base=json.loads((ROOT/'artifacts/mir/required_base_cuts.json').read_text());bm={c['name']:c for c in base};derived={}
 for c in base:
  gc=gm[c['source_group_cut']];g=c['group'];U=F(gc['capacity_after_own_setup']);items={int(v.split(',')[1][:-1]):F(str(gc['terms'][v]))for v in gc['off_witnesses']};start,end=c['start'],c['end'];assert 1<=start<=end<=16
  for t in range(start,end+1):
   q=gt[f'w({t},{g})'];assert F(q['capacity_after_own_setup'])==U;assert {int(v.split(',')[1][:-1]):F(str(q['terms'][v]))for v in q['off_witnesses']}==items
  if c['kind']!='group':i=int(c['kind'][4:]);U/=items[i];items={i:F(1)}
  co=defaultdict(F);demand=F(0)
  for i,weight in items.items():
   chain,root,ratio=parsed[i]
   for t in range(start,end+1):demand+=weight*ratio*raw['intervals'][f'bal1({root})'if t==1 else f'bal2({t},{root})'][0]
   co[f'b({end},{root})']+=weight*ratio
   if start>1:
    for j,a in chain.items():co[f's({start-1},{j})']+=weight*a
  integer=demand//U;rem=demand-integer*U;assert 0<rem<U
  for t in range(start,end+1):co[f'w({t},{g})']=rem
  rhs=rem*(integer+1);assert dict(co)=={v:F(a)for v,a in c['exact_coefficients'].items()}and rhs==F(c['exact_rhs']);derived[c['name']]=(dict(co),rhs,items)
 selected=json.loads((ROOT/'artifacts/mir/selected_cuts.json').read_text())
 for c in selected:
  if 'source_cover'in c:
   co,rhs,items=derived[c['source_cover']];co=co.copy();parent=bm[c['source_cover']];g=parent['group'];periods=c['production_periods'];assert len(periods)==len(set(periods))
   for t in periods:
    assert parent['start']<=t<=parent['end'];co.pop(f'w({t},{g})')
    for i,weight in items.items():co[f'x({t},{i})']=co.get(f'x({t},{i})',F(0))+weight
  else:co,rhs,_=derived[c['name']]
  assert co=={v:F(a)for v,a in c['exact_coefficients'].items()}and rhs==F(c['exact_rhs']);assert all(raw['domain'][v][0]>=0 and F.from_float(c['terms'][v])>=a for v,a in co.items());assert F.from_float(c['rhs'])<=rhs
 return selected,{'groups_checked':len(groups),'echelon_identities_checked':len(parsed)*16,'required_base_cuts_checked':len(base),'selected_mir_cuts_checked':len(selected)}
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',default='replay_output');a=p.parse_args();out=Path(a.out).resolve();out.mkdir(parents=True,exist_ok=True);t=time.time();manifest=json.loads((ROOT/'manifest.json').read_text())
 for r in manifest['files']:assert hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['sha256'],r['path']
 source=ROOT/'input/set3-16.mps.gz';check=verify(source,ROOT/'solutions/best.sol',out=out/'original_validation.json');assert check['passed'];raw=read_model(source);rr=terms(raw);assert raw['sense']=='min'and raw['constant']==0 and not raw['ranges'];ymap={};dropped=set()
 for n,c in raw['columns'].items():
  if not n.startswith('y('):continue
  assert raw['domain'][n][:2]==[0,1]and raw['domain'][n][2]!='C'and not c.get(raw['objective'],0);pos=[]
  for r,a in c.items():
   if not a or r==raw['objective']:continue
   assert raw['rows'][r]=='L'
   if a>0:
    assert a==1 and len(rr[r])==2 and raw['intervals'][r][1]==0;w=next(v for v in rr[r]if v!=n);assert w.startswith('w(')and rr[r][w]==-1 and raw['domain'][w][:2]==[0,1]and raw['domain'][w][2]!='C';pos.append((r,w))
  assert len(pos)<=1;ymap[n]=pos[0][1]if pos else 1
  if pos:dropped.add(pos[0][0])
 assert len(ymap)==1248;compact=read_model(ROOT/'artifacts/compact.mps');cr=terms(compact)
 for r,c in rr.items():
  co=defaultdict(F);constant=F(0)
  for n,v in c.items():
   target=ymap.get(n,n)
   if target==1:constant+=v
   else:co[target]+=v
  co={n:v for n,v in co.items()if v};bounds=[b-constant if b is not None else None for b in raw['intervals'][r]]
  if not co:assert r in dropped and bounds[1]>=0
  else:assert floating(co)==floating(cr[r]);assert [float(v)if v is not None else None for v in bounds]==[float(v)if v is not None else None for v in compact['intervals'][r]]
 assert len(cr)==len(rr)-len(dropped);assert set(compact['columns'])==set(raw['columns'])-set(ymap)
 assert compact['sense']==raw['sense']and compact['constant']==raw['constant'];assert {n:float(c.get(compact['objective'],0))for n,c in compact['columns'].items()}=={n:float(raw['columns'][n].get(raw['objective'],0))for n in compact['columns']}
 for n,d in compact['domain'].items():assert d[:2]==raw['domain'][n][:2]and(d[2]!='C')==(raw['domain'][n][2]!='C')
 selected,mircheck=check_mir(raw,rr);slim=read_model(ROOT/'artifacts/slim_mir.mps');sr=terms(slim)
 for r,c in cr.items():assert floating(c)==floating(sr[r])and compact['intervals'][r]==slim['intervals'][r]
 assert set(sr)==set(cr)|{q['name']for q in selected}
 for q in selected:assert floating(sr[q['name']])==q['terms']and slim['rows'][q['name']]=='G'and float(slim['intervals'][q['name']][0])==q['rhs']
 actual=read_model(ROOT/'artifacts/global_master/actual_model.mps');ar=terms(actual);pack=json.loads((ROOT/'artifacts/global_master/window_cut_package.json').read_text());bound=json.loads((ROOT/'reports/selected_global_result.json').read_text());assert ar['window_objective_domain']=={'cost':1}and actual['intervals']['window_objective_domain']==[None,F(pack['Pbar'])]
 for r,c in sr.items():assert floating(c)==floating(ar[r])and bounds64(slim['intervals'][r])==bounds64(actual['intervals'][r]),r
 for c in pack['cuts']:assert floating(ar[c['name']])==c['terms']and actual['rows'][c['name']]=='G'and float(actual['intervals'][c['name']][0])==c['rhs']
 assert set(ar)==set(sr)|{'window_objective_domain'}|{c['name']for c in pack['cuts']}
 for n,(lo,hi)in pack['bounds'].items():
  d=slim['domain'][n];expected=(max(float(d[0]),lo),min(float(d[1])if d[1]is not None else math.inf,hi));assert tuple(float(x)for x in actual['domain'][n][:2])==expected
 for n,d in actual['domain'].items():
  assert(d[2]!='C')==(slim['domain'][n][2]!='C')
  if n not in pack['bounds']:assert bounds64(d[:2])==bounds64(slim['domain'][n][:2])
 assert set(actual['columns'])==set(slim['columns']);assert actual['sense']=='min'and actual['constant']==0;assert {n:float(c.get(actual['objective'],0))for n,c in actual['columns'].items()}=={n:float(c.get(slim['objective'],0))for n,c in slim['columns'].items()}
 assert hashlib.sha256((ROOT/'artifacts/global_master/actual_model.mps').read_bytes()).hexdigest()==bound['actual_model_sha256'];P=check['objective_float_display_only'];D=bound['global_bound'];assert P<pack['Pbar']and D==min(pack['Pbar'],bound['raw_domain_bound'])and D<=P+1e-7
 report={'passed':True,'scope':'Original strict witness; exact source y-projection and selected MIR derivations; binary64 compact/slim/static global-master mapping; manifest and recorded numerical-bound metadata. No solver was run; no exact or independently regenerated numerical global bound is claimed.','primal':P,'recorded_global_numerical_bound':D,'gap_fraction':(P-D)/abs(P),'selected_solver_status':bound['status'],'numerically_optimal':False,'mir':mircheck,'static_window_cuts':len(pack['cuts']),'window_domain_level':'Numerical, with original/native finite-box rounding differences preserved in independent audit','elapsed':time.time()-t};(out/'summary.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
if __name__=='__main__':main()
