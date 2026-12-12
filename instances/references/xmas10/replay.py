"""Replay the fixed xmas10 primal and exact dual snapshot without a solver."""
import os
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
import argparse,hashlib,json,shutil,subprocess,sys
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='replay_output');p.add_argument('--cpu',type=int);a=p.parse_args()
    if a.cpu is not None:
        if os.name=='nt':
            import ctypes
            k=ctypes.WinDLL('kernel32',use_last_error=True);k.GetCurrentProcess.restype=ctypes.c_void_p;k.SetProcessAffinityMask.argtypes=[ctypes.c_void_p,ctypes.c_size_t]
            assert k.SetProcessAffinityMask(k.GetCurrentProcess(),1<<a.cpu)
        else:os.sched_setaffinity(0,{a.cpu})
    if not __debug__:raise RuntimeError('Do not use python -O: proof assertions are required.')
    import numpy
    root=Path(__file__).resolve().parents[1];out=Path(a.out).resolve();out.mkdir(parents=True,exist_ok=True)
    manifest=json.loads((root/'artifacts/manifest.json').read_text())
    for q in manifest['files']:
        b=(root/q['path']).read_bytes();assert len(b)==q['bytes']and hashlib.sha256(b).hexdigest()==q['sha256'],q['path']
    work=out/'workspace';assert not work.exists(),'Choose a fresh --out directory (workspace already exists).'
    (work/'scripts').mkdir(parents=True)
    for f in(root/'scripts').glob('*.py'):shutil.copyfile(f,work/'scripts'/f.name)
    def cp(src,dst):
        target=work/dst;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(root/src,target)
    cp('input/xmas10.mps.gz','input/xmas10/xmas10.mps.gz')
    cp('artifacts/node_relaxation.mps.gz','results/xmas10/dual/node_relaxation.mps.gz')
    cp('artifacts/window_patterns.json','results/xmas10/dual/window_cuts/patterns.json')
    cp('artifacts/window_support_cuts.json','results/xmas10/dual/pattern_stable/support_cuts.json')
    cp('artifacts/inherited515_certificate.npz','results/xmas10/dual/pattern_stable/best_certificate.npz')
    cp('artifacts/inherited515_meta.json','results/xmas10/dual/pattern_stable/best.json')
    cp('artifacts/exact507_certificate.npz','results/xmas10/dual/frozen_forest/best_certificate.npz')
    cp('artifacts/exact507_meta.json','results/xmas10/dual/frozen_forest/best.json')
    from xmas10_primal_check import read_mps,check
    from xmas_publication_path_replay import audit
    model=root/'input/xmas10.mps.gz';d=read_mps(model)
    path_report=audit(model,out/'path_projection_check.json')
    primal=check(d,root/'solutions/verified_primal_497.sol',out/'primal_check.json')
    assert primal['passed']and primal['exact_zero_violations']and primal['objective_fraction']=='-497'
    def run(script,args):
        res=subprocess.run([sys.executable,str(work/'scripts'/script),*args],capture_output=True,text=True)
        (out/(script+'.log')).write_text(res.stdout+'\n'+res.stderr)
        if res.returncode:raise RuntimeError('Replay failed: '+script+'; see log')
    run('xmas_dual_check_pattern.py',['pattern_stable'])
    inherited=json.loads((work/'results/xmas10/dual/pattern_stable/independent_check.json').read_text());assert inherited['passed']and inherited['exact_odd_global_bound']==-515
    run('xmas_dual_check_forest.py',['frozen_forest','forest_replay'])
    forest=json.loads((work/'results/xmas10/dual/forest_replay/check.json').read_text());assert forest['passed']and forest['exact_odd_global_bound']==-507
    for name,report in [('inherited515_check.json',inherited),('forest507_check.json',forest)]:
        (out/name).write_text(json.dumps(report,indent=2)+'\n')
    summary={'passed':True,'snapshot_status':'batch research frozen; fixed independently replayed snapshot',
             'verified_primal':-497,'exact_global_lower_bound':-507,'optimality_proved':False,'absolute_gap':10,'relative_gap':10/497,'gap_percent':1000/497,
             'exact_unrounded_bound':forest['exact_bound'],'source_model_sha256':d['model_sha256'],
             'certificate_sha256':forest['certificate_sha256'],'solution_sha256':primal['solution_sha256'],
             'all_primal_violations_exact_zero':True,'optimizer_used':False,'numpy_version':numpy.__version__,
             'transition_count':sum(q['transitions']for q in forest['stars']),
             'package_manifest_sha256':hashlib.sha256((root/'artifacts/manifest.json').read_bytes()).hexdigest()}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
