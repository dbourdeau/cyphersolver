"""Reproduce the copy checks of manteuffel-aug1716b (run from targets/flemming1716/manteuffel-aug1716b/):

    python3 -I collate.py [path/to/fr_words.json]

1. Rebuilds the three group collations in collation/ (runs joined, run boundaries ignored, difflib) and compares them
   with the committed files.
2. Counts the body of the 20 Aug letter: Duplicat runs 2-8 (03-0321) against first-copy runs 1-7 (files 0300-0301,
   transcribed once, blind); first readings of {a|b} groups compared, and again counting only groups doubtful in neither.
3. Scores the key-blind second reader's raw transcriptions (transcription/raw/*_B.tsv) alone with the frozen test.py
   (1,000 shuffled keys, seed 1716), in the temporary tree verify.py builds.
"""
import csv, difflib, hashlib, re, shutil, subprocess, sys, tempfile, urllib.request
from pathlib import Path

H = Path(__file__).resolve().parent
T = H / 'transcription'
PAIRS = [('03-0321_vs_firstcopy_0300.txt', T / '03-0321_settled.tsv', T / 'raw/03-0300_B_firstcopy.tsv'),
         ('03-0356_vs_03-0390_groups.txt', T / '03-0356_settled.tsv', H.parent / 'transcription/03-0390_settled.tsv'),
         ('03-0377_vs_03-0399_groups.txt', T / '03-0377_settled.tsv',
          H.parent / 'loss-aug1716/transcription/03-0399_settled.tsv')]
LEX_URL = 'https://unpkg.com/an-array-of-french-words@2.0.0/index.json'
LEX_SHA = '75e81515ed0714c8d98d6aa0cc71ba3094834653de005f9bdbb874257639e92d'


def load(p):
    out = []
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
        for i, t in enumerate(re.findall(r'\{[^}]*\}|\S+', r['numbers'])):
            out.append((re.sub(r'\?.*', '', t) if not t.startswith('{') else t, r['run_no'], i))
    return out


def collate(pa, pb):
    A, B = load(pa), load(pb)
    a = [t for t, *_ in A]; b = [t for t, *_ in B]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False); agree = tot = 0; lines = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            agree += i2 - i1; tot += i2 - i1; continue
        tot += max(i2 - i1, j2 - j1)
        loc = f'A r{A[i1][1]} g{A[i1][2]+1}' if i1 < len(A) else 'A end'
        locb = f'B r{B[j1][1]} g{B[j1][2]+1}' if j1 < len(B) else 'B end'
        lines.append(f'{op} {loc} {locb} A: {a[i1:i2]} B: {b[j1:j2]}')
    lines.append(f'agree {agree} of {tot} | A tokens {len(a)} B tokens {len(b)}')
    return '\n'.join(lines) + '\n'


def body():
    def toks(p, runs):
        out = []
        for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
            if int(r['run_no']) in runs:
                out += [t for t in re.findall(r'\{[^}]*\}|\S+', r['numbers']) if not t.startswith('{struck')]
        return out
    first = lambda t: t.strip('{}').split('|')[0]
    A = toks(T / '03-0321_settled.tsv', range(2, 9)); B = toks(T / 'raw/03-0300_B_firstcopy.tsv', range(1, 8))
    ops = difflib.SequenceMatcher(None, [first(t) for t in A], [first(t) for t in B], autojunk=False).get_opcodes()
    eq = sum(i2 - i1 for op, i1, i2, *_ in ops if op == 'equal')
    sure = sum(1 for op, i1, i2, j1, j2 in ops if op == 'equal' for k in range(i2 - i1)
               if not A[i1 + k].startswith('{') and not B[j1 + k].startswith('{'))
    print(f'first copy, body: Duplicat runs 2-8 {len(A)} groups, first copy runs 1-7 {len(B)}; '
          f'{eq} of {len(A)} agree ({sure} where neither reading is doubtful)')


def blind_scores():
    tmp = Path(tempfile.mkdtemp(prefix='manteuffel_aug1716b_c_'))
    root = tmp / 'output' / 'new_targets_2026-12-03' / 'manteuffel1716'
    shutil.copytree(H.parent / 'verification' / 'r1_2026-12-05', root)
    lex = tmp / 'sources' / 'raw' / 'new_targets_2026-12-03_main' / 'lexicon' / 'fr_words.json'
    lex.parent.mkdir(parents=True)
    if len(sys.argv) > 1:
        shutil.copy(sys.argv[1], lex)
    else:
        lex.write_bytes(urllib.request.urlopen(LEX_URL, timeout=60).read())
    assert hashlib.sha256(lex.read_bytes()).hexdigest() == LEX_SHA, 'lexicon hash differs'
    for d in ['03-0321', '03-0356', '03-0363', '03-0368', '03-0377']:
        out = subprocess.run([sys.executable, '-I', str(root / 'scripts' / 'test.py'), str(T / 'raw' / f'{d}_B.tsv'),
                              '1000', '1716'], capture_output=True, text=True).stdout.strip()
        print(f'{d} key-blind reader alone: {out}')
    shutil.rmtree(tmp)


if __name__ == '__main__':
    for name, a, b in PAIRS:
        same = collate(a, b) == (H / 'collation' / name).read_text(encoding='utf-8')
        print(f'collation/{name}: {"rebuilt, same" if same else "DIFFERS"}; ' + collate(a, b).splitlines()[-1])
    body()
    blind_scores()
