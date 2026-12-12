"""Exhaustive original row-family audit; no numerical optimization."""
import pathlib,json,collections,hashlib,os
if os.name=='nt':
 import ctypes
 ctypes.windll.kernel32.SetProcessAffinityMask.argtypes=[ctypes.c_void_p,ctypes.c_size_t]
 assert ctypes.windll.kernel32.SetProcessAffinityMask(ctypes.c_void_p(-1),64)
R=pathlib.Path(__file__).resolve().parents[1];D=R/'results/xmas10/dual';s=json.loads((D/'model_structure.json').read_text());classes=collections.defaultdict(list);unclassified=[]
from xmas10_primal_check import read_mps
from fractions import Fraction
raw=read_mps(R/'input/xmas10/xmas10.mps.gz');assert raw['sense']=='min'and not raw['ranges']and raw['rhs'].get(raw['obj'],0)==0
exactrows={r:{}for r,kind in raw['rows'].items()if kind!='N'}
for n,col in raw['cols'].items():
 for r,a in col.items():
  if r!=raw['obj']and a:exactrows[r][n]=a
assert len(exactrows)==len(s['rows'])
for row in s['rows']:
 n=row['name'];assert {'L':'<','G':'>','E':'='}[raw['rows'][n]]==row['sense'];assert raw['rhs'].get(n,0)==Fraction(str(row['rhs']));assert exactrows[n]=={v:Fraction(str(a))for v,a in row['coefficients'].items()if a}
for v in s['variables']:
 n=v['name'];assert raw['cols'][n].get(raw['obj'],0)==Fraction(str(v['obj']));lo,hi=raw['bounds'][n];assert lo==Fraction(str(v['lb'])) and hi==Fraction(str(v['ub']));assert (raw['types'][n]=='C')==(v['type']=='C')
for row in s['rows']:
 co={int(n[1:]):a for n,a in row['coefficients'].items()};sense=row['sense'];rhs=row['rhs'];family=None
 if all(i<900 for i in co):family='binary_projection'
 elif all(i>=900 for i in co)and sense=='=' and rhs==0:
  if len(co)==2 and sorted(co.values())==[-1,1]:family='directed_flow_link'
  elif len(co)==1 and list(co.values())==[1]:family='boundary_zero'
 elif sense=='=' and rhs==1 and co=={900*(k+1)+899:1 for k in range(4)}:family='terminal_incoming'
 if family is None:
  bins=[i for i in co if i<900]
  if len(bins)==1:
   i=bins[0];pos=[900*(k+1)+i for k in range(4)];neg=[900*(k+5)+i for k in range(4)]
   if sense=='<'and rhs==0 and co=={i:-1026,**{j:1 for j in pos+neg}}:family='incident_activation'
   if i not in(0,899)and sense=='>'and rhs==-512 and co=={i:-513,**{j:1 for j in pos},**{j:-1 for j in neg}}:family='internal_balance_lower'
   if i not in(0,899)and sense=='<'and rhs==514 and co=={i:513,**{j:1 for j in pos},**{j:-1 for j in neg}}:family='internal_balance_upper'
 if family:classes[family].append(row['name'])
 else:unclassified.append(row)
expected={'binary_projection':2663,'directed_flow_link':3480,'boundary_zero':240,'terminal_incoming':1,'incident_activation':900,'internal_balance_lower':898,'internal_balance_upper':898};counts={k:len(v)for k,v in classes.items()};assert not unclassified,unclassified[:2];assert counts==expected,counts;assert sum(counts.values())==len(s['rows'])==9080
proof='Forward: degree and all positive internal net consumptions force one induced0-to899path. Reverse: for odd L=2K+1>1, orient path vertices p_0...p_(2K). On edge i=0...2K-1 assign forward max(K-i,0), backward max(i-K,0), and add1 to both directions on the last edge. Then each internal vertex net incoming-outgoing=1, terminal incoming=1. L<=899 implies K<=449, all individual flows<=449 and internal incident sum<=897, terminal<=450, source<=449, hence original flow capacities513 and incident caps1026 hold. Unselected nodes incident0, and their relaxed balance bounds contain0. All boundary and blocked-edge flows0. Edge copies agree. Node-only original rows are retained. Domain audit separately verifies every active directed-edge copy domain[0,513]. Thus connected projected paths lift to original points; L<=513 is not required.'
rec={'passed':True,'counts':counts,'row_families':dict(classes),'unclassified':unclassified,'original_row_count':9080,'structure_sha256':hashlib.sha256((D/'model_structure.json').read_bytes()).hexdigest(),'source_model_sha256':json.loads((D/'projection_source_audit.json').read_text())['source_model_sha256'],'proof':proof};(D/'equivalence_full_row_audit.json').write_text(json.dumps(rec,indent=2));print(json.dumps({'passed':True,'counts':counts}))
