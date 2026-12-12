"""Verify published bytes, original primal, and independently exact dual evidence."""
import pathlib,json,hashlib,gzip,zipfile,tarfile,tempfile,shutil,subprocess,sys,time
from fractions import Fraction
R=pathlib.Path(__file__).resolve().parent;start=time.time();manifest=json.loads((R/'package_files.json').read_text())
for row in manifest['files']:
 p=(R/row['path']).resolve();assert p.is_relative_to(R.resolve())and p.is_file();assert p.stat().st_size==row['bytes']and hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'],row['path']
data=json.loads((R/'reports/result-20261005.json').read_text());sys.path.insert(0,str(R/'scripts'));from fresh_streaming_check import verify
check=verify(R/'input'/(data['instance']+'.mps.gz'),R/'solution/best.sol.gz',rational_solution=True,tolerance='0',expected_model_sha256=data['source_model_sha256']);assert check['exact_zero']and check['objective_fraction']==data['primal_exact'];assert check['decompressed_solution_sha256']==data['solution_sha256']
recipe=json.loads((R/'reports/dual_replay_recipe.json').read_text());archive=R/recipe['archive'];steps=[]
with tempfile.TemporaryDirectory(prefix='mip_publication_replay_')as td:
 T=pathlib.Path(td)
 def target(name):
  p=(T/name).resolve();assert p.is_relative_to(T.resolve());return p
 if archive.suffix=='.zip':
  with zipfile.ZipFile(archive)as z:
   for info in z.infolist():
    p=target(info.filename);assert (info.external_attr>>16)&0o170000!=0o120000,'Archive symlink rejected'
    if info.is_dir():p.mkdir(parents=True,exist_ok=True)
    else:p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(info))
 else:
  with tarfile.open(archive,'r:gz')as z:
   for info in z.getmembers():
    p=target(info.name);assert info.isdir()or info.isfile(),'Nonregular tar member rejected'
    if info.isdir():p.mkdir(parents=True,exist_ok=True)
    else:
     p.parent.mkdir(parents=True,exist_ok=True)
     with z.extractfile(info)as src,p.open('wb')as dst:shutil.copyfileobj(src,dst)
 for command in recipe['commands']:
  q=subprocess.run([sys.executable,str(T/command[0])]+command[1:],cwd=T,capture_output=True,text=True)
  assert q.returncode==0,(command,q.stdout[-2000:],q.stderr[-2000:]);steps.append({'command':command,'passed':True})
 proof=json.loads((T/recipe['proof_result']).read_text());assert proof.get('passed',proof.get('all_passed',proof.get('verified',False)))
 if recipe['proof_bound_key']:assert Fraction(str(proof[recipe['proof_bound_key']]))==Fraction(recipe['independent_exact_bound'])
 elif recipe['proof_bound_selector']=='max_checks_bound_exact':
  assert max(Fraction(row['bound_exact'])for row in proof['checks']if'bound_exact'in row)==Fraction(recipe['independent_exact_bound'])
 else:
  selected=proof
  for key in recipe['proof_bound_selector'].split('.'):selected=selected[key]
  assert Fraction(str(selected))==Fraction(recipe['independent_exact_bound'])
out={'passed':True,'instance':data['instance'],'published_files_checked':len(manifest['files']),'original_primal_exact':check['objective_fraction'],'independent_exact_dual':recipe['independent_exact_bound'],'exact_replay_steps':steps,'numerical_dual_recomputed':False,'elapsed_seconds':time.time()-start};print(json.dumps(out,indent=2))
