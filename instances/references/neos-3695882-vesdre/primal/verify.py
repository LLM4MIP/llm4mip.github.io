"""Portable exact original-MPS primal replay; Python standard library only."""
from pathlib import Path
import argparse,json,hashlib,urllib.request
from stdlib_mps_check import verify

def main():
 if not __debug__:raise RuntimeError('Run without -O; assertion checks are required')
 root=Path(__file__).resolve().parent;p=argparse.ArgumentParser();p.add_argument('--model',type=Path);p.add_argument('--download',action='store_true');p.add_argument('--official',action='store_true');p.add_argument('--output',type=Path,default=root/'verification_output');a=p.parse_args();m=json.loads((root/'manifest.json').read_text());s=json.loads((root/'source.json').read_text());a.output.mkdir(parents=True,exist_ok=True)
 model=a.model or root.parent/'input'/s['model_file']
 if not model.exists():
  if not a.download:raise RuntimeError('Provide --model MODEL.mps.gz or --download')
  model.parent.mkdir(parents=True,exist_ok=True);urllib.request.urlretrieve(s['model_url'],model)
 c=verify(model,root/'best.sol',expected_model_sha256=m['model_sha256'],expected_compressed_sha256=m['compressed_sha256'],expected_solution_sha256=m['solution_sha256'],out=a.output/'primal_check.json')
 assert c['passed']and c['exact_zero'];assert c['objective_fraction']==m['expected_objective_fraction']
 if a.official:
  audit={}
  for item in s['solutions']:
   path=a.output/item['file']
   if not path.exists():
    if not a.download:raise RuntimeError('Official vectors require --download or existing files in output directory')
    urllib.request.urlretrieve(item['url'],path)
   assert hashlib.sha256(path.read_bytes()).hexdigest()==item['sha256']
   q=verify(model,path,sparse=True,expected_model_sha256=m['model_sha256'],out=a.output/(item['file']+'.check.json'));audit[item['file']]={'passed':q['passed'],'objective_fraction':q['objective_fraction'],'max_violations':q['max_violations']}
   official_id=int(item['file'].split('_',1)[0]);expected=json.loads((root/'reports'/f'official_{official_id}_validation.json').read_text());assert q['passed']==expected['passed'];assert q['objective_fraction']==expected['objective_fraction']
   for key in ['row','bound','integrality']:assert q['max_violations'][key]['fraction']==expected['max_violations'][key]['fraction']
  (a.output/'official_checks.json').write_text(json.dumps(audit,indent=2))
 print(json.dumps({'passed':True,'exact_zero':c['exact_zero'],'objective_fraction':c['objective_fraction'],'scope':'Original-model primal feasibility only; does not assert optimality'},indent=2))
if __name__=='__main__':main()
