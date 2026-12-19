#!/usr/bin/env python3
"""Runner with relative paths for the frozen scripts/outils_1931.py (extension of 18 Dec 2026, f. 7r and f. 11r).

outils_1931.py is hashed in verification/GEL-TRANSCRIPTIONS.sha256 and in the RFC 3161-timestamped
verification/PROTOCOLE-EXTENSION-ADDENDUM-0.sha256, so it is kept byte for byte, with the author's local paths on its
lines 13-14. This runner loads it, sets KEY to this target's key file and CORP to the corpus chosen below, and runs
compare / decode / mesure in a scratch folder (--out, default a new temporary folder). Nothing under verification/ is
written; each output is compared with its frozen copy there. mesure refuses to run where a result already exists
(one measurement per piece), so a rerun is always a fresh folder.

Corpus of the frozen measurement ('es1900'): 13 public-domain Project Gutenberg books, ids in ES1900_IDS; for each book
the text between the '*** START OF' line and '*** END OF' is lower-cased, accents removed, n-tilde folded to n, letters
a-z kept; books joined by a newline; 4,756,570 letters, SHA-256 in ES1900_SHA256. Built from --gutenberg-dir
(DIR/pg<id>/pg<id>.txt or DIR/pg<id>.txt) or --fetch (gutenberg.org cache; today's files may differ, the hash says so).
'es-modern' uses the repository model lang/ es-modern instead: not the corpus of the frozen measurement, scores differ.

  python3 -I scripts/run_outils_1931.py decode 7r
  python3 -I scripts/run_outils_1931.py compare 11r
  python3 -I scripts/run_outils_1931.py mesure 7r --corpus es1900 --gutenberg-dir DIR
  python3 -I scripts/run_outils_1931.py mesure 7r --corpus es1900 --fetch
  python3 -I scripts/run_outils_1931.py mesure 7r --corpus PATH/TO/letters.txt
  python3 -I scripts/run_outils_1931.py mesure 7r --corpus es-modern
"""
import argparse, hashlib, importlib.util, json, re, shutil, sys, tempfile, unicodedata, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
VER = TARGET / 'verification'
ROOT = TARGET.parent.parent
TOOL = HERE / 'outils_1931.py'
KEY = TARGET / 'key_garv114_f44.tsv'
TOOL_SHA256 = '5126f18522c1e7da5c10f40efcefff021590ccea2e5dcc58b094bdc3702fbd96'
KEY_SHA256 = '1849206de1d739385bfeb8e9f39f2eaf35c414e4f032b918a4df02a4ab3884bb'
ES1900_SHA256 = 'c2c3b3ec3446ead8819c21e36608387e9128a1a8e4f6404a70e5f0a9ae9258ba'
ES1900_IDS = ['14307', '16082', '17013', '22899', '24601', '26947', '52795', '53413', '54283', '57982', '68154',
              '71339', '73064']
FILES = {'7r': 'f7r', '11r': 'f11r'}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def letters(raw):
    """The cleaning of the frozen corpus, step for step."""
    t = raw.decode('utf-8', errors='ignore')
    a, b = t.find('*** START OF'), t.find('*** END OF')
    if a >= 0:
        a = t.find('\n', a)
    body = t[a:b] if a >= 0 and b > a else t
    body = unicodedata.normalize('NFD', body.lower()).replace('ñ', 'n')
    return re.sub(r'[^a-z]', '', ''.join(c for c in body if unicodedata.category(c) != 'Mn' or c == '̃'))


