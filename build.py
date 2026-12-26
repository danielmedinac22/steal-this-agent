"""Builds index.html from parts.py and skills/. Run: python3 build.py"""
import json, pathlib
from parts import PARTS
# The X account the page asks people to follow, and where the page and its files live.
HANDLE = 'dalejo9'
URL = 'https://steal-this-agent.vercel.app'
REPO = 'https://github.com/danielmedinac22/steal-this-agent'
HERE = pathlib.Path(__file__).parent
for p in PARTS:
    folder = HERE / 'skills' / p['skill']
    names = sorted((f.name for f in folder.iterdir() if f.is_file()), key=lambda n: (n != 'SKILL.md', n))
    p['files'] = [[n, (folder / n).read_text(encoding='utf8')] for n in names]
practice = [[str(f.relative_to(HERE / 'practice')), f.read_text(encoding='utf8')] for f in sorted((HERE / 'practice').rglob('*')) if f.is_file() and '__pycache__' not in f.parts and f.name != '.DS_Store']
import re, urllib.parse
def logo(f):
    svg = re.sub(r'\s+', ' ', re.sub(r'<title>.*?</title>', '', f.read_text(encoding='utf8'))).replace('currentColor', '#17203a')
    return f".l-{f.stem}{{background-image:url(\"data:image/svg+xml,{urllib.parse.quote(svg, safe=chr(32) + '=:/;,()')}\")}}"
logos = '\n'.join(logo(f) for f in sorted((HERE / 'logos').glob('*.svg')))
pack = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
page = (HERE / 'page.html').read_text(encoding='utf8').replace('@@LOGOCSS@@', logos).replace('@@DATA@@', pack(PARTS)).replace('@@PRACTICE@@', pack(practice)).replace('@@COUNT@@', str(len(PARTS))).replace('@@X@@', HANDLE).replace('@@URL@@', URL).replace('@@REPO@@', REPO)
(HERE / 'index.html').write_text(page, encoding='utf8')
print(len(PARTS), 'parts,', len(page) // 1024, 'KB')
