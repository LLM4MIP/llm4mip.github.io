"""Optional numerical re-solve of every free-copy model; timeout is INCOMPLETE."""
from pathlib import Path
import argparse,json,math,os,time
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--solver',choices=['copt','gurobi'],default='copt');p.add_argument('--threads',type=int,default=1);p.add_argument('--seconds-per-block',type=float,default=600);p.add_argument('--out',default='solver_replay');a=p.parse_args();assert 1<=a.threads<=8;out=Path(a.out).resolve();out.mkdir(parents=True,exist_ok=True);records=[]
for k in range(20):
 folder=ROOT/f'artifacts/blocks/block_{k:02d}';model=folder/('actual_model.mps.gz'if k==8 else'reconstructed_model.mps')
 if a.solver=='copt':
  import coptpy as cp
  env=cp.Envr();m=env.createModel();m.setLogFile(str(out/f'block_{k:02d}.log'));m.read(str(model))
  for key,value in {'Threads':a.threads,'TimeLimit':a.seconds_per_block,'RelGap':0,'AbsGap':0,'FeasTol':1e-9,'IntTol':1e-9}.items():m.setParam(key,value)
  m.solve();rec={'block':k,'status':m.status,'optimal':m.status==1,'bound':m.bestbnd,'primal':m.objval if m.hasmipsol else None};m.writeSol(str(out/f'block_{k:02d}.sol'))if m.hasmipsol else None
 else:
  import gurobipy as gp
  env=gp.Env(params={'Threads':a.threads,'LogFile':str(out/f'block_{k:02d}.log')});m=gp.read(str(model),env=env)
  for key,value in {'Threads':a.threads,'TimeLimit':a.seconds_per_block,'MIPGap':0,'MIPGapAbs':0,'FeasibilityTol':1e-9,'IntFeasTol':1e-9,'OptimalityTol':1e-9}.items():m.setParam(key,value)
  m.optimize();rec={'block':k,'status':m.Status,'optimal':m.Status==gp.GRB.OPTIMAL,'bound':m.ObjBound,'primal':m.ObjVal if m.SolCount else None};m.write(str(out/f'block_{k:02d}.sol'))if m.SolCount else None
 records.append(rec);(out/'checkpoint.json').write_text(json.dumps(records,indent=2))
total=math.fsum(r['bound']for r in records);target=json.loads((ROOT/'reports/numerical_summary.json').read_text())['primal'];matches=abs(total-target)<1e-6
result={'status':'NUMERICAL_OPTIMALITY_REPRODUCED'if all(r['optimal']for r in records)and matches else'INCOMPLETE','blocks':records,'sum_global_numerical_bounds':total,'matches_stored_witness_to_1e_6':matches,'warning':'A time limit or feasible incumbent does not establish block optimality. Check original-vector feasibility separately.'};(out/'summary.json').write_text(json.dumps(result,indent=2));print(json.dumps(result));raise SystemExit(0 if result['status']=='NUMERICAL_OPTIMALITY_REPRODUCED'else 2)
