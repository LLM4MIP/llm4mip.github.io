"""Offline standard-library feasibility, cut-validity and evidence-integrity replay."""
from pathlib import Path
from fractions import Fraction
import hashlib,json,runpy,time
from stdlib_mps_check import verify
HERE=Path(__file__).resolve().parent
def sha(p):
    h=hashlib.sha256()
    with p.open('rb')as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def main():
    if not __debug__:raise RuntimeError('Run without -O or -OO; assertions are required')
    started=time.time();m=json.loads((HERE/'manifest.json').read_text());out=HERE/'verification_output';out.mkdir(exist_ok=True)
    inventory=HERE/'package_files.json';integrity=False
    if inventory.exists():
        for n,r in json.loads(inventory.read_text())['files'].items():
            p=(HERE/n).resolve();assert p.is_relative_to(HERE);assert sha(p)==r['sha256'],n
        integrity=True
    checked=[]
    for s in m['solutions']:
        q=verify(HERE/m['model']['file'],HERE/s['file'],sparse=True,tolerance='1e-9',
            expected_model_sha256=m['model']['raw_sha256'],expected_compressed_sha256=m['model']['gzip_sha256'],
            expected_solution_sha256=s['sha256'],out=out/(s['file']+'.json'))
        assert q['passed']and q['objective_sense']=='min'and Fraction(q['objective_constant'])==0
        assert Fraction(q['objective_fraction'])==Fraction(s['objective_fraction'])
        for k,v in m['counts'].items():assert q[k]==v
        checked.append({'file':s['file'],'objective_fraction':q['objective_fraction'],'max_violations':q['max_violations']})
    public=verify(HERE/m['model']['file'],HERE/'input/4_gasprod1-1.sol.gz',sparse=True,tolerance='1e-9',
        expected_model_sha256=m['model']['raw_sha256'],expected_compressed_sha256=m['model']['gzip_sha256'],
        expected_solution_sha256='dfee2b0108d1fc88004a665ccfc16386456082d012e15e63d0a5b15c6c72581d',out=out/'public4.json')
    assert not public['passed'], 'Recorded public-vector tolerance discrepancy changed'
    for script in ['verify_stock_cuts.py','verify_logic_cuts.py']:runpy.run_path(str(HERE/script),run_name='__main__')
    base=HERE/'evidence/results/gasprod1-1';d=base/'dual';branches=[]
    identity=json.loads((HERE/'reports/branch_publication_identity.json').read_text())
    for kind,model in [('cp17',d/'count_partition_replay/le17/derived.mps'),('cp19',d/'count_partition_replay/ge19/derived.mps'),('gp18',base/'primal/gurobi_count18/model.mps')]:
        a=json.loads((d/(kind+'_independent_crosswalk.json')).read_text());assert a['passed']and a['model_sha256']==m['model']['raw_sha256']
        bridge=identity[kind];assert bridge['source_sha256']==a['saved_model_sha256']and sha(model)==bridge['public_sha256']and bridge['all_noncomment_tokens_identical']
        tokens='\n'.join(' '.join(l.split())for l in model.read_text(encoding='utf-8-sig').splitlines()if l.strip()and not l.lstrip().startswith('*')).encode()
        assert hashlib.sha256(tokens).hexdigest()==bridge['noncomment_mps_tokens_sha256']
        assert a['all_original_variables']==10920 and a['all_original_rows']==27695;branches.append(kind)
    lo=json.loads((d/'count_partition_replay/le17/result.json').read_text());hi=json.loads((d/'count_partition_replay/ge19/result.json').read_text());eq=json.loads((base/'primal/gurobi_count18/result.json').read_text())
    assert lo['status']==2 and lo['mode_count_partition']=={'sense':'le','value':17}
    assert hi['status']==1 and hi['mode_count_partition']=={'sense':'ge','value':19}
    assert eq['status']==2 and abs(eq['objective']-eq['restricted_bound'])<1e-8
    # Stock proof independently checks all168 selector domains are binary.
    # Thus the three disjoint count branches cover every original integer point.
    numeric_bound=min(eq['restricted_bound'],hi['raw_global_bound']);assert numeric_bound==m['numerical_global_bound']
    report={'passed':True,'package_hashes_checked':integrity,'solutions':checked,'public4_strict_passed':False,'exact_literal_cut_proofs_replayed':True,'three_branch_evidence_hashes_checked':branches,'recorded_numerical_global_bound':numeric_bound,'scope':'Feasibility and structural-cut proofs replayed in Fraction arithmetic; saved native model crosswalks and solver results checked for identity/coverage. Solver branch-and-bound optimality is numerical evidence and is not re-proved by this program.','elapsed_seconds':time.time()-started}
    (out/'replay.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
