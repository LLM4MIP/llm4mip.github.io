"""Replay published original-model primal evidence; optionally dual mappings.

Python standard library only. No optimizer or network access is used.
Exact feasibility does not certify the separately reported numerical duals.
"""
import argparse,gzip,hashlib,json,os,pathlib,subprocess,sys,tempfile,time,zipfile
from fractions import Fraction as F

R=pathlib.Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def digest(b):return hashlib.sha256(b).hexdigest()
def run(args,log,allow_failure=False):
 env=dict(os.environ,PYTHONUTF8='1')
 with log.open('w',encoding='utf-8') as stream:
  p=subprocess.run([sys.executable]+[str(x) for x in args],stdout=stream,stderr=subprocess.STDOUT,env=env)
 if not allow_failure:assert p.returncode==0,f'{args[0]}: see {log}'
 return p.returncode

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--dual',action='store_true');parser.add_argument('--hashes-only',action='store_true');args=parser.parse_args();begun=time.time()
 manifest=read(R/'manifest.json');count=0
 for name,entry in manifest['files'].items():
  p=(R/name).resolve();assert p.is_relative_to(R) and p.is_file(),name;raw=p.read_bytes();assert digest(raw)==entry['sha256'],name
  if 'decompressed_sha256' in entry:assert digest(gzip.decompress(raw))==entry['decompressed_sha256'],name
  count+=1
 if args.hashes_only:print(json.dumps({'passed':True,'hashed_files':count}));return
 output=R/'replay-output';output.mkdir(exist_ok=True);results=[];duals=[]
 with tempfile.TemporaryDirectory(prefix='mip-r29-r30-') as tmp:
  tmp=pathlib.Path(tmp)
  for row in read(R/'results.json')['results']:
   name=row['instance'];base=R/'instances'/name;p=base/'primal';model=base/'input'/f'{name}.mps.gz';assert digest(model.read_bytes())==row['model_sha256'];d=output/name;d.mkdir(exist_ok=True);work=tmp/name;work.mkdir();validated={}
   for label in ['baseline','final']:
    witness=work/(label+'.json');witness.write_bytes(gzip.decompress((p/(label+'.rational.json.gz')).read_bytes()));report=d/(label+'.json')
    run([p/'check_exact_original.py',model,witness,report],d/(label+'.log'));v=read(report);old=read(p/(label+'.exact-validation.json'))
    assert v['passed'] and v['max_row_violation']=='0' and v['max_bound_violation']=='0'
    assert v['model_sha256']==row['model_sha256'] and v['rational_witness_sha256']==old['rational_witness_sha256']
    assert F(v['objective_rational'])==F(old['objective_rational']);validated[label]=v
   solution=work/'best.sol';solution.write_bytes(gzip.decompress((p/'best.sol.gz').read_bytes()));assert digest(solution.read_bytes())==row['solution_sha256']
   report=d/'numerical.json';run([p/'check_original_fraction_tolerance.py',model,solution,report],d/'numerical.log');assert read(report)['passed'] and read(report)['integrality_violation_exact']=='0'
   gain=F(validated['baseline']['objective_rational'])-F(validated['final']['objective_rational']);assert gain>0 and gain==F(row['primal_improvement_exact'])
   original=read(work/'final.json');var='ID1' if name.startswith('snp') else 'C85887';assert var in original and F(original[var]).denominator==1
   mutant=dict(original);mutant[var]=str(F(mutant[var])+F(1,2));bad=work/'fractional.json';bad.write_text(json.dumps(mutant),encoding='utf-8');report=d/'fractional.json';run([p/'check_exact_original.py',model,bad,report],d/'fractional.log');assert not read(report)['passed']
   mutant=dict(original);del mutant[var];bad=work/'missing.json';bad.write_text(json.dumps(mutant),encoding='utf-8');assert run([p/'check_exact_original.py',model,bad,d/'missing.json'],d/'missing.log',True)!=0
   results.append({'instance':name,'exact_final':validated['final']['objective_rational'],'exact_improvement':str(gain),'exact_feasibility_passed':True,'numeric_solution_passed':True,'two_negative_controls_passed':True})
   if args.dual:
    archive=base/'dual'/('snp-mapping-bundle-v1.zip' if name.startswith('snp') else 'mologa-checked-evidence-v1.zip');target=work/'dual';target.mkdir()
    with zipfile.ZipFile(archive) as z:
     for n in z.namelist():assert not pathlib.PurePosixPath(n).is_absolute() and '..' not in pathlib.PurePosixPath(n).parts
     z.extractall(target)
    command=[target/'replay.py']+(['--negative'] if name.startswith('snp') else [])
    run(command,d/'dual.log');receipt=read(target/('replay_receipt.json' if name.startswith('snp') else 'replayed/receipt.json'));assert receipt['passed'];duals.append({'instance':name,'receipt':receipt,'scope':'SNP source mappings only; mologa source mappings and exact LP/MIR lower bound. Numerical MIP bounds are not exact certificates.'})
 receipt={'passed':True,'manifest_sha256':digest((R/'manifest.json').read_bytes()),'hashed_files':count,'primal':results,'dual':duals,'optimality_proved':False,'elapsed_seconds':time.time()-begun}
 (output/'receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');print(json.dumps(receipt),flush=True)

if __name__=='__main__':main()
