"""Verify publication hashes, original exact primal, and multipart dual replay."""
import argparse,gzip,hashlib,json,os,pathlib,re,shutil,stat,subprocess,sys,tarfile,tempfile,time,zipfile
from fractions import Fraction as F
sys.dont_write_bytecode=True
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def relative(name):
    assert isinstance(name,str) and name and '\\' not in name and ':' not in name
    p=pathlib.PurePosixPath(name);assert not p.is_absolute() and all(x not in ('','.','..') for x in name.split('/'))
    for x in p.parts:
        assert x==x.rstrip(' .') and not re.search(r'[<>"|?*\x00-\x1f]',x)
        assert x.split('.')[0].upper() not in {'CON','PRN','AUX','NUL',*[f'COM{i}' for i in range(1,10)],*[f'LPT{i}' for i in range(1,10)]}
    return p
def safe_extract(archive,destination):
    destination=destination.resolve();seen=set()
    def target(name):
        name=name.rstrip('/');p=relative(name);key=str(p).casefold();assert key not in seen,'Duplicate/aliased archive path';seen.add(key)
        q=destination.joinpath(*p.parts);assert q.resolve().is_relative_to(destination);return q
    if archive.suffix=='.zip':
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                p=target(info.filename);assert not stat.S_ISLNK(info.external_attr>>16)
                if info.is_dir():p.mkdir(parents=True,exist_ok=True)
                else:
                    p.parent.mkdir(parents=True,exist_ok=True)
                    with z.open(info) as src,p.open('wb') as out:shutil.copyfileobj(src,out)
    else:
        with tarfile.open(archive,'r:gz') as z:
            for info in z:
                p=target(info.name);assert info.isdir() or info.isfile(),'Tar links/devices rejected'
                if info.isdir():p.mkdir(parents=True,exist_ok=True)
                else:
                    p.parent.mkdir(parents=True,exist_ok=True)
                    with z.extractfile(info) as src,p.open('wb') as out:shutil.copyfileobj(src,out)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=pathlib.Path);parser.add_argument('--tmp-dir',type=pathlib.Path);args=parser.parse_args();root=pathlib.Path(__file__).resolve().parent;start=time.time()
    if args.out:assert not args.out.resolve().is_relative_to(root),'Receipt must be outside the immutable publication directory'
    manifest=json.loads((root/'package_files.json').read_text());expected=set()
    for row in manifest['files']:
        p=root.joinpath(*relative(row['path']).parts);assert not p.is_symlink() and p.is_file();assert row['path'] not in expected;expected.add(row['path']);assert p.stat().st_size==row['bytes'] and sha(p)==row['sha256'],row['path']
    actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()};assert actual==expected|{'package_files.json'},'Unlisted or missing publication files'
    assert not any(p.is_symlink() for p in root.rglob('*'))
    sys.path.insert(0,str(root/'scripts'));from fresh_streaming_check import verify
    data=json.loads((root/'reports/result-20261005.json').read_text());check=verify(root/'input'/(data['instance']+'.mps.gz'),root/'solution/best.sol.gz',rational_solution=True,tolerance='0',expected_model_sha256=data['source_model_sha256'])
    assert check['exact_zero'] and check['objective_fraction']==data['primal_exact'] and check['decompressed_solution_sha256']==data['solution_sha256']
    # The sanitized primal archive has a new authoritative member manifest.
    with zipfile.ZipFile(root/'artifacts/research_primal.zip') as z:
        files=json.loads(z.read('PUBLICATION_FILES.json'))['files'];listed={e['path'] for e in files};assert listed=={x.filename for x in z.infolist() if not x.is_dir()}-{'PUBLICATION_FILES.json'}
        for e in files:
            b=z.read(e['path']);assert len(b)==e['bytes'] and hashlib.sha256(b).hexdigest()==e['sha256']
    recipe=json.loads((root/'reports/dual_replay_recipe.json').read_text());steps=[]
    if args.tmp_dir:args.tmp_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='lr1_publication_',dir=args.tmp_dir) as td:
        workspace=pathlib.Path(td);target=workspace/'evidence';target.mkdir();archive=workspace/'assembled.tar.gz';h=hashlib.sha256();total=0
        with archive.open('wb') as out:
            for name in recipe['archive_parts']:
                part=root.joinpath(*relative(name).parts)
                with part.open('rb') as src:
                    for chunk in iter(lambda:src.read(1024*1024),b''):out.write(chunk);h.update(chunk);total+=len(chunk)
        assert h.hexdigest()==recipe['archive_sha256'] and total==recipe['archive_bytes']
        safe_extract(archive,target);env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1';env['OMP_NUM_THREADS']='1';env['OPENBLAS_NUM_THREADS']='1';env['MKL_NUM_THREADS']='1';env['TMPDIR']=str(workspace)
        for command in recipe['commands']:
            script=target.joinpath(*relative(command[0]).parts);p=subprocess.run([sys.executable,'-B','-I',str(script),*command[1:]],cwd=target,env=env,capture_output=True,text=True)
            assert p.returncode==0,{'command':command,'returncode':p.returncode,'stdout_tail':p.stdout[-2000:],'stderr_tail':p.stderr[-2000:]};steps.append({'command':command,'passed':True})
        proof=json.loads(target.joinpath(*relative(recipe['proof_result']).parts).read_text());assert proof['all_passed'] and F(proof[recipe['proof_bound_key']])==F(recipe['independent_exact_bound'])
        full=json.loads((target/'results/lr1dr12vc10v70b-t360/dual/portable_replay_result.json').read_text());assert full['all_passed'] and full['solver_independent']
    receipt={'passed':True,'instance':data['instance'],'published':False,'solver_used':False,'manifest_sha256':sha(root/'package_files.json'),'published_files_checked':len(manifest['files']),'original_primal_exact':check['objective_fraction'],'independent_exact_dual':recipe['independent_exact_bound'],'strongest_exact_count_split_checked':True,'sanitized_primal_member_hashes_checked':True,'dual_public_archive_reassembly_verified':True,'exact_replay_steps':steps,'numerical_dual_recomputed':False,'elapsed_seconds':time.time()-start}
    if args.out:args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt));return receipt
if __name__=='__main__':main()
