"""Check exact deployment files and JavaScript syntax (requires Node.js)."""
from pathlib import Path
from hashlib import sha256
import re, subprocess, tempfile, ast
root=Path(__file__).resolve().parent
payload=(root/'static/index.html').read_bytes()
assert payload==(root/'index.html').read_bytes(), 'Root and served HTML differ'
html=payload.decode('utf-8')
js=re.search(r'<script>(.*?)</script>',html,re.S).group(1)
with tempfile.TemporaryDirectory() as d:
    file=Path(d)/'check.js';file.write_text(js,encoding='utf-8')
    subprocess.run(['node','--check',str(file)],check=True)
ast.parse((root/'app.py').read_text(encoding='utf-8'))
assert 'OfflineAudioContext' in js and 'const StemCache' in js and 'src.buffer=data.buffers[track]' in js
assert 'createWaveShaper' not in js
assert 'queueLookahead()' not in js
assert '100dvh' in (root/'app.py').read_text()
print('PASS: JavaScript syntax, Python syntax, offline playback, root/static identity, viewport CSS')
print('static/index.html SHA-256:',sha256(payload).hexdigest())
