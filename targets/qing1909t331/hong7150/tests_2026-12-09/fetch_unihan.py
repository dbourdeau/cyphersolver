"""Rebuild inputs/unihan_kRSUnicode.txt (2.5 MB, not committed) from the Unicode 18.0.0 Unihan database, and check it
against the hash in plan/MANIFEST.sha256. Added 9 Dec 2026 after the stamp; the extract it rebuilds is the one hashed.

    python3 fetch_unihan.py            # downloads Unihan.zip (8.3 MB) from unicode.org
    python3 fetch_unihan.py Unihan.zip # or uses a copy you already have
"""
import hashlib, io, os, sys, urllib.request, zipfile

H = os.path.dirname(os.path.abspath(__file__))
URL = 'https://www.unicode.org/Public/18.0.0/ucd/Unihan.zip'
ZIP_SHA = '4c93ea9c1f636451729a840978f1667a53886af37ba854fdcce109721c63d43e'
OUT = os.path.join(H, 'inputs', 'unihan_kRSUnicode.txt')
data = open(sys.argv[1], 'rb').read() if len(sys.argv) > 1 else urllib.request.urlopen(URL).read()
assert hashlib.sha256(data).hexdigest() == ZIP_SHA, 'Unihan.zip is not the 18.0.0 file that was used'
text = zipfile.ZipFile(io.BytesIO(data)).read('Unihan_IRGSources.txt').decode('utf-8')
lines = [l for l in text.split('\n') if '\tkRSUnicode\t' in l]
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
want = next(l.split()[0] for l in open(os.path.join(H, 'plan', 'MANIFEST.sha256'), encoding='utf-8') if l.rstrip().endswith('inputs/unihan_kRSUnicode.txt'))
got = hashlib.sha256(open(OUT, 'rb').read()).hexdigest()
print('unihan_kRSUnicode.txt', 'OK' if got == want else f'MISMATCH {got}')
