"""Portable original-model feasibility replay; Python standard library only."""
from pathlib import Path
from fractions import Fraction
import argparse, hashlib, json, os, urllib.request
from stdlib_mps_check import verify

HERE = Path(__file__).resolve().parent

def main():
    if not __debug__:
        raise RuntimeError('Run without -O; assertion checks are required')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--model', type=Path, help='Existing original .mps.gz or .mps')
    p.add_argument('--download', action='store_true', help='Download official model to ignored .cache')
    p.add_argument('--output', type=Path, default=HERE/'verification_output/replay.json')
    args = p.parse_args()
    m = json.loads((HERE/'manifest.json').read_text())
    model = args.model
    if model is None:
        if not args.download:
            p.error('Supply --model PATH or explicitly request --download')
        model = HERE/'.cache/supportcase38.mps.gz'
        model.parent.mkdir(exist_ok=True)
        if not model.exists():
            temporary = model.with_suffix('.download')
            h = hashlib.sha256()
            with urllib.request.urlopen(m['model']['url'], timeout=120) as src, temporary.open('wb') as dst:
                while True:
                    block = src.read(1024*1024)
                    if not block: break
                    dst.write(block); h.update(block)
            if h.hexdigest() != m['model']['gzip_sha256']:
                raise ValueError('Downloaded compressed model SHA256 mismatch')
            os.replace(temporary, model)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    r = verify(model, HERE/'best.sol.gz', sparse=True, tolerance='1e-9',
        expected_model_sha256=m['model']['raw_sha256'],
        expected_compressed_sha256=m['model']['gzip_sha256'] if model.suffix.lower()=='.gz' else None,
        expected_solution_sha256=m['solution']['sha256'], out=args.output)
    assert r['passed'], 'Original model feasibility check failed'
    assert Fraction(r['objective_fraction']) == Fraction(m['solution']['objective_fraction'])
    for k,v in m['counts'].items(): assert r[k] == v, (k,r[k],v)
    assert r['objective_sense']=='min' and Fraction(r['objective_constant'])==0
    print(json.dumps({'passed':True,'objective_fraction':r['objective_fraction'],
        'scope':'Original-model feasibility at 1e-9; not a global optimality proof',
        'max_violations':r['max_violations'],'elapsed_seconds':r['elapsed_seconds']}, indent=2))

if __name__=='__main__': main()
