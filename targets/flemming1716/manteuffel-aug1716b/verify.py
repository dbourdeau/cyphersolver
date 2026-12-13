"""Check the batch-3 readings of August 1716 (manteuffel-aug1716b): hashes, unedited decryptions and scores.

Usage: python3 -I verify.py [path/to/fr_words.json]      (run from targets/flemming1716/manteuffel-aug1716b/)

The frozen round-1 scripts (../verification/r1_2026-12-05/scripts: key_v1.py, decode.py, score.py, test.py) are copied
unchanged into a temporary tree with the layout they were frozen in, as ../verification/rerun.py does; the lexicon
(an-array-of-french-words 2.0.0, sha256 75e81515...) is fetched or taken from the path given and checked. For each
letter the settled transcription's hash is checked, the decryption is rebuilt and compared with decryption/<id>.txt,
and test.py is run with 1,000 shuffled keys (seed 1716) and compared with the recorded score line.
"""
import hashlib, shutil, subprocess, sys, tempfile, urllib.request
from pathlib import Path

H = Path(__file__).resolve().parent
V = H.parent / 'verification'
LEX_URL = 'https://unpkg.com/an-array-of-french-words@2.0.0/index.json'
LEX_SHA = '75e81515ed0714c8d98d6aa0cc71ba3094834653de005f9bdbb874257639e92d'
LETTERS = ['03-0321', '03-0356', '03-0363', '03-0368', '03-0377']


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    tmp = Path(tempfile.mkdtemp(prefix='manteuffel_aug1716b_'))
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
    recorded = dict(l.split('\t', 1) for l in (H / 'SCORES.tsv').read_text().splitlines()[1:])
    hashes = dict(reversed(l.split('  ', 1)) for l in (H / 'SETTLED.sha256').read_text().splitlines())
    for d in LETTERS:
        tsv = H / 'transcription' / f'{d}_settled.tsv'
        good = sha(tsv) == hashes[f'transcription/{d}_settled.tsv']
        dec = subprocess.run([sys.executable, '-I', str(root / 'scripts' / 'decode.py'), str(tsv)],
                             capture_output=True, text=True).stdout
        same_dec = dec == (H / 'decryption' / f'{d}.txt').read_text()
        out = subprocess.run([sys.executable, '-I', str(root / 'scripts' / 'test.py'), str(tsv), '1000', '1716'],
                             capture_output=True, text=True).stdout.strip()
        same = out == recorded[d]
        ok &= good and same_dec and same
        print(f'{d}: hash {"OK" if good else "DIFFERS"}; decryption {"same" if same_dec else "DIFFERS"}; {out}'
              f' [{"as recorded" if same else "DIFFERS from " + recorded[d]}]')
    shutil.rmtree(tmp)
    print('result:', 'all as recorded' if ok else 'DIFFERENCES')


if __name__ == '__main__':
    main()
