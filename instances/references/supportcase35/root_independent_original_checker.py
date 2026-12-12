"""Third independent direct-literal check of supportcase35's reported ray.

Reads only the fresh official MPS. No other parser or certificate is imported.
"""
import gzip,json,pathlib,hashlib
from fractions import Fraction as Q
R=pathlib.Path(__file__).resolve().parents[1];p=R/'input/supportcase35/supportcase35.mps.gz'
raw=gzip.decompress(p.read_bytes());sections=set();rows={};rhs={};bounds={};domains={};direction={x:Q(1) for x in ['x1459','x7818','x7838','x7858','x12199']};activity={};objective=None;sec=None;integer=False;coeffs={}
for line in raw.decode().splitlines():
    if not line.strip() or line.startswith('*'):continue
    fields=line.split()
    if not line[0].isspace():
        sec=fields[0];sections.add(sec)
        assert sec in {'NAME','ROWS','COLUMNS','RHS','BOUNDS','ENDATA'},sec
        continue
    if sec=='ROWS':
        kind,name=fields;rows[name]=kind
        if kind=='N':assert objective is None;objective=name
    elif sec=='COLUMNS':
        name=fields[0]
        if fields[1].strip("'")=='MARKER':integer=fields[2].strip("'")=='INTORG';continue
        bounds.setdefault(name,[Q(0),None]);domains.setdefault(name,'I' if integer else 'C')
        for row,val in zip(fields[1::2],fields[2::2]):
            if name in direction:
                activity[row]=activity.get(row,Q(0))+Q(val)
                coeffs.setdefault(name,{})[row]=str(Q(val))
    elif sec=='RHS':
        for row,val in zip(fields[1::2],fields[2::2]):assert row not in rhs;rhs[row]=Q(val)
    elif sec=='BOUNDS':
        kind,bs,name=fields[:3];v=Q(fields[3]) if len(fields)>3 else None
        if kind=='LO':bounds[name][0]=v
        elif kind=='UP':bounds[name][1]=v
        elif kind=='FX':bounds[name]=[v,v]
        elif kind=='BV':bounds[name]=[Q(0),Q(1)];domains[name]='B'
        elif kind=='FR':bounds[name]=[None,None]
        else:raise AssertionError(('unsupported bound',fields))
for name,(lo,hi) in bounds.items():
    assert lo is None or lo<=0,name
    assert hi is None or hi>=0,name
    if name in direction:assert domains[name]=='C' and hi is None,name
for row,kind in rows.items():
    if kind=='N':continue
    b=rhs.get(row,Q(0));assert (b==0 if kind=='E' else b>=0 if kind=='L' else b<=0),(row,b)
    assert activity.get(row,Q(0))==0,row
slope=activity[objective];assert slope==Q(-35762787,50000000000000) and slope<0
out={'passed':True,'conclusion':'unbounded_below','model_sha256':hashlib.sha256(raw).hexdigest(),'variables':len(bounds),'rows':len(rows)-1,'zero_base_feasible':True,'all_constraint_ray_activities_exactly_zero':True,'continuous_ray_support':list(direction),'objective_slope_fraction':str(slope),'columns':coeffs,'method':'Independent direct source-literal parser; no imported checker or result data','proof':'For every real t>=0, x=t*d obeys all source variable domains/bounds and all source rows. c*x=negative_slope*t plus the fixed objective constant, hence tends to minus infinity.'}
dest=R/'results/supportcase35/root_independent_ray_check.json';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
