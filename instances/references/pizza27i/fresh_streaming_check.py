"""Exact, matrix-free checker for an explicitly supported linear MPS subset.

Standard library only. Memory O(rows + variables + serialized solution), not O(NZ).
Every matrix coefficient is parsed and consumed once, including coefficients
multiplied by zero. Unsupported/ambiguous syntax raises MPSFormatError.
"""
from fractions import Fraction
from pathlib import Path
import argparse,gzip,hashlib,json,math,re,time

ZERO=Fraction(0); ONE=Fraction(1); MINUS_ONE=Fraction(-1)
DECIMAL=re.compile(r'^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?$')
RATIONAL=re.compile(r'^[+-]?\d+/[1-9]\d*$')
class MPSFormatError(ValueError):pass

def number(token, rational=False):
    if not DECIMAL.fullmatch(token) and not (rational and RATIONAL.fullmatch(token)):
        raise MPSFormatError('Nonfinite or unsupported numeric literal: '+token)
    q=Fraction(token)
    return ZERO if not q else ONE if q==1 else MINUS_ONE if q==-1 else q

def hashed_lines(path):
    """Yield raw/decompressed byte lines; gzip CRC is checked by reading to EOF."""
    path=Path(path);opener=gzip.open if path.suffix.lower()=='.gz' else open
    with opener(path,'rb') as stream:
        yield from stream

def file_sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for block in iter(lambda:f.read(1<<20),b''):h.update(block)
    return h.hexdigest()

def file_stamp(path):
    s=Path(path).stat()
    return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)

def read_vector(path,rational=False):
    values={};headline=None;content_hash=hashlib.sha256()
    for line_no,raw in enumerate(hashed_lines(path),1):
        content_hash.update(raw);line=raw.decode('utf-8').strip()
        if not line or line.startswith('#'):continue
        p=line.split()
        if p[0]=='=obj=':
            if len(p)!=2 or headline is not None:raise MPSFormatError('Duplicate/malformed objective header')
            headline=number(p[1],rational);continue
        if line.lower().startswith('objective value:'):
            p=line.split(':',1)[1].split()
            if len(p)!=1:raise MPSFormatError('Malformed objective value header')
            q=number(p[0],rational)
            if headline is not None and q!=headline:raise MPSFormatError('Conflicting objective headers')
            headline=q;continue
        if len(p)!=2 or p[0] in values:raise MPSFormatError(f'Solution line {line_no}: malformed/duplicate variable')
        values[p[0]]=number(p[1],rational)
    return values,headline,content_hash.hexdigest()

def _as_float(value):
    try:v=float(value)
    except OverflowError:return None
    return v if math.isfinite(v) else None

