"""Exact original flow/degree projection audit; standard library only."""
import argparse,collections,json
from pathlib import Path
from xmas10_primal_check import read_mps

def audit(model,out):
    d=read_mps(model)
    assert d['sense']=='min' and not d['ranges'] and d['rhs'].get(d['obj'],0)==0
    assert set(d['cols'])=={f'C{i}'for i in range(8100)}
    rows={r:{}for r,s in d['rows'].items()if s!='N'}
    for n,col in d['cols'].items():
        i=int(n[1:]);lo,hi=d['bounds'][n]
        assert col.get(d['obj'],0)==(-1 if i<900 else 0)
        if i<900:assert d['types'][n]=='I' and lo in(0,1) and hi in(0,1)
        else:assert d['types'][n]=='C' and lo==0 and hi in(0,513)
        for r,a in col.items():
            if r!=d['obj'] and a:rows[r][i]=a
    lookup={(d['rows'][r],d['rhs'].get(r,0),tuple(sorted(co.items())))for r,co in rows.items()}
    def need(s,b,co):assert(s,b,tuple(sorted(co.items())))in lookup,(s,b,co)
    def adjacent(i):
        r,c=divmod(i,30)
        return([i-30]if r else[])+([i+30]if r<29 else[])+([i-1]if c else[])+([i+1]if c<29 else[])
    classes=collections.Counter();arcs={};zeros=set()
    for i in range(900):
        if i in(0,899):
            assert d['bounds'][f'C{i}']==[1,1];need('E',1,{j:1 for j in adjacent(i)})
        else:
            need('L',4,{i:2,**{j:1 for j in adjacent(i)}})
            need('G',0,{i:-2,**{j:1 for j in adjacent(i)}})
        pos=[900*(k+1)+i for k in range(4)];neg=[900*(k+5)+i for k in range(4)]
        need('L',0,{i:-1026,**{j:1 for j in pos+neg}})
        if i not in(0,899):
            need('G',-512,{i:-513,**{j:1 for j in pos},**{j:-1 for j in neg}})
            need('L',514,{i:513,**{j:1 for j in pos},**{j:-1 for j in neg}})
    need('E',1,{900*(k+1)+899:1 for k in range(4)})
    for r,co in rows.items():
        s=d['rows'][r];b=d['rhs'].get(r,0);family=None
        if all(i<900 for i in co):family='binary'
        elif all(i>=900 for i in co) and s=='E' and b==0:
            if len(co)==1 and list(co.values())==[1]:zeros.update(co);family='boundary'
            elif len(co)==2 and sorted(co.values())==[-1,1]:
                inc=[i for i in co if 900<=i<4500];outflow=[i for i in co if 4500<=i<8100]
                assert len(inc)==len(outflow)==1
                u,v=outflow[0]%900,inc[0]%900
                assert v in adjacent(u) and (u,v)not in arcs
                arcs[u,v]=(outflow[0],inc[0]);family='link'
        elif s=='E' and b==1 and co=={900*(k+1)+899:1 for k in range(4)}:family='terminal'
        if family is None:
            nodes=[i for i in co if i<900];assert len(nodes)==1
            i=nodes[0];pos=[900*(k+1)+i for k in range(4)];neg=[900*(k+5)+i for k in range(4)]
            if s=='L'and b==0 and co=={i:-1026,**{j:1 for j in pos+neg}}:family='activation'
            elif i not in(0,899) and s=='G'and b==-512 and co=={i:-513,**{j:1 for j in pos},**{j:-1 for j in neg}}:family='balance_lower'
            elif i not in(0,899) and s=='L'and b==514 and co=={i:513,**{j:1 for j in pos},**{j:-1 for j in neg}}:family='balance_upper'
        assert family is not None,r
        classes[family]+=1
    assert dict(classes)=={'link':3480,'boundary':240,'binary':2663,'activation':900,'balance_lower':898,'balance_upper':898,'terminal':1},dict(classes)
    assert set(arcs)=={(u,v)for u in range(900)for v in adjacent(u)}
    seen=set()
    for (u,v),ids in arcs.items():
        assert not(seen&set(ids));seen.update(ids)
        if d['bounds'][f'C{u}'][1] and d['bounds'][f'C{v}'][1]:
            assert all(d['bounds'][f'C{i}']==[0,513]for i in ids)
    assert not(seen&zeros) and seen|zeros==set(range(900,8100))
    report={'passed':True,'source_model_sha256':d['model_sha256'],'all_original_row_families':dict(classes),
            'all_grid_directed_arcs_checked':len(arcs),'all_active_edge_domains_allow_balanced_lift':True,
            'objective':'negative selected node count; odd integer',
            'proof':'Degree rows force endpoint path plus possible cycles. Positive internal net flow consumption and zero flow at unselected nodes rule out separate cycles. For reverse direction, balanced edge flow K-i and one equal circulation on the final edge satisfies every audited flow family for odd L=2K+1<=899. Each original restriction to a strip is a forest.'}
    Path(out).write_text(json.dumps(report,indent=2)+'\n')
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('model');p.add_argument('out');a=p.parse_args();audit(a.model,a.out)
