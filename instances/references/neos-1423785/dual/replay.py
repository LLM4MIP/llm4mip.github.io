if not __debug__:
 raise RuntimeError('Run without -O; assertion checks are required')
"""No-solver replay of model mapping and recorded NUMERICAL bound aggregation."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ.setdefault(key,'1')
import argparse,pathlib,json,hashlib,sys
from fractions import Fraction as F
import numpy as np
from scipy.sparse import load_npz
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from literal_mps import read_model

def digest(path):
 h=hashlib.sha256()
 with open(path,'rb')as f:
  for block in iter(lambda:f.read(4*1024*1024),b''):h.update(block)
 return h.hexdigest()

def run(model_path):
 root=pathlib.Path(__file__).resolve().parent
 for item in json.loads((root/'manifest.json').read_text()):assert digest(root/item['path'])==item['sha256'],item['path']
 original=read_model(model_path);evidence=json.loads((root/'private_evidence_hashes.json').read_text());assert original['model_sha256']==evidence['source_model_sha256'];assert original['sense']=='min'and original['constant']==0
 order=json.loads((root/'source_order.json').read_text());cn=order['columns'];rn=order['rows'];assert set(cn)==set(original['columns'])and set(rn)==set(original['intervals'])
 d=np.load(root/'compact_data.npz');A=load_npz(root/'compact_A.npz').tocsr();mp=d['original_mapping'];audit=json.loads((root/'compact_audit.json').read_text());assert len(mp)==len(cn)
 obj=[F(0)]*A.shape[1];lower=[None]*A.shape[1];upper=[None]*A.shape[1];rows={r:{}for r in rn};typ=['C']*A.shape[1]
 for i,n in enumerate(cn):
  j=int(mp[i]);lo,hi,t=original['domain'][n]
  if lo is not None:lower[j]=lo if lower[j]is None else max(lower[j],lo)
  if hi is not None:upper[j]=hi if upper[j]is None else min(upper[j],hi)
  if t!='C':typ[j]='B';assert lo==0 and hi==1
  for r,c in original['columns'][n].items():
   if r==original['objective']:obj[j]+=c
   elif r in rows:rows[r][j]=rows[r].get(j,F(0))+c
 for j in range(A.shape[1]):
  assert obj[j]==F(str(float(d['obj'][j])))
  assert(lower[j]is None and np.isneginf(d['lb'][j]))or(lower[j]is not None and lower[j]==F(str(float(d['lb'][j]))))
  assert(upper[j]is None and np.isposinf(d['ub'][j]))or(upper[j]is not None and upper[j]==F(str(float(d['ub'][j]))))
  assert typ[j]==d['vtype'][j]
 gates={int(i):(int(mp[f]),int(mp[b]))for i,f,b in audit['gate_rows']};kept=set(map(int,d['original_rows']))
 for i,r in enumerate(rn):
  row={j:c for j,c in rows[r].items()if c}
  if i not in kept:assert not row and original['intervals'][r]==[F(0),F(0)]
 for k,i in enumerate(d['original_rows']):
  i=int(i);r=rn[i];row={j:c for j,c in rows[r].items()if c}
  if i in gates:
   flow,b=gates[i];assert row[b]==F('-4.09888')and upper[flow]<=F('3.964');row[b]=F('-3.964')
  actual={int(j):F(str(float(c)))for j,c in zip(A[k].indices,A[k].data)};assert row==actual
  lo,hi=original['intervals'][r];sense=d['sense'][k];rhs=F(str(float(d['rhs'][k])))
  assert(sense=='='and lo==hi==rhs)or(sense=='<'and lo is None and hi==rhs)or(sense=='>'and hi is None and lo==rhs)
 priced=[];canon={}
 for p in audit['pairs_detail']:
  js=[int(mp[j])for j in p['binaries']]
  if all(g is not None for g in p['gates']):priced.extend(js)
  elif any(g is not None for g in p['gates']):canon[js[0 if p['gates'][0]is not None else 1]]=1
 assert len(priced)==len(set(priced))==1712;allrows=[];allvars=[];sumcost=[F(0)]*A.shape[1];bounds=[]
 for k in range(5):
  folder=root/f'component_{k}';z=np.load(folder/'mapping.npz');ids=z['ids'];rr=z['rows'];allrows.extend(map(int,rr));allvars.extend(map(int,ids));q=d['obj'][ids].copy();pos={int(j):p for p,j in enumerate(ids)}
  for j in priced:
   if j in pos:q[pos[j]]+=40
  assert np.array_equal(q,z['objective']);model=read_model(folder/'actual_model.mps');names=list(model['columns']);rnames=list(model['intervals']);assert len(names)==len(ids)and len(rnames)==len(rr)and model['constant']==0 and model['sense']=='min';actual_rows={r:{}for r in rnames}
  for p,(n,j)in enumerate(zip(names,ids)):
   expectedlo=float(d['lb'][j]);expectedup=float(d['ub'][j])
   if int(j)in canon:expectedlo=expectedup=canon[int(j)]
   lo,hi,t=model['domain'][n];assert float(lo)==expectedlo
   assert(hi is None and np.isposinf(expectedup))or(hi is not None and (float(hi)==expectedup or float(hi)>1e20 and np.isposinf(expectedup)))
   assert(t!='C')==(d['vtype'][j]!='C');assert float(model['columns'][n].get(model['objective'],F(0)))==q[p];sumcost[j]+=F(int(q[p]))
   for r,c in model['columns'][n].items():
    if r in actual_rows and c:actual_rows[r][p]=float(c)
  for p,(r,i)in enumerate(zip(rnames,rr)):
   expected=A[int(i)][:,ids];assert actual_rows[r]=={int(j):float(c)for j,c in zip(expected.indices,expected.data)}
   lo,hi=model['intervals'][r];rhs=float(d['rhs'][i]);sense=d['sense'][i]
   assert(sense=='='and float(lo)==float(hi)==rhs)or(sense=='<'and lo is None and float(hi)==rhs)or(sense=='>'and hi is None and float(lo)==rhs)
  result=json.loads((folder/'result.json').read_text());assert result['component']==k and result['lambda']==40;assert result['parameters']['RelGap']==result['parameters']['AbsGap']==0;bounds.append(F(str(result['bound'])))
 assert len(allrows)==len(set(allrows))and len(allvars)==len(set(allvars))
 for j in range(A.shape[1]):assert sumcost[j]-obj[j]==(40 if j in priced else 0)
 for i in set(range(A.shape[0]))-set(allrows):assert A[i].nnz==2 and np.all(A[i].data==1)and d['rhs'][i]==1 and d['sense'][i]=='='and np.all(d['vtype'][A[i].indices]=='B')
 bound=sum(bounds)-34240;assert bound==F(evidence['selected']['sum_of_serialized_solver_bounds_exact_decimal'])
 return {'passed':True,'source_model_sha256':original['model_sha256'],'source_to_compact_mapping':True,'saved_five_model_crosswalk':True,'integer_price_identity':True,'recorded_numerical_global_bound':float(bound),'recorded_bound_decimal_sum_fraction':str(bound),'solver_invoked':False,'independent_MIP_bound_proof':False,'grade':'Mapping and hash replay of numerical solver evidence, not exact MIP optimality certification'}

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--model',required=True);p.add_argument('--out');args=p.parse_args();report=run(args.model)
 if args.out:pathlib.Path(args.out).write_text(json.dumps(report,indent=2))
 print(json.dumps(report,indent=2))