def verify(model_path,solution_path,*,sparse=False,tolerance='1e-9',
           expected_model_sha256=None,expected_compressed_sha256=None,
           expected_solution_sha256=None,rational_solution=False,out=None,
           include_metadata=False):
    t0=time.time();tol=number(str(tolerance));model_stamp=file_stamp(model_path);solution_stamp=file_stamp(solution_path)
    if tol<0:raise ValueError('Negative tolerance')
    solution_file_hash=file_sha256(solution_path)
    if expected_solution_sha256 and solution_file_hash!=expected_solution_sha256.lower():raise MPSFormatError('Solution SHA256 mismatch')
    x,headline,solution_content_hash=read_vector(solution_path,rational_solution)
    if file_stamp(solution_path)!=solution_stamp:raise MPSFormatError('Solution changed during hashing/parsing')
    # row record: [sense, activity, rhs, range_or_None]
    rows={};variables={};bounds={};bound_fields={};bound_sets={};indicators={};section=None
    objective=None;requested_objective=None;sense='min';inside_integer=False
    current_column=None;current_rows=set();sections=set();rank=-1;ended=False
    raw_hash=hashlib.sha256();nz=0;explicit_zeros=0;line_no=0;pending_sense=False;pending_obj=False
    header_rank={'NAME':0,'OBJSENSE':1,'OBJNAME':2,'ROWS':3,'COLUMNS':4,'RHS':5,'RANGES':6,'BOUNDS':7,'INDICATORS':8,'ENDATA':9}
    def fail(message):raise MPSFormatError(f'MPS line {line_no}: {message}')
    def selected_set(kind,name):
        if kind in bound_sets and bound_sets[kind]!=name:fail('Multiple '+kind+' sets are unsupported')
        bound_sets[kind]=name
    def set_sense(token):
        nonlocal sense
        q=token.upper()
        if q not in ('MIN','MINIMIZE','MAX','MAXIMIZE'):fail('Unknown objective sense')
        sense='max' if q.startswith('MAX') else 'min'
    rhs_seen=set();range_seen=set()
    for line_no,raw in enumerate(hashed_lines(model_path),1):
        raw_hash.update(raw);line=raw.decode('latin1').rstrip('\r\n')
        if not line.strip() or line.startswith('*'):continue
        if ended:fail('Non-comment data after ENDATA')
        p=line.split()
        # Supported MPS trailing-comment form: field5 is a standalone '$'
        # after an explicit column name and one complete row/value pair.
        # Keep the untouched raw line in the model digest; never split names
        # containing '$', and do not silently accept comments in numeric fields.
        if section=='COLUMNS' and line[0].isspace() and len(p)>3 and p[3]=='$':
            p=p[:3]
        if not line[0].isspace():
            h=p[0]
            if h not in header_rank:fail('Unsupported section '+h)
            if pending_sense or pending_obj:fail('Missing section payload')
            if h in sections:fail('Duplicate section '+h)
            # OBJSENSE and OBJNAME may appear in either order before ROWS.
            hr=1 if h in ('OBJSENSE','OBJNAME') else header_rank[h]
            if hr<rank:fail('Unsupported section order')
            rank=hr;sections.add(h);section=h
            if inside_integer and h!='COLUMNS':fail('Unclosed INTORG marker')
            if h=='NAME':
                if len(p)>2:fail('Unsupported NAME extensions')
            elif h=='OBJSENSE':
                if len(p)==2:set_sense(p[1])
                elif len(p)==1:pending_sense=True
                else:fail('Malformed OBJSENSE')
            elif h=='OBJNAME':
                if len(p)==2:requested_objective=p[1]
                elif len(p)==1:pending_obj=True
                else:fail('Malformed OBJNAME')
            elif len(p)!=1:fail('Unexpected header payload')
            if h=='COLUMNS':
                if not rows:fail('No rows')
                free=[r for r,a in rows.items() if a[0]=='N']
                objective=free[0] if free else None
                if requested_objective is not None and requested_objective!=objective:fail('OBJNAME differs from first N row; cross-reader objective semantics are unsupported')
                if objective not in free:fail('Objective must name an N row')
            if h=='ENDATA':ended=True
            continue
        if pending_sense:
            if len(p)!=1:fail('Malformed OBJSENSE payload')
            set_sense(p[0]);pending_sense=False;continue
        if pending_obj:
            if len(p)!=1:fail('Malformed OBJNAME payload')
            requested_objective=p[0];pending_obj=False;continue
        if section=='ROWS':
            if len(p)!=2 or p[0] not in ('N','E','L','G') or p[1] in rows:fail('Unknown/duplicate/malformed row')
            rows[p[1]]=[p[0],ZERO,ZERO,None]
        elif section=='COLUMNS':
            if len(p)==3 and p[1].strip("'")=='MARKER':
                token=p[2].strip("'")
                if token=='INTORG' and not inside_integer:inside_integer=True
                elif token=='INTEND' and inside_integer:inside_integer=False
                else:fail('Nested/unmatched/unknown integer marker')
                current_column=None;current_rows=set();continue
            if len(p) not in (3,5):fail('Column must have explicit name and one/two row-value pairs')
            name=p[0]
            if name!=current_column:
                if name in variables:fail('Noncontiguous/repeated column block')
                variables[name]='I' if inside_integer else 'C';current_column=name;current_rows=set()
            for j in range(1,len(p),2):
                r=p[j]
                if r not in rows or r in current_rows:fail('Unknown row or duplicate coefficient in column '+name)
                current_rows.add(r);a=number(p[j+1]);nz+=int(bool(a));explicit_zeros+=int(not a)
                value=x.get(name,ZERO)
                if value and a:rows[r][1]+=a*value
        elif section in ('RHS','RANGES'):
            if len(p) not in (3,5):fail('Expected named set and one/two row-value pairs')
            selected_set(section,p[0]);seen=rhs_seen if section=='RHS' else range_seen
            for j in range(1,len(p),2):
                r=p[j]
                if r not in rows or r in seen:fail('Unknown/duplicate RHS or range row')
                if section=='RANGES' and rows[r][0]=='N':fail('Range on free/objective row')
                seen.add(r);rows[r][2 if section=='RHS' else 3]=number(p[j+1])
        elif section=='BOUNDS':
            if len(p)<3:fail('Malformed bound')
            kind,bs,name=p[:3];selected_set(section,bs)
            valued=kind in ('LO','UP','FX','LI','UI')
            if kind not in ('LO','UP','FX','FR','MI','PL','BV','LI','UI'):fail('Unsupported bound kind '+kind)
            if len(p)!=(4 if valued else 3) or name not in variables:fail('Malformed bound or unknown variable')
            v=number(p[3]) if valued else None
            if name not in bounds:bounds[name]=[ZERO,ONE if variables[name]=='I' else None,variables[name]];bound_fields[name]=0
            b=bounds[name];fields=bound_fields[name];changes=(1 if kind in ('LO','LI','MI') else 2 if kind in ('UP','UI','PL') else 3)
            if fields&changes:fail('Overriding/repeated bound side is not supported for '+name)
            bound_fields[name]=fields|changes
            if kind in ('LO','LI'):b[0]=v
            elif kind in ('UP','UI'):b[1]=v
            elif kind=='FX':b[:2]=[v,v]
            elif kind=='FR':b[:2]=[None,None]
            elif kind=='MI':b[0]=None
            elif kind=='PL':b[1]=None
            elif kind=='BV':b[:]=[ZERO,ONE,'B']
            if kind in ('LI','UI'):b[2]='I'
        elif section=='INDICATORS':
            if len(p)!=4 or p[0]!='IF' or p[3]not in ('0','1'):fail('Malformed indicator; expected IF row binary 0|1')
            _,r,n,trigger=p
            if r not in rows or rows[r][0]=='N' or r in indicators:fail('Unknown/free/duplicate indicator row')
            if n not in variables:fail('Unknown indicator variable')
            if rows[r][3]is not None:fail('Ranged indicator rows require a separate dialect audit')
            indicators[r]=(n,int(trigger))
        else:fail('Unexpected data in '+str(section))
    if not ended or not {'NAME','ROWS','COLUMNS','ENDATA'}<=sections:raise MPSFormatError('Missing mandatory section or ENDATA')
    raw_digest=raw_hash.hexdigest();compressed_digest=file_sha256(model_path)
    if file_stamp(model_path)!=model_stamp:raise MPSFormatError('MPS changed during hashing/parsing')
    if expected_model_sha256 and raw_digest!=expected_model_sha256.lower():raise MPSFormatError('Decompressed MPS SHA256 mismatch')
    if expected_compressed_sha256 and compressed_digest!=expected_compressed_sha256.lower():raise MPSFormatError('Compressed MPS SHA256 mismatch')
    unknown=[n for n in x if n not in variables]
    if unknown:raise MPSFormatError('Unknown solution variables: '+str(unknown[:10]))
    omitted=len(variables)-len(x)
    if omitted and not sparse:raise MPSFormatError(f'Incomplete solution: {omitted} omitted variables')
    maxima={'row':(ZERO,None),'bound':(ZERO,None),'integrality':(ZERO,None)};bad=[];meta_rows={};meta_variables={};integer_count=0
    def update(kind,q,name):
        if q>maxima[kind][0]:maxima[kind]=(q,name)
    for name,typ in variables.items():
        lo,hi,typ=bounds.get(name,(ZERO,ONE if typ=='I' else None,typ));value=x.get(name,ZERO)
        if hi is not None and hi<0 and not (bound_fields.get(name,0)&1):raise MPSFormatError('Negative upper bound without explicit lower bound is solver-dialect dependent: '+name)
        if variables[name]=='I' and bound_fields.get(name,0)&1 and not (bound_fields[name]&2):raise MPSFormatError('Marker integer with explicit lower bound but implicit upper bound requires native dialect audit: '+name)
        if typ=='B' and (lo!=0 or hi!=1):raise MPSFormatError('Modified BV bounds unsupported')
        update('bound',max(ZERO,lo-value if lo is not None else ZERO,value-hi if hi is not None else ZERO),name)
        if typ!='C':integer_count+=1;update('integrality',abs(value-round(value)),name)
        if include_metadata:meta_variables[name]={'lower':str(lo) if lo is not None else None,'upper':str(hi) if hi is not None else None,'type':typ}
    active_indicators=0
    for r,(n,trigger)in indicators.items():
        typ=variables[n];lo,hi,typ=bounds.get(n,(ZERO,ONE if typ=='I' else None,typ))
        if typ=='C' or lo is None or hi is None or not(ZERO<=lo<=hi<=ONE):raise MPSFormatError('Indicator trigger must have an explicitly supported integer binary domain: '+n)
        if x.get(n,ZERO)not in (ZERO,ONE):raise MPSFormatError('Indicator trigger must be exactly0 or1; canonicalize and recheck the whole model: '+n)
    for name,(typ,value,b,w) in rows.items():
        if typ=='N':continue
        active=True
        if name in indicators:
            n,trigger=indicators[name];active=x.get(n,ZERO)==trigger
            active_indicators+=int(active)
        lo=b if typ in ('G','E') else None;hi=b if typ in ('L','E') else None
        if w is not None:
            if typ=='L':lo=b-abs(w)
            elif typ=='G':hi=b+abs(w)
            elif w>=0:hi=b+w
            else:lo=b+w
        q=max(ZERO,lo-value if lo is not None else ZERO,value-hi if hi is not None else ZERO)if active else ZERO;update('row',q,name)
        if q>tol and len(bad)<20:bad.append({'name':name,'violation':str(q),'activity':str(value),'lower':str(lo) if lo is not None else None,'upper':str(hi) if hi is not None else None})
        if include_metadata:
            meta_rows[name]={'lower':str(lo) if lo is not None else None,'upper':str(hi) if hi is not None else None,'activity':str(value)}
            if name in indicators:meta_rows[name].update(indicator_variable=indicators[name][0],indicator_trigger=indicators[name][1],active=active)
    obj=rows[objective][1]-rows[objective][2];zero=all(v[0]==0 for v in maxima.values());report={'passed':all(v[0]<=tol for v in maxima.values()),'exact_zero':zero,'grade':'exact_rational' if zero else 'numerical','arithmetic':'Python Fraction from original decimal literals; no floating-point decision arithmetic','tolerance':str(tol),'objective_fraction':str(obj),'objective_float_display_only':_as_float(obj),'objective_sense':sense,'objective_row':objective,'objective_constant':str(-rows[objective][2]),'objective_headline':str(headline) if headline is not None else None,'headline_difference':str(obj-headline) if headline is not None else None,'max_violations':{k:{'fraction':str(v),'float_display_only':_as_float(v),'name':n} for k,(v,n) in maxima.items()},'violating_rows_sample':bad,'variables_checked':len(variables),'integer_variables_checked':integer_count,'rows_checked':sum(a[0]!='N' for a in rows.values()),'free_rows_ignored':[r for r,a in rows.items() if a[0]=='N' and r!=objective],'nonzero_coefficients_processed':nz,'explicit_zero_coefficients_processed':explicit_zeros,'ranges_checked':len(range_seen),'omitted_as_zero':omitted,'solution_mode':'sparse_omissions_zero' if sparse else 'complete','model_sha256':raw_digest,'compressed_model_sha256':compressed_digest,'solution_sha256':solution_file_hash,'decompressed_solution_sha256':solution_content_hash,'matrix_materialized':False,'memory_scope':'O(rows + variable names/domain exceptions + serialized solution); only current column row-name set is retained','elapsed_seconds':time.time()-t0}
    report.update(indicators_checked=len(indicators),active_indicators_checked=active_indicators,inactive_indicators_checked=len(indicators)-active_indicators,unconditional_rows_checked=report['rows_checked']-len(indicators),indicator_semantics='IF row b k: enforce the row iff the exactly binary serialized b equals k; inactive row coefficients still parsed and hashed.')
    if include_metadata:report['metadata']={'variables':meta_variables,'rows':meta_rows}
    if out:Path(out).write_text(json.dumps(report,indent=2))
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('model');p.add_argument('solution');p.add_argument('--out',required=True);p.add_argument('--sparse',action='store_true');p.add_argument('--tolerance',default='1e-9');p.add_argument('--expected-model-sha256');p.add_argument('--expected-compressed-sha256');p.add_argument('--expected-solution-sha256');p.add_argument('--rational-solution',action='store_true');a=p.parse_args()
    try:
        r=verify(a.model,a.solution,sparse=a.sparse,tolerance=a.tolerance,expected_model_sha256=a.expected_model_sha256,expected_compressed_sha256=a.expected_compressed_sha256,expected_solution_sha256=a.expected_solution_sha256,rational_solution=a.rational_solution,out=a.out);print(json.dumps({k:r[k] for k in ['passed','exact_zero','objective_fraction','objective_sense','model_sha256','elapsed_seconds']}));raise SystemExit(0 if r['passed'] else 2)
    except (MPSFormatError,OSError,EOFError) as e:
        error={'passed':False,'status':'parser_or_io_error','error':str(e)};Path(a.out).write_text(json.dumps(error,indent=2));print(json.dumps(error));raise SystemExit(3)
