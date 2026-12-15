"""Rerun every frozen test of key v1 and compare with the recorded results.

Usage: python verification/rerun.py [path/to/fr_words.json]     (run from targets/flemming1716/)

The scorer reads its lexicon, an-array-of-french-words 2.0.0 (MIT; https://unpkg.com/an-array-of-french-words@2.0.0/index.json,
sha256 75e81515ed0714c8d98d6aa0cc71ba3094834653de005f9bdbb874257639e92d), at a path fixed in the frozen score.py. The
frozen files are not changed: they are copied into a temporary tree with the layout they were frozen in
(output/new_targets_2026-12-03/manteuffel1716/ and sources/raw/new_targets_2026-12-03_main/lexicon/), the lexicon is
fetched (or taken from the path given) and checked against its hash, the round-1 manifest is checked, and each test
is run with the command its protocol states. Each output is compared with the recorded RESULT file.
"""
import hashlib, shutil, subprocess, sys, tempfile, urllib.request
from pathlib import Path

V = Path(__file__).resolve().parent
LEX_URL = 'https://unpkg.com/an-array-of-french-words@2.0.0/index.json'
LEX_SHA = '75e81515ed0714c8d98d6aa0cc71ba3094834653de005f9bdbb874257639e92d'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    tmp = Path(tempfile.mkdtemp(prefix='flemming1716_'))
    root = tmp / 'output' / 'new_targets_2026-12-03' / 'manteuffel1716'
    shutil.copytree(V / 'r1_2026-12-05', root)
    lex = tmp / 'sources' / 'raw' / 'new_targets_2026-12-03_main' / 'lexicon' / 'fr_words.json'
    lex.parent.mkdir(parents=True)
    if len(sys.argv) > 1:
        shutil.copy(sys.argv[1], lex)
    else:
        lex.write_bytes(urllib.request.urlopen(LEX_URL, timeout=60).read())
    assert sha(lex) == LEX_SHA, 'lexicon hash differs'
    ok = True
    for line in (root / 'freeze' / 'MANIFEST.sha256').read_text().splitlines():
        h, p = line.split('  ', 1)
        good = sha(root / p) == h
        ok &= good
        print('manifest', p, 'OK' if good else 'DIFFERS')
    tests = [('r1 held-out 0313', root / 'settle' / 'heldout_settled.tsv', root / 'freeze' / 'RESULT_v1.txt')]
    for t in ['T1', 'T2', 'T3', 'T4', 'T5']:
        tests.append(('r2 ' + t, V / 'r2_2026-12-05' / t / 'settled.tsv', V / 'r2_2026-12-05' / t / 'RESULT.txt'))
    tests.append(('r3 T6', V / 'r3_2026-12-05' / 'T6' / 'settled.tsv', V / 'r3_2026-12-05' / 'T6' / 'RESULT.txt'))
    for name, tsv, rec in tests:
        out = subprocess.run([sys.executable, '-I', str(root / 'scripts' / 'test.py'), str(tsv), '1000', '1716'],
                             capture_output=True, text=True).stdout.strip()
        recorded = [l for l in rec.read_text().splitlines() if l.startswith('real ')][0].strip()
        same = out == recorded
        ok &= same
        print('%-18s %s  [%s]' % (name, out, 'same as recorded' if same else 'DIFFERS from: ' + recorded))
    shutil.rmtree(tmp)
    print('result:', 'all as recorded' if ok else 'DIFFERENCES')


if __name__ == '__main__':
    main()
