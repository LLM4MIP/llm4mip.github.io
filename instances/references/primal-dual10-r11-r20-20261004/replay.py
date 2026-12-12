"""Verify or materialize the immutable publication; no solver is needed."""
from __future__ import annotations
import argparse,gzip,hashlib,io,json,pathlib,shutil,tarfile,urllib.request
S=pathlib.Path(__file__).resolve().parent;REPO=S.parents[1]
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def hash_file(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
class Parts(io.RawIOBase):
 def __init__(self,paths):self.paths=iter(paths);self.file=None
 def readable(self):return True
 def read(self,n=-1):
  if n<0:
   chunks=[]
   while True:
    c=self.read(1024*1024)
    if not c:return b''.join(chunks)
    chunks.append(c)
  out=bytearray()
  while len(out)<n:
   if self.file is None:
    try:self.file=next(self.paths).open('rb')
    except StopIteration:break
   c=self.file.read(n-len(out))
   if c:out.extend(c)
   else:self.file.close();self.file=None
  return bytes(out)
 def close(self):
  if self.file is not None:self.file.close()
  super().close()
def safe_target(root,rel):
 p=pathlib.PurePosixPath(rel)
 if p.is_absolute() or '..' in p.parts or '\\' in rel or ':' in rel:raise ValueError('Unsafe evidence path: '+rel)
 target=(root/pathlib.Path(*p.parts)).resolve()
 if not target.is_relative_to(root.resolve()):raise ValueError('Evidence path leaves destination')
 return target
def bundle(folder,root=None):
 m=read(folder/'publication-manifest.json');paths=[];h=hashlib.sha256()
 for part in m['parts']:
  p=safe_target(folder,part['path']);assert p.stat().st_size==part['bytes'] and hash_file(p)==part['sha256'],p
  paths.append(p)
  with p.open('rb') as f:
   for c in iter(lambda:f.read(1024*1024),b''):h.update(c)
 assert h.hexdigest()==m['archive_sha256']
 expected={}
 for row in m['files']:
  ident=(row['sha256'],row['bytes'])
  if row['member'] in expected:assert expected[row['member']]==ident
  expected[row['member']]=ident
 seen=set()
 with Parts(paths) as stream,tarfile.open(fileobj=stream,mode='r|gz') as tf:
  for member in tf:
   assert member.isfile() and member.name in expected and member.name not in seen,member.name
   digest,size=expected[member.name];assert member.size==size;seen.add(member.name);f=tf.extractfile(member);hasher=hashlib.sha256();dest=None;out=None
   if root is not None:
    dest=safe_target(root,member.name)
    if dest.exists():assert hash_file(dest)==digest,('existing file conflict',dest)
    else:dest.parent.mkdir(parents=True,exist_ok=True);out=dest.open('wb')
   try:
    for chunk in iter(lambda:f.read(1024*1024),b''):
     hasher.update(chunk)
     if out:out.write(chunk)
   finally:
    if out:out.close()
   assert hasher.hexdigest()==digest,member.name
 assert seen==set(expected)
 if root is not None:
  for row in m['files']:
   src=safe_target(root,row['member']);dst=safe_target(root,row['source_path'])
   if dst.exists():assert hash_file(dst)==row['sha256'],('alias conflict',dst)
   else:dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
 return {'folder':folder.relative_to(REPO).as_posix(),'file_paths_checked':len(m['files']),'unique_members_checked':len(seen),'compressed_bytes':m['archive_bytes'],'omitted_count':len(m['omitted'])}
def get_source(name,root):
 p=read(REPO/'instances'/name/'input/provenance.json');target=root/'input'/f'{name}.mps.gz';target.parent.mkdir(parents=True,exist_ok=True)
 if not target.exists():
  req=urllib.request.Request(p['download_url'],headers={'User-Agent':'MIPLIB-research-replay/1'})
  with urllib.request.urlopen(req,timeout=120) as response,target.open('xb') as f:shutil.copyfileobj(response,f)
 assert hash_file(target)==p['compressed_sha256'],('source gzip identity mismatch',name)
 with gzip.open(target,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==p['uncompressed_sha256'],('source raw identity mismatch',name)
 return str(target)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('action',choices=['verify','materialize']);ap.add_argument('--instance',action='append');ap.add_argument('--root',type=pathlib.Path);ap.add_argument('--download-source',action='store_true');ap.add_argument('--report',type=pathlib.Path);args=ap.parse_args()
 data=read(S/'results.json');allrows=data['instances'];names=set(args.instance or [r['instance'] for r in allrows]);assert names<={r['instance'] for r in allrows},'Unknown instance'
 if args.action=='materialize':assert args.root is not None,'--root required';args.root.mkdir(parents=True,exist_ok=True)
 root=args.root.resolve() if args.action=='materialize' else None
 report={'passed':True,'scope':'Publication byte/identity replay; no fresh solve or mathematical certificate execution','bundles':[bundle(S/'shared',root)],'instances':[]}
 if (S/'replay-support/publication-manifest.json').exists():report['bundles'].append(bundle(S/'replay-support',root))
 for row in allrows:
  name=row['instance']
  if name not in names:continue
  folder=REPO/'instances'/name;report['bundles'].append(bundle(folder/'artifacts',root));raw=gzip.decompress((folder/'solutions/best.sol.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==row['solution_sha256'];val=read(folder/'solutions/validation.json');assert val['passed'];assert val['solution_sha256']==row['solution_sha256'];provenance=read(folder/'input/provenance.json');assert provenance['uncompressed_sha256']==row['source_model_sha256']
  rec={'instance':name,'selected_solution_hash_checked':True,'primal':row['primal'],'dual':row['dual'],'optimality_proven':row['optimality_proven']}
  if root is not None and args.download_source:rec['source_download_checked']=get_source(name,root)
  report['instances'].append(rec);print(json.dumps(rec),flush=True)
 if args.report:args.report.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'passed':True,'instances_checked':len(report['instances']),'file_paths_checked':sum(x['file_paths_checked'] for x in report['bundles'])}),flush=True)
if __name__=='__main__':main()
