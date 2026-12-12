"""Verify the full original-MPS -> CNF -> LRAT -> optimum -7 chain."""
import hashlib,sys
from pathlib import Path
from common import ROOT,dump,paths,verify
from graph_mps_audit import main as audit_original
from graph_sat_proof import encode,read_edges
from pysat.formula import CNF
from check_lrat_rup import check

def main():
    out=Path(__file__).parent/'graph-proof'
    audit_original()
    mps,sol=paths('graph40-80-1rand');cnf,_,_=encode(8,read_edges(mps))
    disk=CNF(from_file=str(out/'eight-cuts.cnf'))
    assert cnf.clauses==disk.clauses
    proof=check(out/'eight-cuts.cnf',out/'eight-cuts.lrat')
    feasible=verify(mps,sol,0)
    assert feasible['valid_at_tolerance'] and feasible['computed_objective']==-7
    result={'instance':'graph40-80-1rand','certified_optimum':-7,
            'original_mps_rows_checked':1050112,'cnf_rebuilt_from_original_graph':True,
            'lrat_certificate':proof,'incumbent_exact_validation':feasible,
            'proof_arithmetic':'integer and Boolean; original coefficients and solution are integral',
            'input_sha256':hashlib.sha256(mps.read_bytes()).hexdigest(),
            'cnf_sha256':hashlib.sha256((out/'eight-cuts.cnf').read_bytes()).hexdigest(),
            'lrat_sha256':hashlib.sha256((out/'eight-cuts.lrat').read_bytes()).hexdigest(),
            'solver_calls_in_verification':0}
    dump(out/'optimality-certificate.json',result)
    print('CERTIFIED ORIGINAL MPS OPTIMUM: -7',flush=True)

if __name__=='__main__':main()
