"""Portable evidence replay, standard-library only; does not run an optimizer."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import argparse,json,hashlib,math,time
from fresh_linear_check import read_model
from fresh_streaming_check import verify
ROOT=Path(__file__).resolve().parents[1]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def row_signatures(model,column_ids):
 rows={r:[]for r in model['intervals']}
 for name,col in model['columns'].items():
  for row,value in col.items():
   if row in rows and value:rows[row].append((column_ids[name],float(value)))
 return {r:(model['rows'][r],tuple(float(x)if x is not None else None for x in model['intervals'][r]),tuple(sorted(v)))for r,v in rows.items()}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',default='replay_output');a=ap.parse_args();out=Path(a.out).resolve();out.mkdir(parents=True,exist_ok=True);t=time.time()
 manifest=json.loads((ROOT/'manifest.json').read_text())
 for rec in manifest['files']:
  p=ROOT/rec['path'];assert p.is_file()and digest(p)==rec['sha256'],str(p)
 modelpath=ROOT/'input/neos-4290317-perth.mps.gz';check=verify(modelpath,ROOT/'solutions/best.sol',out=out/'original_validation.json');assert check['passed'];raw=read_model(modelpath);assert raw['sense']=='min'and raw['constant']==0 and not raw['ranges']
 names=list(raw['columns']);rn=list(raw['intervals']);source_sigs=row_signatures(raw,{n:i for i,n in enumerate(names)});dc=json.loads((ROOT/'artifacts/decomposition.json').read_text());summary=json.loads((ROOT/'reports/numerical_summary.json').read_text());gl=dc['global_variables'];allrows=[];allvars=[];records=[]
 for b in dc['blocks']:
  k=b['index'];record=summary['selected_blocks'][k];folder=ROOT/f'artifacts/blocks/block_{k:02d}';mp=folder/('actual_model.mps.gz'if k==8 else'reconstructed_model.mps');m=read_model(mp);ids=b['variables']+gl;mn=list(m['columns']);assert len(mn)==len(ids)and m['sense']=='min'and m['constant']==0 and not m['ranges']
  for j,n in enumerate(mn):
   src=names[ids[j]];sd=raw['domain'][src];md=m['domain'][n];assert tuple(float(v)if v is not None else None for v in sd[:2])==tuple(float(v)if v is not None else None for v in md[:2])and(sd[2]!='C')==(md[2]!='C'),(k,src)
   sc=float(raw['columns'][src].get(raw['objective'],0));expected=sc/20 if j>=len(b['variables'])else sc;actual=float(m['columns'][n].get(m['objective'],0));assert expected==actual,(k,src,expected,actual)
  actual=Counter(row_signatures(m,{n:ids[j]for j,n in enumerate(mn)}).values());expected=Counter(source_sigs[rn[i]]for i in b['rows']);assert actual==expected,k
  assert record['status']==(2 if k==8 else 1);assert abs(record['primal']-record['bound'])<1e-7;assert record['global_values']==summary['global_values']
  result=json.loads((folder/'result.json').read_text());assert result['status']==record['status'];assert result['bound']==record['bound'];assert result.get('obj',result.get('objective'))==record['primal']
  records.append({'block':k,'model_sha256':digest(mp),'model_crosswalk_passed':True,'solver_status_record':record['status'],'numerical_bound_record':record['bound']});allrows+=b['rows'];allvars+=b['variables']
 assert len(allrows)==len(set(allrows))==len(rn);assert len(allvars)==len(set(allvars))and not set(allvars)&set(gl)
 for j in set(range(len(names)))-set(allvars)-set(gl):
  n=names[j];assert not any(r in raw['intervals']and v for r,v in raw['columns'][n].items());assert raw['domain'][n][0]==0 and raw['columns'][n].get(raw['objective'],0)>=0
 bounds=[b['bound']for b in summary['selected_blocks']];total=math.fsum(bounds);p=Q(check['objective_fraction']);residual=p-sum((Q.from_float(v)for v in bounds),Q(0));assert abs(float(p)-total)<1e-7
 result={'passed':True,'scope':'Original-vector strict feasibility, complete original-to-copy-model binary64 crosswalk, manifest integrity, and recorded numerical solver-status consistency. Optimizers were NOT rerun; not an exact rational optimality proof.','objective_fraction':str(p),'primal_display':float(p),'sum_recorded_numerical_bounds':total,'binary64_primal_minus_sum':float(p)-total,'exact_primal_minus_rationalized_binary64_bound_sum':str(residual),'residual_display_only':float(residual),'all20_model_crosswalks':records,'elapsed':time.time()-t};(out/'summary.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items()if k!='all20_model_crosswalks'}))
if __name__=='__main__':main()
