if not __debug__:
 raise RuntimeError('Run without -O; assertion checks are required')
from pathlib import Path
import hashlib,json,subprocess,sys
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'scripts'))
from fresh_streaming_check import verify
for rec in json.loads((R/'reports/primal_manifest.json').read_text())['files']:
 assert hashlib.sha256((R/rec['path']).read_bytes()).hexdigest()==rec['sha256'],rec['path']
(R/'verification_output').mkdir(exist_ok=True)
c=verify(R/'input/neos-1423785.mps.gz',R/'solutions/best.sol',out=R/'verification_output/primal_replayed.json')
assert c['passed']
assert c['objective_fraction']==json.loads((R/'reports/primal_validation.json').read_text())['objective_fraction']
print(json.dumps({'primal_passed':True,'primal':c['objective_float_display_only'],'exact_zero':c['exact_zero'],'global_optimality_reproved':False}))
if '--primal-only' not in sys.argv:
 subprocess.run([sys.executable,str(R/'dual/replay.py'),'--model',str(R/'input/neos-1423785.mps.gz')],check=True,cwd=R)
