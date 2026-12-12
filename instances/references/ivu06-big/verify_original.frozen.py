"""Independent streaming MPS checker including IF indicator activation.
Numerical arithmetic; omitted entries are zero. Unsupported features fail.
"""
from pathlib import Path
from array import array
import gzip,json,math,hashlib,sys,time

def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def mps_tokens(line):
 tokens=line.split()
 for k,token in enumerate(tokens):
  if token.startswith('$'):return tokens[:k]
 return tokens

def check(model,sol):
 start=time.time();values={}
 with (gzip.open(sol,'rt') if str(sol).endswith('.gz') else open(sol)) as f:
  for line in f:
   z=line.split()
   if not z or z[0].startswith('#') or z[0]=='=obj=':continue
   if z[:2]==['objective','value:']:continue
   assert len(z)==2 and z[0] not in values,z[:1];v=float(z[1]);assert math.isfinite(v);values[z[0]]=v
 unseen=set(values);rows={};sense=bytearray();act=array('d');comp=array('d');rhs=array('d');ranges={};domains={};integer=set();indicators={};section=None;obj=None;objective=0.;objcomp=0.;objrhs=0.;lastvar=None;ncols=0;nnz=0;intmode=False;sets={};explicit_upper=set();objective_sense='MIN'
 def add(k,v):
  old=act[k];new=old+v;comp[k]+=((old-new)+v) if abs(old)>=abs(v) else ((v-new)+old);act[k]=new
 with gzip.open(model,'rt',encoding='latin1') as f:
  for line in f:
   if not line.strip() or line.startswith('*'):continue
   z=mps_tokens(line)
   if not z:continue
   if section=='OBJSENSE' and z[0] in ['MIN','MAX','MINIMIZE','MAXIMIZE']:
    objective_sense='MAX' if z[0].startswith('MAX') else 'MIN';continue
   if not line[0].isspace():
    name=z[0]
    if name=='ENDATA':break
    if name in ['NAME','ROWS','COLUMNS','RHS','RANGES','BOUNDS','OBJSENSE','INDICATORS']:section=name;continue
    raise ValueError('Unsupported MPS section '+name)
   if section=='NAME':continue
   if section=='ROWS':
    typ,name=z;assert typ in 'NLEG'
    if typ=='N':assert obj is None;obj=name;continue
    assert name not in rows;rows[name]=len(sense);sense.append(ord(typ));act.append(0);comp.append(0);rhs.append(0)
   elif section=='COLUMNS':
    if len(z)>1 and 'MARKER' in z[1]:intmode='INTORG' in z[-1];continue
    name=z[0]
    if name!=lastvar:
     ncols+=1;lastvar=name;unseen.discard(name)
     if intmode:integer.add(name)
    assert len(z) in [3,5]
    val=values.get(name,0.)
    for j in range(1,len(z),2):
     rr=z[j];cc=float(z[j+1]);assert math.isfinite(cc);nnz+=1
     if rr==obj:
      a=cc*val;new=objective+a;objcomp+=((objective-new)+a) if abs(objective)>=abs(a) else ((a-new)+objective);objective=new
     else:
      k=rows[rr]
      if val:add(k,cc*val)
   elif section in ['RHS','RANGES']:
    assert sets.setdefault(section,z[0])==z[0],'Multiple data sets unsupported'
    for j in range(1,len(z),2):
     rr=z[j];v=float(z[j+1]);assert math.isfinite(v)
     if section=='RHS':
      if rr==obj:objrhs=v
      else:rhs[rows[rr]]=v
     else:ranges[rows[rr]]=v
   elif section=='INDICATORS':
    assert len(z)==4 and z[0]=='IF',('Unsupported indicator syntax',z)
    _,rn,var,activation=z;assert rn in rows and activation in ['0','1'];k=rows[rn]
    assert k not in indicators,('Multiple activation conditions need a different audit',rn)
    assert var in integer,('Indicator controller must have a verified integral source domain',var)
    indicators[k]=(var,int(activation))
   elif section=='BOUNDS':
    typ,bs,name=z[:3];assert sets.setdefault('BOUNDS',bs)==bs
    if name not in domains:domains[name]=[0.,1. if name in integer else math.inf]
    d=domains[name];v=float(z[3]) if len(z)>3 else None
    if v is not None:assert math.isfinite(v)
    if typ=='LO':d[0]=v
    elif typ=='UP':d[1]=v;explicit_upper.add(name)
    elif typ=='FX':d[:]=[v,v];explicit_upper.add(name)
    elif typ=='FR':d[:]=[-math.inf,math.inf];explicit_upper.add(name)
    elif typ=='MI':d[0]=-math.inf
    elif typ=='PL':d[1]=math.inf;explicit_upper.add(name)
    elif typ=='BV':d[:]=[0.,1.];integer.add(name);explicit_upper.add(name)
    elif typ=='LI':
     d[0]=v;integer.add(name)
     if name not in explicit_upper:d[1]=math.inf
    elif typ=='UI':d[1]=v;integer.add(name);explicit_upper.add(name)
    else:raise ValueError('Unsupported bound '+typ)
 assert not unseen,('Unknown variables',list(unseen)[:3]);rv=0.;worst=None
 for k in range(len(sense)):
  if k in indicators:
   var,activation=indicators[k]
   if round(values.get(var,0.))!=activation:continue
  a=act[k]+comp[k];b=rhs[k];t=chr(sense[k]);lo=b if t in 'EG' else -math.inf;hi=b if t in 'EL' else math.inf
  assert math.isfinite(a),('Nonfinite row activity',k)
  if k in ranges:
   rr=ranges[k]
   if t=='L':lo=b-abs(rr)
   elif t=='G':hi=b+abs(rr)
   elif rr>=0:hi=b+rr
   else:lo=b+rr
  v=max(0,lo-a,a-hi)
  if v>rv:rv=v;worst=k
 bv=0.;iv=0.
 for name,v in values.items():
  lo,hi=domains.get(name,(0.,1. if name in integer else math.inf));bv=max(bv,lo-v,v-hi)
 for name,(lo,hi) in domains.items():
  if name not in values:bv=max(bv,lo,-hi)
 for name in integer:iv=max(iv,abs(values.get(name,0.)-round(values.get(name,0.))))
 assert math.isfinite(objective+objcomp-objrhs),'Nonfinite objective'
 ans={'passed':rv<=1e-6 and bv<=1e-6 and iv<=1e-5,'objective':objective+objcomp-objrhs,'objective_sense':objective_sense,'row_violation':rv,'bound_violation':bv,'integer_violation':iv,'rows':len(rows),'variables':ncols,'integer_variables':len(integer),'indicators':len(indicators),'active_indicators':sum(round(values.get(v,0.))==a for v,a in indicators.values()),'coefficient_entries_including_objective':nnz,'model_sha256':sha(model),'solution_sha256':sha(sol),'checker_sha256':sha(__file__),'row_tolerance':1e-6,'bound_tolerance':1e-6,'integrality_tolerance':1e-5,'arithmetic':'Float64 compensated streaming original MPS; numerical not rational','omitted_entries':'zero','wall_seconds':time.time()-start};return ans
if __name__=='__main__':
 r=check(sys.argv[1],sys.argv[2]);Path(sys.argv[3]).write_text(json.dumps(r,indent=2));print(json.dumps(r));sys.exit(0 if r['passed'] else 2)
