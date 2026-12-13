"""Static guardrails for the standalone educational release."""
import re
import subprocess
import tempfile
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT / 'index.html').read_text(encoding='utf-8')
assert b'<meta charset="utf-8">' in text.encode('utf-8')[:1024], 'Encoding declaration must occur in the first 1024 bytes'
assert text.index('<meta name="viewport"') < text.index('<script'), 'Mobile viewport must precede the large fixture script'
assert text.index('<title>') < text.index('<script'), 'Document identity must precede the large fixture script'
class Scripts(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.scripts, self.in_script = [], False
    def handle_starttag(self, tag, attrs):
        if tag == 'script':
            assert 'src' not in dict(attrs), 'Unexpected remote script'
            self.in_script = True
            self.scripts.append('')
    def handle_endtag(self, tag):
        if tag == 'script': self.in_script = False
    def handle_data(self, data):
        if self.in_script: self.scripts[-1] += data

parser = Scripts(); parser.feed(text)
assert len(parser.scripts) >= 60
assert 'window.AEROMET_OFFLINE=true' in text
assert "connect-src 'none'" in text
assert '127.0.0.1:8765' not in text
assert 'oss-public-boundary' in text
assert 'Not for flight planning' in text
assert 'Same-origin local release manager' not in text
for pat in [r'sk-[A-Za-z0-9_-]{20,}', r'gh[pousr]_[A-Za-z0-9]{20,}', r'AIza[A-Za-z0-9_-]{30,}', r'BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY', r'AKIA[A-Z0-9]{16}', r'xox[baprs]-[A-Za-z0-9-]{15,}']:
    assert not re.search(pat, text), f'Possible credential: {pat}'
with tempfile.TemporaryDirectory() as d:
    for i, js in enumerate(parser.scripts):
        f = Path(d) / f'script-{i}.js'; f.write_text(js, encoding='utf-8')
        subprocess.run(['node', '--check', str(f)], check=True, capture_output=True)
print(f'PASS: {len(parser.scripts)} inline scripts parsed and syntax checked; offline and credential-pattern guardrails passed.')
subprocess.run(['node', str(ROOT / 'tests' / 'models.test.cjs')], check=True)
