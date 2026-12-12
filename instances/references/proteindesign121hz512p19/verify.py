"""Standard-library verification of the complete published protein proof package."""
import argparse,hashlib,json,os,pathlib,subprocess,sys,tempfile,time,zipfile,stat
sys.dont_write_bytecode=True
ROOT=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT/'scripts'))
from archive_safety import sha,relative,safe_extract
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=pathlib.Path);ap.add_argument('--tmp-dir',type=pathlib.Path);args=ap.parse_args();t=time.time()
 if args.out:assert not args.out.resolve().is_relative_to(ROOT)
 mf=json.loads((ROOT/'package_files.json').read_text());seen=set()
 for e in mf['files']:
  p=ROOT.joinpath(*relative(e['path']).parts);assert e['path'].casefold()not in seen and not p.is_symlink();seen.add(e['path'].casefold());assert p.stat().st_size==e['bytes']and sha(p)==e['sha256']
 actual={p.relative_to(ROOT).as_posix().casefold()for p in ROOT.rglob('*')if p.is_file()};assert actual==seen|{'package_files.json'}and not any(p.is_symlink()for p in ROOT.rglob('*'))
 row=json.loads((ROOT/'reports/result-20261005.json').read_text());assert row['primal_exact']==row['dual']==row['independent_exact_dual']=='3382'and row['conclusion']=='optimal'
 from fresh_streaming_check import verify
 q=verify(ROOT/'input'/('proteindesign121hz512p19.mps.gz'),ROOT/'solution/best.sol.gz',rational_solution=True,tolerance='0',expected_model_sha256=row['source_model_sha256']);assert q['exact_zero']and q['objective_fraction']=='3382'and q['omitted_as_zero']==0 and q['decompressed_solution_sha256']==row['solution_sha256']
 for name,manifest_name in [('research_primal.zip','archive_manifest.json'),('research_dual.zip','results/proteindesign121hz512p19/dual/package_manifest.json')]:
  with zipfile.ZipFile(ROOT/'artifacts'/name)as z:
   names=[i.filename for i in z.infolist()if not i.is_dir()];assert len(names)==len({x.casefold()for x in names});entries=json.loads(z.read(manifest_name))['files'];assert {e['path']for e in entries}==set(names)-{manifest_name}
   for info in z.infolist():relative(info.filename.rstrip('/'));assert not stat.S_ISLNK(info.external_attr>>16)
   for e in entries:
    b=z.read(e['path']);assert len(b)==e['bytes']and hashlib.sha256(b).hexdigest()==e['sha256']
 if args.tmp_dir:args.tmp_dir.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='protein_publication_',dir=args.tmp_dir)as td:
  dest=pathlib.Path(td);safe_extract(ROOT/'artifacts/research_dual.zip',dest);env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(dest));p=subprocess.run([sys.executable,'-B','-I',str(dest/'scripts/protein_dual_replay_bundle.py'),'--out',str(dest/'publication_replay.json')],cwd=dest,capture_output=True,text=True,env=env);assert p.returncode==0,{'stderr_tail':p.stderr[-2000:],'stdout_tail':p.stdout[-2000:]};proof=json.loads((dest/'publication_replay.json').read_text());assert proof['passed']and proof['exact_optimum']=='3382'and proof['primal_exact_zero']and proof['independent_review_passed']and proof['original_sha256']==row['source_model_sha256']and proof['solution_sha256']==row['solution_sha256']
 receipt={'passed':True,'instance':row['instance'],'published':False,'solver_used':False,'manifest_sha256':sha(ROOT/'package_files.json'),'published_files_checked':len(mf['files']),'original_primal_exact':'3382','independent_exact_dual':'3382','exact_optimality':True,'complete_tree_nodes':proof['complete_tree_nodes'],'independent_second_engine_passed':True,'small_bruteforce_tests':proof['small_bruteforce_tests'],'primal_archive_manifest_verified':True,'dual_archive_manifest_verified':True,'numerical_solver_bound_scope':'Archived original COPT3216.3519470641572 only; not the exact3382 proof','elapsed_seconds':time.time()-t}
 if args.out:args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(receipt,indent=2)+'\n')
 print(json.dumps(receipt));return receipt
if __name__=='__main__':main()
