"""Solver-free primal, exact bound and numerical-branch model audit."""
if not __debug__:raise RuntimeError('Run without -O; assertion checks are required')
import os
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
import pathlib,json,hashlib,runpy,sys
from fractions import Fraction as Q
R=pathlib.Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'));out=R/'verification_output';out.mkdir(exist_ok=True)
from fresh_streaming_check import verify
from fresh_linear_check import read_model
for name,record in json.loads((R/'package_files.json').read_text())['files'].items():
 p=(R/name).resolve();assert p.is_relative_to(R)and p.is_file();assert p.stat().st_size==record['bytes']and hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256'],name
v=verify(R/'input/ns1690781.mps.gz',R/'solutions/best.sol',expected_model_sha256='d11c31844cad9fa278433d7d1fd0efa1e986a066071e33760c33388476becd03',out=out/'primal_replayed.json');assert v['passed']
assert v['objective_fraction']==json.loads((R/'reports/primal_validation.json').read_text())['objective_fraction']
N=runpy.run_path(str(R/'scripts/replay_exact_dual.py'));M=N['M'];expected={r:(row,*M['intervals'][r])for r,row in N['original'].items()if r not in N['removed']or r in N['termrows']};expected.update(N['added']);reports=[]
for case in [85,163]:
 p=R/f'dual/opening_branch_{case}.mps.gz';B=read_model(p);rec=json.loads((R/f'dual/branch_{case}_search/result.json').read_text());assert hashlib.sha256(p.read_bytes()).hexdigest()==rec['source_model_sha256'];assert B['sense']==M['sense']=='min'and B['constant']==M['constant']==0;assert set(B['columns'])==set(M['columns']);assert set(B['intervals'])==set(expected)
 rows={r:{}for r in B['intervals']}
 for n,col in B['columns'].items():
  assert col.get(B['objective'],0)==M['columns'][n].get(M['objective'],0)
  for r,value in col.items():
   if r in rows and value:rows[r][n]=value
 for r,(coeff,lo,hi)in expected.items():assert rows[r]==coeff and B['intervals'][r]==[lo,hi],(case,r)
 domains={n:list(z)for n,z in M['domain'].items()}
 for n in domains:
  if n in N['bounds']:domains[n][:2]=N['bounds'][n]
 for group,selected in zip(N['opts'],N['combs'][case]):
  for n in N['opts'][group]:
   if n is not None:domains[n][:2]=[Q(int(n==selected))]*2
 for n,actual in B['domain'].items():
  want=domains[n];assert actual[0]==want[0],(case,n,actual,want)
  # Direct gates imply finite X capacities; the numerical branch may leave the redundant native upper bound infinite.
  assert actual[1]==want[1]or(n.startswith('XL')and actual[1]==M['domain'][n][1]and actual[1]is None),(case,n,actual,want)
  assert actual[2]==want[2]or(set([actual[2],want[2]])=={'B','I'}and actual[0]>=0 and actual[1]<=1)
 reports.append({'case':case,'all_coefficients_domains_objective_exact':True,'solver_source_gzip_sha256':rec['source_model_sha256'],'numerical_bound_from_saved_solver':rec['raw_case_global_bound'],'branch_and_bound_reproved_without_solver':False})
summary=json.loads((R/'dual/summary.json').read_text());excluded=[Q(r['exact_bound'])for r in N['rec']if r['case']not in[85,163]];bound=min(0,float(min(excluded)),*[r['numerical_bound_from_saved_solver']for r in reports]);assert bound==summary['numerical_global_bound']
report={'passed':True,'primal':v['objective_float_display_only'],'primal_exact_zero':v['exact_zero'],'independent_exact_global_dual':N['report']['global_exact_bound'],'numerical_global_dual':bound,'branches':reports,'grade':'Exact source and certificate replay; numerical branch-and-bound values remain solver evidence, not exact optimality certificates.'};(out/'replay_summary.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
