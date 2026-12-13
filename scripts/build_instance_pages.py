"""Render the public Markdown as static, linkable instance pages."""
from html import escape
from pathlib import Path
import json
import re
from urllib.parse import urljoin, urlsplit

from markdown_it import MarkdownIt

SITE = Path(__file__).resolve().parents[1]
ORIGIN = 'https://llm4mip.github.io'
MD = MarkdownIt('commonmark', {'html': False}).enable(['table', 'strikethrough'])
LABELS = {'summary': 'Summary', 'evidence': 'Evidence', 'record': 'Research record', 'source': 'Source record'}


def link_target(href, folder):
    """Link between rendered sections, including records for other instances."""
    url = urlsplit(urljoin(ORIGIN + f'/instances/details/{folder}/', href))
    if url.netloc != 'llm4mip.github.io':
        return href
    match = re.fullmatch(r'/instances/details/([^/]+)/(summary|EVIDENCE|record|source)\.md', url.path)
    if match:
        name, section = match.groups()
        path = '' if name == folder else f'../{name}/'
        return path + '#' + (url.fragment or section.lower())
    if href.startswith(ORIGIN + '/instances/references/'):
        return '../../references/' + href.split('/instances/references/', 1)[1]
    if href.startswith(ORIGIN + '/data/'):
        return '../../../data/' + href.split('/data/', 1)[1]
    return href


def render_section(folder, key, src, label, ids):
    text = src.read_text(encoding='utf-8')
    if key in ('summary', 'evidence') or text.startswith('# ' + folder.name + '\n'):
        text = re.sub(r'^# .*\n', '', text, count=1)
    tokens = MD.parse(text)
    for i, token in enumerate(tokens):
        if token.type == 'heading_open':
            title = tokens[i + 1].content.lower()
            slug = re.sub(r'[^\w -]', '', title).strip().replace(' ', '-') or 'heading'
            original, n = slug, 0
            while slug in ids:
                n += 1
                slug = f'{original}-{n}'
            ids.add(slug)
            token.attrSet('id', slug)
        if token.type in ('heading_open', 'heading_close'):
            token.tag = 'h' + str(min(6, max(3, int(token.tag[1]) + 1)))
        for child in token.children or []:
            if child.type == 'link_open':
                target = link_target(child.attrGet('href'), folder.name)
                if key == 'summary' and target.endswith('/per_instance_comparison.csv'):
                    target = '#record'
                child.attrSet('href', target)
                if urlsplit(target).path.endswith(('.py', '.sh', '.log', '.json')):
                    child.attrSet('data-preview', '')
    html = MD.renderer.render(tokens, MD.options, {})
    html = html.replace('<table>', '<div class="reader-scroll" tabindex="0"><table>').replace('</table>', '</table></div>')
    return f'''<section id="{key}" aria-labelledby="{key}-title">
<div class="reader-heading"><h2 id="{key}-title">{label}</h2>
<a href="{src.name}" download>Download Markdown</a></div>
{html}</section>'''


def download_links(row):
    bundle = f'<a href="{escape(Path(row["archive"]).name)}" download>Download result bundle</a>'
    if not row.get('solutions'):
        return bundle
    links = [bundle]
    for i, solution in enumerate(row['solutions']):
        filename = escape(Path(solution['path']).name)
        label = 'Exact values' if i else 'Download solution'
        if solution.get('exactDecimal'):
            label = 'Download exact solution'
        style = 'light' if i else 'solution-download'
        links.append(f'<a class="button small {style}" href="{filename}" download '
                     f'title="{filename}">{label} · {escape(solution["format"])} (gzip)</a>')
    return '<div class="reader-nav">' + ' '.join(links) + '</div>'


def main():
    catalogue = (SITE / 'instances/index.html').read_text(encoding='utf-8')
    head = catalogue.split('    <div class="hero">', 1)[0]
    head = re.sub(r'<meta name="description".*?\n  <title>.*?</title>', '{{TITLE}}', head)
    head = head.replace('href="../', 'href="../../../').replace('src="../', 'src="../../../')
    head = head.replace('href="./" aria-current', 'href="../../" aria-current')
    head = head.replace('</head>', '  <link rel="stylesheet" href="../../reader.css">\n</head>')
    rows = json.loads((SITE / 'instances/instances.json').read_text(encoding='utf-8'))
    for row in rows:
        name = row['instance']
        folder = SITE / 'instances/details' / name
        title = escape(name)
        subhead = f'<title>{title} | MIPLIB instance | LLM4MIP</title>'
        page_head = head.replace('{{TITLE}}', subhead, 1)
        nav, body = [], []
        ids = set(LABELS)
        for key, label in LABELS.items():
            src = folder / ('EVIDENCE.md' if key == 'evidence' else key + '.md')
            if not src.is_file():
                continue
            if key == 'record' and (folder / 'source.md').is_file():
                label = 'Certificate' if name == 'allcolor58' else 'Reproduction notes'
            nav.append(f'<a href="#{key}">{label}</a>')
            body.append(render_section(folder, key, src, label, ids))
        page = f'''{page_head}  </header>
  <main id="main" class="page-shell reader" tabindex="-1">
    <div class="reader-top">
      <a href="../../#catalogue">← Instance catalogue</a>
      {download_links(row)}
    </div>
    <div class="reader-title"><h1>{title}</h1><span class="badge {row['status']}">{escape(row['statusLabel'])}</span></div>
    <nav class="reader-nav" aria-label="Instance sections">{' '.join(nav)}</nav>
    {chr(10).join(body)}
    <a href="#main">Back to top ↑</a>
  </main>
  <dialog aria-labelledby="file-title">
    <div class="reader-heading">
      <h2 id="file-title"></h2>
      <a id="file-download" download>Download</a>
      <form method="dialog"><button class="button small" autofocus>Close</button></form>
    </div>
    <pre tabindex="0" aria-live="polite"></pre>
  </dialog>
  <script src="../../reader.js"></script>
</body>
</html>
'''
        (folder / 'index.html').write_text(page, encoding='utf-8', newline='\n')
    print(f'Rendered {len(rows)} instance pages.')


if __name__ == '__main__':
    main()
