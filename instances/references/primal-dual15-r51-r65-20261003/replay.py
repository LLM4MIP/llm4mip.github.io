"""Verify and materialize published evidence without invoking a solver.

Use a server for --download-source: some original MIPLIB models are very large.
"""
import argparse, gzip, hashlib, io, json, shutil, sys, urllib.request
from pathlib import Path

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[1]

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()

def within(base, rel):
    p=(base/rel).resolve()
    if not p.is_relative_to(base.resolve()):raise ValueError('Path escapes root: '+rel)
    return p

def records(instance=None):
    data=json.loads((HERE/'results.json').read_text())
    for case in data['results']:
        if instance and case['instance']!=instance:continue
        manifest=REPO/case['manifest']
        yield case,json.loads(manifest.read_text())

def contents(r):
    parts=[within(REPO,p) for p in r['repository_parts']]
    if len(parts)!=1:raise ValueError('Unexpected multi-part entry')
    return gzip.open(parts[0],'rb') if r['gzip'] else parts[0].open('rb')

def verify(instance=None):
    checked={}; stored={}; cases=0; count=0
    for case,m in records(instance):
        cases+=1
        for r in m['shared']+m['included']:
            for p,digest in zip(r['repository_parts'],r['stored_sha256']):
                if p not in stored:stored[p]=sha(within(REPO,p))
                assert stored[p]==digest,(p,'stored hash mismatch')
            key=(tuple(r['repository_parts']),r['gzip'])
            if key not in checked:
                h=hashlib.sha256();size=0
                with contents(r) as f:
                    for b in iter(lambda:f.read(1024*1024),b''):h.update(b);size+=len(b)
                checked[key]=(h.hexdigest(),size)
            assert checked[key]==(r['sha256'],r['bytes']),(r['path'],'restored hash mismatch')
            count+=1
    return {'passed':True,'cases':cases,'evidence_entries':count,'unique_stored_files':len(stored),'optimization_calls':0,'scope':'Every published stored and restored byte hash; not a fresh mathematical proof or solver rerun'}

def materialize(root,instance,download):
    root=Path(root).resolve();root.mkdir(parents=True,exist_ok=True)
    shared=set()
    for case,m in records(instance):
        case_root=root if instance else root/m['label']
        for r in m['shared']+m['included']:
            key=(m['label'],r['path'])
            if key in shared:continue
            shared.add(key);p=within(case_root,r['path']);p.parent.mkdir(parents=True,exist_ok=True)
            if p.exists():
                assert sha(p)==r['sha256'],('Refusing to overwrite changed evidence',str(p))
                if r.get('executable'):p.chmod(p.stat().st_mode | 0o111)
                continue
            with contents(r) as f,p.open('wb') as out:shutil.copyfileobj(f,out)
            assert sha(p)==r['sha256'],str(p)
            if r.get('executable'):p.chmod(p.stat().st_mode | 0o111)
        if download:
            name=case['instance'];src=case_root/'inputs'/(name+'.mps.gz');src.parent.mkdir(exist_ok=True)
            if not src.exists():urllib.request.urlretrieve(case['source_url'],src)
            assert sha(src)==case['source_sha256'],('Original source checksum mismatch',str(src))
            for rel in ['instances/'+name+'/input/'+name+'.mps.gz','instances/'+name+'/input/original.mps.gz']:
                alias=within(case_root,rel);alias.parent.mkdir(parents=True,exist_ok=True)
                if not alias.exists():
                    try:alias.symlink_to(src)
                    except OSError:shutil.copyfile(src,alias)
        if case['instance']=='dlr2':
            # Dense archived SOL is not reconstructed. Use the exact zero-elision
            # witness explicitly; its historical SHA is intentionally different.
            print('DLR2: validate primal/best-sparse.sol; dense original SHA stays in historical receipts.',file=sys.stderr)
    return {'passed':True,'root':str(root),'materialized_entries':len(shared),'optimization_calls':0}

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('action',choices=['verify','materialize']);a.add_argument('--instance');a.add_argument('--root');a.add_argument('--download-source',action='store_true');a.add_argument('--report')
    args=a.parse_args()
    if args.action=='verify':r=verify(args.instance)
    else:
        if not args.root:a.error('materialize requires --root')
        r=materialize(args.root,args.instance,args.download_source)
    if args.report:Path(args.report).write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2))

if __name__=='__main__':main()
