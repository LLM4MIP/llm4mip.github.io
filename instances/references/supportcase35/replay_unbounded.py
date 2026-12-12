"""Portable exact replay for this frozen supportcase35 publication package.

Python 3 standard library only. Run from the package directory. Outputs go to
replay_output by default, leaving frozen reports and their manifest unchanged.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from fresh_streaming_check import verify

MODEL = 'da6e61781865b84b8c605e6d23f49f440a06f22aca5e38a78bf6cb9166cf5fc2'
COMPRESSED = 'caa88d02c7d522fc91c508242259637901d7fa404ca67e262b54563f7f8ef43d'
SOLUTION = '57b9cb720459a8daacb16ceb191a420ef1434e58a8104aed277118d75171b1b0'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', default='replay_output')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    model = root/'input/supportcase35.mps.gz'
    common = dict(expected_model_sha256=MODEL, expected_compressed_sha256=COMPRESSED)
    finite = verify(model, root/'solutions/finite_example.sol',
                    expected_solution_sha256=SOLUTION, **common,
                    out=out/'finite_example_validation.json')
    assert finite['passed'] and finite['exact_zero']
    assert finite['objective_fraction'] == '-715255740'
    zero = verify(model, root/'solutions/zero.sol', **common,
                  out=out/'zero_validation.json')
    assert zero['passed'] and zero['exact_zero'] and zero['objective_fraction'] == '0'
    result = subprocess.run([sys.executable, str(root/'scripts/supportcase35_dual_check_ray.py'),
                             str(model), str(out/'ray')], check=True,
                            capture_output=True, text=True)
    (out/'ray_console.log').write_text(result.stdout, encoding='utf-8')
    ray = json.loads((out/'ray/certificate.json').read_text())
    assert ray['passed'] and ray['model_sha256'] == MODEL
    assert ray['exact_objective_slope'] == '-35762787/50000000000000'
    public = []
    for i in range(1, 8):
        report = verify(model, root/f'input/public_solutions/{i}_supportcase35.sol.gz',
                        sparse=True, **common, out=out/f'public_{i}_validation.json')
        public.append({'id': i, 'passed': report['passed'], 'exact_zero': report['exact_zero'],
                       'objective_fraction': report['objective_fraction'],
                       'max_violations': report['max_violations']})
    assert [r['passed'] for r in public] == [True, False, True, True, True, False, True]
    summary = {'passed': True, 'conclusion': 'unbounded_below', 'infimum': '-infinity',
               'ordinary_gap': None, 'finite_example_is_optimal': False,
               'model_sha256': MODEL, 'compressed_sha256': COMPRESSED,
               'finite_example_sha256': SOLUTION, 'finite_example_objective': '-715255740',
               'exact_ray_slope': ray['exact_objective_slope'], 'public_audit': public,
               'solver_required': False,
               'replay_script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (out/'summary.json').write_text(json.dumps(summary, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: summary[k] for k in ('passed', 'conclusion', 'finite_example_objective')}))

if __name__ == '__main__':
    main()
