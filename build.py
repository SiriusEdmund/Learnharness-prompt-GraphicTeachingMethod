"""Rebuild the four Teacher overrides with their documentation."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from hashlib import sha256

root = Path(__file__).resolve().parent
archive = root / 'Graphic-Teaching-Prompts.zip'
files = ['prompts/teacher/' + name + '.md' for name in
         ('10-planning', '20-teaching', '50-demos', '55-images')]
with ZipFile(archive, 'w') as out:
    for name in files + ['LICENSE', 'README.md', 'README.zh-CN.md', 'RELEASES.md']:
        out.writestr(ZipInfo(name), (root / name).read_bytes(), compress_type=ZIP_DEFLATED)
(root / 'SHA256SUMS').write_text(sha256(archive.read_bytes()).hexdigest() + '  ' + archive.name + '\n')
