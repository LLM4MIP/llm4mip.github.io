"""Verify published member hashes, complete original witness and exact dual replay.

Only Python's standard library is required. Floating solver bounds retain their
numerical evidence grade. --artifacts-only verifies packaging and archive hashes,
without claiming a new mathematical replay of previously validated evidence.
"""
import os,pathlib,json,hashlib,gzip,zipfile,tempfile,shutil,subprocess,sys,time,argparse
sys.dont_write_bytecode=True
from fractions import Fraction as F
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
# Preserve the caller's affinity. This wrapper must not move to another task's core.
inherited_mask=None;replay_env=os.environ.copy()
if os.name=='nt':
 import ctypes
 k=ctypes.windll.kernel32;k.GetCurrentProcess.restype=ctypes.c_void_p;k.GetProcessAffinityMask.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_size_t),ctypes.POINTER(ctypes.c_size_t)];process_mask=ctypes.c_size_t();system_mask=ctypes.c_size_t();assert k.GetProcessAffinityMask(k.GetCurrentProcess(),ctypes.byref(process_mask),ctypes.byref(system_mask));inherited_mask=process_mask.value;assert inherited_mask
 selected_cpu=(inherited_mask&-inherited_mask).bit_length()-1
 for key in ('SNP_REPLAY_CPU','HGMS_REPLAY_CPU','NAVUA_REPLAY_CPU','SUPPORT41_REPLAY_CPU'):replay_env[key]=str(selected_cpu)
p=argparse.ArgumentParser();p.add_argument('--artifacts-only',action='store_true');p.add_argument('--out');a=p.parse_args();R=pathlib.Path(__file__).resolve().parent;start=time.time()
def safe(root,name):
 rel=pathlib.PurePosixPath(name);assert not rel.is_absolute()and '..'not in rel.parts and '\\'not in name and ':'not in name,name
 q=(root/name).resolve();assert q.is_relative_to(root.resolve());return q
def sha(path):
 h=hashlib.sha256()
 with path.open('rb')as f:
  while data:=f.read(1024*1024):h.update(data)
 return h.hexdigest()
manifest=json.loads((R/'package_files.json').read_text());assert len({x['path']for x in manifest['files']})==len(manifest['files'])
for item in manifest['files']:
 path=safe(R,item['path']);assert path.is_file()and not path.is_symlink()and path.stat().st_size==item['bytes']and sha(path)==item['sha256'],item['path']
