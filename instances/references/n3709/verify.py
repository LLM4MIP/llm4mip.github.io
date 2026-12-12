"""Portable entry point. Verify fixed package bytes, then replay primal and dual."""
import pathlib,json,hashlib,runpy
P=pathlib.Path(__file__).resolve().parent
manifest=P/'package_files.json'
if manifest.exists():
 for entry in json.loads(manifest.read_text())['files']:
  f=P/entry['path'];assert f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()==entry['sha256'],entry['path']
import sys
sys.path.insert(0,str(P/'scripts'))
runpy.run_path(str(P/'scripts/replay.py'),run_name='__main__')
