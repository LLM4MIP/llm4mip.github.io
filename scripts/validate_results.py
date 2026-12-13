"""Check consistency of the published catalogue and every downloadable result."""
from pathlib import Path
from collections import Counter
from decimal import Decimal, getcontext
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import gzip,hashlib,json,tarfile,re

REFERENCE_URL = 'https://llm4mip.github.io/instances/references/'

ROOT=Path(__file__).resolve().parents[1]
getcontext().prec=100
def read(p): return json.loads((ROOT/p).read_text(encoding='utf-8'))

def check_solutions(record, row):
    name = row['instance']
    files = record.get('solutions', [])
    if row['primal_improvement']:
        assert files, name
    assert len(files) == len({file['path'] for file in files}), name
    for i, file in enumerate(files):
        suffix = {'SOL': 'sol.gz', 'Rational JSON': 'rational.json.gz'}[file['format']]
        if file.get('exactDecimal'):
            assert i > 0 and file['format'] == 'SOL', name
            suffix = 'exact.sol.gz'
        assert file['path'] == f'details/{name}/{name}.{suffix}'
        path = ROOT / 'instances' / file['path']
        assert path.stat().st_size == file['bytes'] > 0, name
        with gzip.open(path, 'rb') as stream:
            raw = stream.read()
        assert raw and hashlib.sha256(raw).hexdigest() == file['sha256'], name
        if i == 0 and row['selected_solution_sha256']:
            assert file['sha256'] == row['selected_solution_sha256'], name
        if file['format'] == 'Rational JSON':
            values = json.loads(raw)
            assert isinstance(values, dict) and values, name
            assert all(re.fullmatch(r'-?\d+(?:/[1-9]\d*)?', v) for v in values.values()), name

def main():
    rows=read('data/campaign-catalogue.json'); metrics=read('data/campaign-metrics.json')
    records=read('instances/instances.json'); download=read('downloads/results-217.json')
    assert len(rows)==len({r['instance'] for r in rows})==217
    assert download['rows']==rows and download['metrics']==metrics
    assert sum(r['primal_improvement'] for r in rows)==59
    available = sum(bool(record.get('solutions')) for record in records)
    assert available == 64
    assert f'Solution available ({available})' in (ROOT / 'instances/index.html').read_text(encoding='utf-8')
    assert sum(r['dual_improvement'] for r in rows)==136
    assert Counter(r['status'] for r in records)=={'optimal':49,'infeasible':2,'unbounded':1,'open':165}
    by_name={r['instance']:r for r in rows}
    details = ROOT / 'instances/details'
    assert {folder.name for folder in details.iterdir() if folder.is_dir()} == set(by_name)
    assert len(records) == len(by_name) and {r['instance'] for r in records} == set(by_name)
    frontend = (ROOT / 'instances/data.js').read_text(encoding='utf-8').strip()
    assert json.loads(frontend.removeprefix('window.INSTANCE_DATA=').removesuffix(';')) == records
    aggregate_files={}
    references=set()
    for record in records:
        row=by_name[record['instance']]
        check_solutions(record, row)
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
        extras = {}
        supplement = summary.parent / 'record.md'
        if supplement.is_file():
            extras[supplement.name] = supplement.read_text(encoding='utf-8').encode()
        if source.suffix == '.md':
            for log in re.findall(r'\]\((logs/[\w.-]+\.log)\)', source.read_text(encoding='utf-8')):
                extras[log] = (summary.parent / log).read_bytes()
        evidence = summary.parent / 'EVIDENCE.md'
        if evidence.is_file():
            assert record['evidence'] == evidence.relative_to(ROOT / 'instances').as_posix()
            members.append(evidence.name)
            text = evidence.read_text(encoding='utf-8')
            assert '](record.md)' in text if supplement.exists() else '](source.md)' in text
            for url in re.findall(r'\]\(([^)]+)\)', text):
                if url.startswith(REFERENCE_URL):
                    key = 'references/' + url.removeprefix(REFERENCE_URL)
                    script = ROOT / 'instances' / key
                    references.add(script)
                    extras[key] = script.read_bytes()
            members.extend(extras)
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
                assert tar.extractfile(base + evidence.name).read().decode() == text.replace(REFERENCE_URL, 'references/')
                for key, data in extras.items():
                    assert tar.extractfile(base + key).read() == data, key
            for member in members:
                aggregate_files[f"instances/{row['instance']}/{member}"]=tar.extractfile(base+member).read()
    assert references == {p for p in (ROOT / 'instances/references').rglob('*') if p.is_file()}
    with tarfile.open(ROOT/'downloads/results-217.tar.gz') as tar:
        names=tar.getnames()
        assert set(names)==aggregate_files.keys() | {'LICENSE','results-217.json','results-217.csv'}
        assert json.load(tar.extractfile('results-217.json'))==download
        for member,expected in sorted(aggregate_files.items()):
            assert tar.extractfile(member).read()==expected, member
    class Links(HTMLParser):
        def __init__(self): super().__init__();self.links=[];self.ids=set();self.downloads=[]
        def handle_starttag(self,tag,attrs):
            self.links.extend(v for k,v in attrs if k in ('src','href') and v)
            self.ids.update(v for k,v in attrs if k=='id')
            attr = dict(attrs)
            if tag == 'a' and 'download' in attr:
                href = attr.get('href', '')
                if href.endswith(('.sol.gz', '.rational.json.gz')):
                    self.downloads.append(href)
    pages = (
        'index.html', 'instances/index.html', 'skill/index.html', 'solver-replacement/index.html',
        'related-works/index.html', 'case-study/index.html', 'case-study/supportcase26.html',
        'case-study/allcolor58.html', 'evidence/index.html',
    )
    instance_pages = {}
    expected = {r['instance']: [Path(s['path']).name for s in r.get('solutions', [])] for r in records}
    actual = {p.relative_to(details) for p in details.glob('*/*.gz') if p.name.endswith(('.sol.gz', '.rational.json.gz'))}
    assert actual == {Path(name) / f for name, files in expected.items() for f in files}
    for path in details.glob('*/index.html'):
        page = Links()
        page.feed(path.read_text(encoding='utf-8'))
        assert page.downloads == expected[path.parent.name], path
        assert {'summary', 'evidence'} <= page.ids and {'source','record'} & page.ids, path
        instance_pages[path] = page
    assert len(instance_pages) == len(records)
    for name in (*pages, *instance_pages):
        path=ROOT/name;p=Links();p.feed(path.read_text(encoding='utf-8'))
        for link in p.links:
            url=urlsplit(link)
            if path in instance_pages:
                assert url.hostname not in {'github.com','raw.githubusercontent.com'}, (path,link)
            if (url.scheme or url.netloc) and url.netloc != 'llm4mip.github.io':continue
            if not url.path:
                if url.fragment:assert unquote(url.fragment) in p.ids,(name,link)
                continue
            target=((ROOT if url.path.startswith('/') else path.parent)/unquote(url.path).lstrip('/')).resolve()
            assert target.exists(),(name,link)
            if target.is_dir():
                target /= 'index.html'
            if url.fragment and target in instance_pages:
                assert unquote(url.fragment) in instance_pages[target].ids,(name,link)
    print(f"PASS: {len(records)} instance folders, {sum('evidence' in r for r in records)} evidence notes, results, download bundles, and local page links.")

if __name__=='__main__':main()