def build_es1900(out, gdir=None, fetch=False):
    parts = []
    for i in ES1900_IDS:
        if gdir:
            cands = [Path(gdir) / f'pg{i}' / f'pg{i}.txt', Path(gdir) / f'pg{i}.txt']
            p = next((c for c in cands if c.exists()), None)
            if p is None:
                sys.exit(f'book pg{i} not found under {gdir}')
            raw = p.read_bytes()
        elif fetch:
            raw = urllib.request.urlopen(f'https://www.gutenberg.org/cache/epub/{i}/pg{i}.txt', timeout=60).read()
        else:
            sys.exit('es1900: give --gutenberg-dir DIR or --fetch')
        parts.append(letters(raw))
    path = out / 'corpus-es1900-letters.txt'
    path.write_text('\n'.join(parts), encoding='ascii')
    h = sha(path)
    print('corpus es1900:', sum(map(len, parts)), 'letters, sha256', h,
          '(same as the frozen corpus)' if h == ES1900_SHA256 else '(DIFFERS from the frozen corpus: scores may differ)')
    return path


def build_es_modern(out):
    sys.path.insert(0, str(ROOT))
    from lang import corpora
    spec = json.load(open(ROOT / 'lang' / 'models.json', encoding='utf-8'))['es-modern']
    path = out / 'corpus-es-modern-letters.txt'
    path.write_text(letters(corpora.text(spec['sources']).encode('utf-8')), encoding='ascii')
    print('corpus es-modern (lang/ model, NOT the corpus of the frozen measurement):', path)
    return path


def same(name, out):
    a, b = out / name, VER / name
    if a.exists() and b.exists():
        print(f'{name}: ' + ('identical to verification/' if a.read_bytes() == b.read_bytes() else 'DIFFERS from verification/'))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('cmd', choices=['compare', 'decode', 'mesure'])
    ap.add_argument('piece', choices=sorted(FILES))
    ap.add_argument('--out', help='scratch folder (default: a new temporary folder)')
    ap.add_argument('--corpus', default='es1900', help="es1900 | es-modern | path to a letters file (mesure only)")
    ap.add_argument('--gutenberg-dir')
    ap.add_argument('--fetch', action='store_true')
    a = ap.parse_args()
    if sha(TOOL) != TOOL_SHA256:
        print('warning: outils_1931.py differs from its frozen hash')
    if sha(KEY) != KEY_SHA256:
        print('warning: key_garv114_f44.tsv differs from the hash in PROTOCOLE-EXTENSION-ADDENDUM-0.sha256')
    spec = importlib.util.spec_from_file_location('outils_1931', TOOL)
    o = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(o)
    out = Path(a.out) if a.out else Path(tempfile.mkdtemp(prefix='leticia1932_'))
    out.mkdir(parents=True, exist_ok=True)
    f = FILES[a.piece]
    for n in (f'transcription_{f}_passe1.txt', f'transcription_{f}_passe2.txt', f'transcription_{f}_accord.txt'):
        if not (out / n).exists():
            shutil.copyfile(VER / n, out / n)
    o.BASE, o.KEY = str(out), str(KEY)
    print('scratch folder:', out)
    if a.cmd == 'compare':
        o.compare(a.piece)
        same(f'transcription_{f}_accord.txt', out); same(f'ACCORD_{f}.md', out)
    elif a.cmd == 'decode':
        o.decode(a.piece)
        same(f'DECODAGE_{f}.txt', out)
    else:
        if a.corpus == 'es1900':
            o.CORP = str(build_es1900(out, a.gutenberg_dir, a.fetch))
        elif a.corpus == 'es-modern':
            o.CORP = str(build_es_modern(out))
        else:
            o.CORP = a.corpus
            print('corpus', a.corpus, 'sha256', sha(a.corpus),
                  '(same as the frozen corpus)' if sha(a.corpus) == ES1900_SHA256 else '(not the frozen corpus)')
        o.mesure(a.piece)
        r = json.load(open(out / f'RESULTAT-MESURE_{f}.json'))
        v = json.load(open(VER / f'RESULTAT-MESURE_{f}.json'))
        print('vs frozen result:', 'identical' if r == v else
              'different: ' + ', '.join(f'{k} {v.get(k)} -> {r.get(k)}' for k in r if r.get(k) != v.get(k)))


if __name__ == '__main__':
    main()
