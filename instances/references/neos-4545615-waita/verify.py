"""Solver-free Waita publication verification; immutable inputs, isolated replay."""
import argparse,hashlib,json,os,pathlib,shutil,subprocess,sys,tempfile,time,zipfile,tarfile,stat
from fractions import Fraction as F
sys.dont_write_bytecode=True
ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'scripts'))
from archive_safety import relative,safe_extract,sha

def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def assemble(recipe,workspace):
    p=workspace/('research_'+recipe['role']+'.'+recipe['format'])
    with p.open('wb') as out:
        for name in recipe['parts']:
            with ROOT.joinpath(*relative(name).parts).open('rb') as src:shutil.copyfileobj(src,out)
    assert p.stat().st_size==recipe['bytes'] and sha(p)==recipe['sha256']
    return p

def inner_manifest(archive,recipe):
    # Extraction safety is checked independently even when only hashing primal members.
    if recipe['format']=='zip':
        z=zipfile.ZipFile(archive);items=z.infolist();names=[x.filename for x in items if not x.is_dir()]
        for x in items:relative(x.filename.rstrip('/'));assert not stat.S_ISLNK(x.external_attr>>16)
        read=z.read
    else:
        z=tarfile.open(archive,'r:gz');items=z.getmembers();names=[x.name for x in items if x.isfile()]
        for x in items:relative(x.name.rstrip('/'));assert x.isfile() or x.isdir()
        def read(name):return z.extractfile(name).read()
    try:
        assert len(names)==len({x.casefold()for x in names})
        mf=recipe['manifest'];data=json.loads(read(mf))
        if recipe.get('manifest_schema')=='root_dict':entries=[dict(v,path=k)for k,v in data.items()]
        else:entries=data[recipe.get('files_key','files')]
        pathkey=recipe.get('path_key','path');sizekey=recipe.get('size_key','bytes');hashkey=recipe.get('hash_key','sha256')
        assert len(entries)==len({e[pathkey].casefold() for e in entries})
        assert {e[pathkey]for e in entries}==set(names)-{mf}
        for e in entries:
            relative(e[pathkey]);b=read(e[pathkey]);assert len(b)==e[sizekey] and hashlib.sha256(b).hexdigest()==e[hashkey]
    finally:z.close()

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=pathlib.Path);ap.add_argument('--tmp-dir',type=pathlib.Path);args=ap.parse_args();started=time.time()
    if args.out:assert not args.out.resolve().is_relative_to(ROOT)
    mf=load(ROOT/'package_files.json');seen=set()
    for e in mf['files']:
        n=e['path'];p=ROOT.joinpath(*relative(n).parts);assert n.casefold() not in seen;seen.add(n.casefold());assert p.is_file()and not p.is_symlink()and p.stat().st_size==e['bytes']and sha(p)==e['sha256']
    actual={p.relative_to(ROOT).as_posix().casefold()for p in ROOT.rglob('*')if p.is_file()}
    assert actual==seen|{'package_files.json'}and not any(p.is_symlink()for p in ROOT.rglob('*'))
    row=load(ROOT/'reports/result-20261005.json');assert row['instance']=='neos-4545615-waita'and not row['comparison_eligible']
    from fresh_streaming_check import verify
    q=verify(ROOT/'input'/('neos-4545615-waita.mps.gz'),ROOT/'solution/best.sol.gz',rational_solution=True,tolerance='0',expected_model_sha256=row['source_model_sha256'])
    assert q['exact_zero']and q['omitted_as_zero']==0 and q['objective_fraction']==row['primal_exact']and q['decompressed_solution_sha256']==row['solution_sha256']
    recipes=load(ROOT/'reports/replay_recipe.json');steps=[]
    if args.tmp_dir:args.tmp_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='waita_publication_',dir=args.tmp_dir)as td:
        work=pathlib.Path(td);archives={}
        for role in ('primal','dual'):
            recipe=recipes[role];assert recipe['role']==role;archive=assemble(recipe,work);inner_manifest(archive,recipe);archives[role]=archive
        dest=work/'dual';dest.mkdir();safe_extract(archives['dual'],dest)
        env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',TMPDIR=str(work),TEMP=str(work),TMP=str(work))
        for command in recipes['dual']['commands']:
            script=dest.joinpath(*relative(command[0]).parts);bootstrap="import runpy,sys;sys.path.insert(0,sys.argv[1]);sys.argv=sys.argv[2:];runpy.run_path(sys.argv[0],run_name='__main__')";p=subprocess.run([sys.executable,'-B','-I','-c',bootstrap,str(script.parent),str(script),*command[1:]],cwd=dest,env=env,capture_output=True,text=True)
            assert p.returncode==0,{'command':command,'returncode':p.returncode,'stderr_tail':p.stderr[-2000:],'stdout_tail':p.stdout[-2000:]};steps.append({'command':command,'passed':True})
        D=dest/'results/neos-4545615-waita/dual'
        compact=load(D/'compact.validation.json');dp=load(D/'dp_exact.validation.json');network=load(D/'network_basis.validation.json');pricing=load(D/'price_lp.validation.json')
        assert compact['passed']and network['passed']and pricing['passed']and dp['passed']
        assert compact['original_sha256']==row['source_model_sha256']and compact['objective_lattice']=='1'
        assert compact['derived_sha256']==network['base_sha256']==pricing['base_sha256']==dp['compact_sha256']
        assert network['derived_sha256']==dp['network_sha256']
        bound=F(dp['bound_exact']);integer_bound=-(-bound.numerator//bound.denominator)
        assert integer_bound==dp['original_lattice1_ceiling']and F(integer_bound)==F(row['independent_exact_dual'])
        proof=load(dest.joinpath(*relative(recipes['dual']['replay_receipt']).parts))
        for key,val in recipes['dual']['replay_assertions'].items():assert proof[key]==val,(key,proof.get(key),val)
    primal=F(row['primal_exact']);dual=F(row['dual']);assert dual<=primal and F(row['gap_fraction'])==(primal-dual)/abs(primal)
    assert (row['conclusion']=='optimal')==(primal==F(integer_bound))
    receipt={'passed':True,'instance':row['instance'],'published':False,'solver_used':False,'manifest_sha256':sha(ROOT/'package_files.json'),'published_files_checked':len(mf['files']),'original_primal_exact':str(primal),'solution_sha256':row['solution_sha256'],'source_model_sha256':row['source_model_sha256'],'independent_exact_dual':str(integer_bound),'unrounded_dp_bound_exact':str(bound),'primal_archive_manifest_verified':True,'dual_archive_manifest_verified':True,'exact_replay_steps':steps,'numerical_solver_bound_recomputed':False,'elapsed_seconds':time.time()-started}
    if args.out:args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt));return receipt
if __name__=='__main__':main()
