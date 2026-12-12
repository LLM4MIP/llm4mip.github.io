"""Verify final package hashes, exact original primal, and full exact dual DP."""
if not __debug__:raise RuntimeError('Run without -O; assertions are required')
import pathlib,json,hashlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parent
for name,record in json.loads((R/'package_files.json').read_text())['files'].items():
 p=(R/name).resolve();assert p.is_relative_to(R)and p.is_file();assert p.stat().st_size==record['bytes']and hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256'],name
subprocess.run([sys.executable,str(R/'primal/verify.py')],check=True)
subprocess.run([sys.executable,str(R/'dual/verify.py'),*sys.argv[1:]],check=True)
