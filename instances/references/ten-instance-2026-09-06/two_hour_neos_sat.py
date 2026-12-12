"""Exhaustive finite-domain truth-table CNF; independent of the CP encoding."""
import argparse,collections,hashlib,itertools,json,threading,time
from pathlib import Path
from pysat.formula import CNF,IDPool
from pysat.solvers import Solver
from common import dump,gp_read,integral,paths,provenance,row_terms,write_solution

def encode(out):
    m=gp_read('neos-3603137-hoteo');vs=m.getVars();rows=m.getConstrs()
    parent={v.VarName:v.VarName for v in vs}
    def find(n):
        while parent[n]!=n:parent[n]=parent[parent[n]];n=parent[n]
        return n
    def union(a,b):parent[find(a)]=find(b)
    terms={c.ConstrName:row_terms(m,c) for c in rows}
    for c in rows:
        t=terms[c.ConstrName]
        if c.Sense=='=' and c.RHS==0 and len(t)==2 and sorted(a for v,a in t)==[-1,1]:
            union(t[0][0].VarName,t[1][0].VarName)
    pairs=collections.defaultdict(dict)
    for c in rows:
        t=terms[c.ConstrName]
        if len(t)!=3:continue
        z=[v for v,a in t if a==-8 and v.VType in 'BI' and 0<=v.LB<=v.UB<=1]
        pos=[v for v,a in t if a==1];neg=[v for v,a in t if a==-1]
        if len(z)==len(pos)==len(neg)==1 and ((c.Sense=='>' and c.RHS==-8) or (c.Sense=='<' and c.RHS==-1)):
            pairs[z[0].VarName,pos[0].VarName,neg[0].VarName][c.Sense]=c.ConstrName
    aliases={};paired=0
    for (z,a,b),pair in pairs.items():
        if set(pair)!={'<','>'}:continue
        for n in [a,b]:
            v=m.getVarByName(n);assert v.VType in 'BI' and 1<=v.LB<=v.UB<=8
        key=find(a),find(b);paired+=1
        if key in aliases:union(z,aliases[key])
        else:aliases[key]=z
    assert paired==3744 and len(aliases)==1404
    groups=collections.defaultdict(list)
    for v in vs:groups[find(v.VarName)].append(v)
    ids=IDPool();cnf=CNF();domain={};lit={}
    for n,group in sorted(groups.items()):
        assert all(v.VType in 'BI' for v in group)
        lo=max(integral(v.LB) for v in group);hi=min(integral(v.UB) for v in group)
        assert 0<=lo<=hi<=8
        domain[n]=list(range(lo,hi+1))
        if lo==0 and hi==1:
            q=ids.id(('bool',n));lit[n,0]=-q;lit[n,1]=q
        else:
            qs=[ids.id(('value',n,a)) for a in domain[n]]
            for a,q in zip(domain[n],qs):lit[n,a]=q
            cnf.append(qs)
            for a,b in itertools.combinations(qs,2):cnf.append([-a,-b])
    seen_rows=set();row_mapping=[];assignments=0;forbidden=0
    for c in rows:
        coefficients=collections.defaultdict(int)
        for v,a in terms[c.ConstrName]:coefficients[find(v.VarName)]+=integral(a)
        t=tuple(sorted((n,a) for n,a in coefficients.items() if a))
        rhs=integral(c.RHS);key=(t,c.Sense,rhs)
        row_mapping.append({'row':c.ConstrName,'normalized':key})
        if key in seen_rows:continue
        seen_rows.add(key)
        for assignment in itertools.product(*(domain[n] for n,a in t)):
            total=sum(a*v for (n,a),v in zip(t,assignment));assignments+=1
            valid=total==rhs if c.Sense=='=' else total<=rhs if c.Sense=='<' else total>=rhs
            if not valid:
                cnf.append([-lit[n,v] for (n,a),v in zip(t,assignment)]);forbidden+=1
    # Deterministic deduplication only; no SAT presolve used by this translator.
    unique=sorted(set(tuple(sorted(c)) for c in cnf.clauses));cnf=CNF(from_clauses=unique)
    cnf.to_file(str(out/'model.cnf'))
    dump(out/'encoding-map.json',{'original_to_class':{v.VarName:find(v.VarName) for v in vs},
         'domains':domain,'value_literals':[[n,a,q] for (n,a),q in lit.items()], 'rows':row_mapping})
    audit={'original_rows':len(rows),'original_variables':len(vs),'contracted_classes':len(groups),
        'reified_pairs_audited':paired,'distinct_ordered_comparisons':len(aliases),
        'unique_normalized_rows':len(seen_rows),'row_assignments_enumerated':assignments,
        'forbidden_row_assignments':forbidden,'cnf_variables':cnf.nv,'cnf_clauses':len(cnf.clauses),
        'cnf_sha256':hashlib.sha256((out/'model.cnf').read_bytes()).hexdigest(),
        'equivalence':'Each forbidden finite-domain row assignment is excluded by one clause; exact-one domain clauses ensure that no other assignments exist. Only exact equalities and identical complete comparison pairs are contracted.'}
    dump(out/'reformulation-audit.json',audit)
    def extract(assignment):
        truth=set(assignment);chosen={}
        for n,values in domain.items():
            selected=[v for v in values if lit[n,v] in truth];assert len(selected)==1
            chosen[n]=selected[0]
        return {v.VarName:chosen[find(v.VarName)] for v in vs}
    return cnf,extract,audit

def main():
    p=argparse.ArgumentParser();p.add_argument('instance');p.add_argument('--seconds',type=float,default=7200);p.add_argument('--threads',type=int,default=1);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    assert a.instance=='neos-3603137-hoteo' and a.threads==1
    start=time.monotonic();out=a.output;out.mkdir(parents=True,exist_ok=True)
    result=provenance(a.instance,'finite-domain truth-table CNF / Glucose4 / DRAT',a.seconds,1)
    dump(out/'started.json',result);cnf,extract,audit=encode(out);print('CNF_AUDIT',audit,flush=True)
    with Solver(name='g4',bootstrap_with=cnf.clauses,with_proof=True) as s:
        timer=threading.Timer(max(.01,a.seconds-(time.monotonic()-start)),s.interrupt);timer.start()
        try:
            sat=s.solve_limited(expect_interrupt=True)
            result.update(status='SAT' if sat is True else 'UNSAT' if sat is False else 'UNKNOWN',statistics=s.accum_stats())
            if sat is True:
                values=extract(s.get_model());result['validation']=write_solution(out,paths(a.instance)[0],values,0)
                # Also check the saved integer point against original rows at zero tolerance.
                from common import verify
                exact=verify(paths(a.instance)[0],out/'candidate.sol',0)
                assert exact['valid_at_tolerance'];dump(out/'candidate.exact-validation.json',exact)
                result['candidate_objective']=0
            elif sat is False:
                proof=s.get_proof()
                with (out/'proof.drat').open('w') as f:
                    for line in proof:f.write(line+'\n')
                result['proof_lines']=len(proof);result['proof_requires_external_check']=True
        finally:timer.cancel()
    result['wall_seconds']=time.monotonic()-start
    result['proof_note']='UNSAT is not called strictly proved until both CNF translation and the DRAT/LRAT proof are independently checked.'
    dump(out/'result.json',result);print('FINAL_RESULT',result,flush=True)

if __name__=='__main__':main()
