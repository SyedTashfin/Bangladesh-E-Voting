"""Static source-archive checks. Never import or execute the application."""
from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
files = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT, text=True).split('\0')
files = [Path(f) for f in files if f]
for p in files:
    parts = p.parts
    if ('node_modules' in parts or '__MACOSX' in parts or p.name == '.DS_Store'
        or p.name.startswith('._') or p.parts[:3] == ('code', 'Server', 'uploads')
        or (p.name.startswith('.env') and p.name not in {'.env.example', '.env.sample', '.env.template'})):
        raise SystemExit(f'Forbidden generated or local file: {p}')

for sub in ('code/Client', 'code/Server'):
    here = ROOT / sub
    manifest = json.loads((here / 'package.json').read_text())
    lock = json.loads((here / 'package-lock.json').read_text())
    for key in ('dependencies', 'devDependencies'):
        if manifest.get(key, {}) != lock['packages'][''].get(key, {}):
            raise SystemExit(f'Manifest and lockfile disagree: {sub} {key}')

sources = [p for p in files if p.suffix == '.js' and (p.parts[:2] == ('code', 'Server'))
           and (len(p.parts) == 3 or len(p.parts) == 4 or p.parts[:4] == ('code', 'Server', 'Evoting-2.0', 'Server'))]
for p in sources:
    # Focused guard against accidentally returning literal credentials to the
    # archived backend; report the path only, never the matched content.
    if re.search(r"(?i)\b(password|pass|secret|api[_-]?key|private[_-]?key|access[_-]?key)\b\s*[:=]\s*['\"][^'\"]+['\"]", (ROOT / p).read_text()):
        raise SystemExit(f'Potential literal credential field: {p}')
    subprocess.run(['node', '--check', str(ROOT / p)], check=True)
print(f'Checked {len(files)} tracked paths, 2 lockfiles, {len(sources)} backend JavaScript files (syntax only).')