result=json.loads((R/'reports/result-20261006.json').read_text());archives=json.loads((R/'reports/archives.json').read_text());recipe=json.loads((R/'reports/dual_replay_recipe.json').read_text());checked=[];proof_replayed=False;point_rechecked=False;tolerance_point_rechecked=False
with tempfile.TemporaryDirectory(prefix='fresh10_publication_')as td:
 W=pathlib.Path(td);assembled={};solution_sources={};solution_parts_checked=[]
 split_record=R/'reports/solution_parts.json'
 if split_record.exists():
  for name,rec in json.loads(split_record.read_text()).items():
   dest=safe(W,name);dest.parent.mkdir(parents=True,exist_ok=True);h=hashlib.sha256();size=0
   with dest.open('wb')as out:
    for part in rec['parts']:
     with safe(R,part).open('rb')as src:
      while data:=src.read(1024*1024):out.write(data);h.update(data);size+=len(data)
   assert size==rec['bytes']and h.hexdigest()==rec['sha256'];solution_sources[name]=dest;solution_parts_checked.append({'path':name,'sha256':h.hexdigest(),'bytes':size})
 for role,rec in archives.items():
  parts=rec.get('parts')or[rec['archive']];h=hashlib.sha256();size=0;dest=W/(role+'.zip')
  with dest.open('wb')as out:
   for name in parts:
    with safe(R,name).open('rb')as src:
     while data:=src.read(1024*1024):out.write(data);h.update(data);size+=len(data)
  assert h.hexdigest()==rec['sha256']and size==rec['bytes'],role;assembled[role]=dest;checked.append({'role':role,'sha256':h.hexdigest(),'bytes':size,'parts':len(parts)})
 if not a.artifacts_only:
  sys.path.insert(0,str(R/'scripts'));from fresh_streaming_check import verify
  v=verify(R/'input'/(result['instance']+'.mps.gz'),solution_sources.get('solution/best.sol.gz',R/'solution/best.sol.gz'),rational_solution=True,tolerance='0',expected_model_sha256=result['source_model_sha256']);assert v['exact_zero']and F(v['objective_fraction'])==F(result['primal_exact'])and v['decompressed_solution_sha256']==result['solution_sha256'];point_rechecked=True
  if result.get('requested_tolerance_primal'):
   tv=result['requested_tolerance_primal'];qv=verify(R/'input'/(result['instance']+'.mps.gz'),solution_sources.get('solution/tolerance_best.sol.gz',R/'solution/tolerance_best.sol.gz'),rational_solution=True,tolerance=tv['tolerance'],expected_model_sha256=result['source_model_sha256']);assert qv['passed']and F(qv['objective_fraction'])==F(tv['objective_fraction'])and qv['decompressed_solution_sha256']==tv['decompressed_solution_sha256'];tolerance_point_rechecked=True
  T=W/'dual';T.mkdir()
  with zipfile.ZipFile(assembled['dual'])as z:
   assert len({i.filename for i in z.infolist()})==len(z.infolist())
   for item in z.infolist():
    dest=safe(T,item.filename.rstrip('/'));assert(item.external_attr>>16)&0o170000!=0o120000
    if item.is_dir():dest.mkdir(parents=True,exist_ok=True)
    else:
     dest.parent.mkdir(parents=True,exist_ok=True)
     with z.open(item)as src,dest.open('wb')as out:shutil.copyfileobj(src,out)
  for external in recipe.get('external_files',[]):
   source=solution_sources.get(external['source'],safe(R,external['source']));dest=safe(T,external['archive_path']);assert not dest.exists();dest.parent.mkdir(parents=True,exist_ok=True)
   with(gzip.open(source,'rb')if external.get('decompress_gzip')else source.open('rb'))as src,dest.open('wb')as out:shutil.copyfileobj(src,out)
   assert sha(dest)==external['sha256'],external['archive_path']
  for command in recipe['commands']:
   if inherited_mask is not None and pathlib.PurePosixPath(command[0]).name in('gsvm12_dual_portable_replay.py','neos1420546_dual_portable_replay.py'):
    fixed_cpu=6 if(os.cpu_count()or 1)>6 else 0
    assert inherited_mask&(1<<fixed_cpu),'This immutable archived Windows checker requires CPU'+str(fixed_cpu)+', outside the inherited allocation. The wrapper refuses to expand affinity; use an allocation including that CPU or a non-Windows replay host.'
   script=safe(T,command[0]);argv=[str(script),*command[1:]];bootstrap='import sys,runpy;sys.path.insert(0,'+repr(str(script.parent))+');sys.argv='+repr(argv)+';runpy.run_path('+repr(str(script))+',run_name="__main__")';q=subprocess.run([sys.executable,'-I','-c',bootstrap],cwd=T,capture_output=True,text=True,env=replay_env);assert q.returncode==0,(command,q.stdout[-3000:],q.stderr[-3000:])
  proof=json.loads(safe(T,recipe['result']).read_text());assert proof['passed']and F(proof[recipe['bound_key']])==F(result['independent_exact_dual']);proof_replayed=True
out={'passed':True,'instance':result['instance'],'published_members_verified':len(manifest['files']),'archives_reassembled_and_verified':checked,'solution_parts_reassembled_and_verified':solution_parts_checked,'original_point_rechecked':point_rechecked,'tolerance_point_rechecked':tolerance_point_rechecked,'exact_dual_replayed':proof_replayed,'exact_dual':result['independent_exact_dual'],'numerical_dual_recomputed':False,'historical_benchmark_comparison_performed':False,'elapsed_seconds':time.time()-start};print(json.dumps(out,indent=2))
if a.out:pathlib.Path(a.out).write_text(json.dumps(out,indent=2))
