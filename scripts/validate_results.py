"""Check consistency of the published catalogue and every downloadable result."""
from pathlib import Path
from collections import Counter
from decimal import Decimal, getcontext
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import hashlib,json,tarfile

ROOT=Path(__file__).resolve().parents[1]
getcontext().prec=100
def read(p): return json.loads((ROOT/p).read_text(encoding='utf-8'))

def main():
    rows=read('data/campaign-catalogue.json'); metrics=read('data/campaign-metrics.json')
    records=read('instances/instances.json'); download=read('downloads/results-217.json')
    assert len(rows)==len({r['instance'] for r in rows})==217
    assert download['rows']==rows and download['metrics']==metrics
    assert sum(r['primal_improvement'] for r in rows)==59
    assert sum(r['dual_improvement'] for r in rows)==136
    assert Counter(r['status'] for r in records)=={'optimal':49,'infeasible':2,'unbounded':1,'open':165}
    by_name={r['instance']:r for r in rows}
    details = ROOT / 'instances/details'
    assert {folder.name for folder in details.iterdir() if folder.is_dir()} == set(by_name)
    assert len(records) == len(by_name) and {r['instance'] for r in records} == set(by_name)
    frontend = (ROOT / 'instances/data.js').read_text(encoding='utf-8').strip()
    assert json.loads(frontend.removeprefix('window.INSTANCE_DATA=').removesuffix(';')) == records
    aggregate_files={}
    for record in records:
        row=by_name[record['instance']]
        assert (record['bestResult'],record['bestBound'])==(row['final_primal'],row['final_dual'])
        for flag,field in [('primalImprovement','primal_improvement'),('dualImprovement','dual_improvement')]:assert record[flag]==row[field]
        for result,baseline,gain,sign in [('final_primal','v36_primal','primal_gain',-1),('final_dual','copt10h_dual','dual_gain',1)]:
            if row[result] is not None and row[baseline] is not None and row[gain] is not None:
                a,b,c=(Decimal(row[k]) for k in [result,baseline,gain])
                # Rational values are serialized as finite decimal strings.
                rounding=max(abs(a),abs(b),abs(c),Decimal(1))*Decimal('1e-40')
                assert abs((a-b)*sign-c)<=rounding,row['instance']
        path=ROOT/'instances'/record['archive']
        assert path.stat().st_size==record['archiveBytes']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==record['archiveSha256']
        source_url=urlsplit(record['sourceUrl'])
        assert record['sourceUrl']==row['instance_evidence_url']
        assert source_url.scheme=='https' and source_url.netloc=='llm4mip.github.io'
        source=(ROOT/source_url.path[1:]).resolve()
        assert source.is_relative_to(ROOT)
        summary=ROOT/'instances'/record['summary']
        assert read(summary.parent / 'result.json') == row
        members = ['result.json', 'summary.md', source.name]
        evidence = summary.parent / 'EVIDENCE.md'
        if evidence.is_file():
            assert record['evidence'] == evidence.relative_to(ROOT / 'instances').as_posix()
            members.append(evidence.name)
        else:
            assert 'evidence' not in record
        with tarfile.open(path) as tar:
            base=row['instance']+'-findings/'
            assert set(tar.getnames()) == {base + f for f in ['LICENSE', *members]}
            assert record['includedFiles']==len(tar.getnames())
            assert json.load(tar.extractfile(base+'result.json'))==row
            assert tar.extractfile(base+source.name).read()==source.read_bytes()
            archive_summary=tar.extractfile(base+'summary.md').read().decode()
            link_label='[Source research record]('
            site_summary=summary.read_text(encoding='utf-8')
            target=site_summary.split(link_label,1)[1].split(')',1)[0]
            assert (summary.parent/target).resolve()==source
            assert archive_summary==site_summary.replace(link_label+target+')',link_label+source.name+')',1)
            if evidence.is_file():
                assert '[Evidence and reproduction notes](EVIDENCE.md)' in site_summary
                assert tar.extractfile(base + evidence.name).read().decode() == evidence.read_text(encoding='utf-8')
            for member in members:
                aggregate_files[f"instances/{row['instance']}/{member}"]=tar.extractfile(base+member).read()
    with tarfile.open(ROOT/'downloads/results-217.tar.gz') as tar:
        names=tar.getnames()
        assert set(names)==aggregate_files.keys() | {'LICENSE','results-217.json','results-217.csv'}
        assert json.load(tar.extractfile('results-217.json'))==download
        for member,expected in sorted(aggregate_files.items()):
            assert tar.extractfile(member).read()==expected, member
    class Links(HTMLParser):
        def __init__(self): super().__init__();self.links=[];self.ids=set()
        def handle_starttag(self,tag,attrs):
            self.links.extend(v for k,v in attrs if k in ('src','href') and v)
            self.ids.update(v for k,v in attrs if k=='id')
    pages = (
        'index.html', 'instances/index.html', 'skill/index.html', 'solver-replacement/index.html',
        'related-works/index.html', 'case-study/index.html', 'case-study/supportcase26.html', 'evidence/index.html',
    )
    for name in pages:
        path=ROOT/name;p=Links();p.feed(path.read_text(encoding='utf-8'))
        for link in p.links:
            url=urlsplit(link)
            if url.scheme or url.netloc:continue
            if not url.path:
                if url.fragment:assert unquote(url.fragment) in p.ids,(name,link)
                continue
            target=(path.parent/unquote(url.path)).resolve()
            assert target.exists(),(name,link)
    print(f"PASS: {len(records)} instance folders, {sum('evidence' in r for r in records)} evidence notes, results, download bundles, and local page links.")

if __name__=='__main__':main()
