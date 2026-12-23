"""papers_count.py: count, ledger and decryption of N1 and the eight papers read whole on 21 Dec 2026 (Claude Opus 5.6).

python3 scripts/papers_count.py            (from the target folder; standard library only)

Uses the counter of scripts/count_reading.py unchanged (key with its cancel rule, --no-doubt-rule, one-digit slip rule only
after a look at the image) on reading/papers_runs.tsv. Transcription per page: _p, else _c, else _final, else _settled.
Then a hole counts as read from a plain text of the time when reading/PLAINTEXT_FILLS.tsv has it, under
transcriptions/papers_clear/RULE_PAPERS.md point 6; the script checks that each such word stands on the page cited
(settled text) and stops if not.
Marks in READING_papers_words.md:
  word, <Name>      given by the key from the groups as transcribed
  wo{+r}d           one-digit slip rule after a look at the image (letters in {+..} not given by the group as written)
  wordᵈ             the key does not give it; the chancery's decipherment, or the clear column of the same sheet, does
  wordᵐ             the same, from 0054R-0055R or 0066L-0067R
  wordᵍ             the same, from a gloss of the time between the lines
  [word], [?]       a hole (word = the sense, not counted)
Writes READING_papers_words.md, reading/COUNT_papers.txt and decode/p/<page>.txt.
"""
import csv, re, shutil, subprocess, sys, tempfile, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H / 'scripts'))
import count_reading as cr
PAPERS = [('N1', '0059R 0060L 0060R 0061L 0061R 0062L 0062R'), ('G5b', '0081L 0081R'), ('L8', '0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L'),
          ('L67', '0088R 0089L 0089R 0091R 0092L 0092R 0094L 0094R 0095L 0095R 0096L 0096R'), ('G2b', '0053L'),
          ('P41', '0056R 0058L'), ('L68', '0068R 0069L 0069R'), ('L110', '0109R 0110L 0110R'), ('C5', '0044R 0045L 0107R 0108L')]
PAGE = {p: n for n, ps in PAPERS for p in ps.split()}

def tfile(page):
    for suf in ('_p', '_c', '_final', '_settled'):
        fp = H / 'transcriptions' / f'{page}{suf}.tsv'
        if fp.exists(): return fp

def letters(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z0-9]', '', s).replace('v', 'u').replace('j', 'i').replace('y', 'i')

def page_letters(page):
    f = H / 'transcriptions' / 'papers_clear' / ('GLOSSES.tsv' if page.startswith('gloss') else f'settled/{page}.tsv')
    want = page.split()[-1]; out = ''
    for l in open(f, encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        if c[0] == want or not page.startswith('gloss'): out += letters(re.sub(r'\[del:[^\]]*\]', '', c[-1]))
    return out

def main():
    plain, struck = cr.load_key(H / 'keys' / 'R5075_key.tsv')
    tmp = Path(tempfile.mkdtemp())
    for p in PAGE: shutil.copy(tfile(p), tmp / f'{p}_settled.tsv')
    r = subprocess.run([sys.executable, str(H / 'scripts/count_reading.py'), str(H / 'keys/R5075_key.tsv'), str(tmp),
        str(H / 'reading/papers_runs.tsv'), str(H / 'glosses/gloss_papers.tsv'), str(H / 'reading/CHECKS_papers.tsv'),
        '--detail', '--no-doubt-rule'], capture_output=True, text=True, check=True)
    fills = {(f['page'], f['run'], int(f['word_no'])): f for f in cr.rows(H / 'reading/PLAINTEXT_FILLS.tsv')}
    for k, f in fills.items():
        if not all(letters(x) in page_letters(f['source_page']) for x in f['plain_word'].split()): sys.exit(f"not on the page cited: {f}")
    T = {p: {x['run_no']: x['numbers'].split() for x in cr.rows(tfile(p))} for p in PAGE}
    C = {n: dict.fromkeys(('words', 'key', 'slip', 'g', 'd', 'm', 'hole'), 0) for n, _ in PAPERS}; per = {}
    led, used, last = [], set(), None
    W = re.compile(r'(<[^>]*>[a-z]*|\[\?\]|[^\s(]+)(?:\((fragment, )?([a-z-]+)\))?')
    det = [l for l in r.stdout.split('\n') if re.match(r'\d{4}[LR]\t', l)]
    pend = False
    for l in det:
        page, run, txt = l.split('\t'); n = PAGE[page]; ws = []
        for i, (w, frag, cl) in enumerate(W.findall(txt)):
            cl = cl or 'read'; cont = w.startswith('-') and pend and i == 0; frag = bool(frag); pend = w.endswith('-')
            f = fills.get((page, run, i)); kind = {'read': 'key', 'read-slip': 'slip', 'read-gloss': 'g', 'hole': 'hole'}[cl]
            if f:
                if kind != 'hole': sys.exit(f'fill on a word the key gives: {f}')
                if letters(f['word']) != letters(w): sys.exit(f'fill for another word: {f} {w}')
                kind = f['mark']; used.add((page, run, i))
            if kind == 'key': m = w
            elif kind == 'slip': m = slip(w, T[page][run], txt, i, plain, struck)
            elif kind == 'hole': m = w if w == '[?]' else f'[{w}]'
            else: m = w + {'d': 'ᵈ', 'm': 'ᵐ', 'g': 'ᵍ'}[kind]
            ws.append(m)
            if frag: continue
            if cont:   # second half of a cut word: counted once, with the weaker of the two classes
                rank = ['key', 'slip', 'g', 'd', 'm', 'hole']
                if rank.index(kind) > rank.index(last[1]):
                    C[last[0]][last[1]] -= 1; C[last[0]][kind] += 1; per[last[2]][last[1]] -= 1; per[last[2]][kind] += 1
                continue
            for c in (C[n], per.setdefault(page, dict.fromkeys(C[n], 0))): c['words'] += 1; c[kind] += 1
            last = (n, kind, page)
        led.append((page, run, ' '.join(ws)))
    if set(fills) - used: sys.exit(f'fills not used: {sorted(set(fills) - used)}')
    # decryption
    (H / 'decode/p').mkdir(exist_ok=True)
    for p in PAGE:
        o = f'# Unedited output of keys/R5075_key.tsv with its cancel rule on transcriptions/{tfile(p).name}; [Name] a code, ? an open or unvalued group\n'
        for run, toks in T[p].items():
            s = ''
            for v, gi, vals in cr.decode(toks, plain, struck): s += '?' if v is None else (f' {v} ' if v.startswith('[') else v)
            o += f'{run}\t{re.sub("  +", " ", s).strip()}\n'
        (H / 'decode/p' / f'{p}.txt').write_text(o, encoding='utf-8')
    def line(n, c):
        rd = c['words'] - c['hole']; close = rd - c['m']; w = c['words']
        return (f"{n}: {w} cipher words; key alone {c['key']} ({c['key']/w:.3f}); with the one-digit slips and the close plain texts of the time {close} "
                f"({close/w:.3f}: slip {c['slip']}, d {c['d']}, g {c['g']}); with the office's freer texts {rd} ({rd/w:.3f}: m {c['m']}); holes {c['hole']}")
    tot = {k: sum(c[k] for c in C.values()) for k in C['L8']}
    out = [line(p, per[p]) for p in PAGE] + ['', *[line(n, C[n]) for n, _ in PAPERS], line('TOTAL', tot)]
    (H / 'reading/COUNT_papers.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
    md = [l.strip() for l in __doc__.split('Marks in')[1].split('Writes')[0].split('\n')[1:] if l.strip()]
    o = ['# Word ledger of nine papers of Loc. 00695/05 (21 Dec 2026)', '', 'Every cipher word of papers N1, G5b, L8, L67, G2b, P41, L68, L110 and C5, run by run, with its class. Key: DECODE R5075',
         '(`keys/R5075_key.tsv`). Unedited output: `decode/p/`. The whole letters, with the clear text: `letters/`. Written by',
         '`scripts/papers_count.py`; counts in `reading/COUNT_papers.txt`; where each word from a plain text of the time stands:',
         '`reading/PLAINTEXT_FILLS.tsv`. Spelling as decoded (u/v, i/j as the cipher has them, words divided by us). No person has checked it.', '']
    o += ['- ' + re.sub(r'\s{2,}', ': ', x, count=1) for x in md] + ['- `x-` / `-x`: a word cut at the end of a run or by clear text, counted once', '']
    cur = None
    for page, run, t in led:
        if PAGE[page] != cur: cur = PAGE[page]; o += ['', f'## {cur}', '', '| Page | Run | Reading |', '|---|---|---|']
        o.append(f'| {page} | {run} | {t} |')
    (H / 'READING_papers_words.md').write_text('\n'.join(o) + '\n', encoding='utf-8')
    print('\n'.join(out))

def slip(w, toks, txt, i, plain, struck):
    """letters of w not given by the decode of the run as transcribed -> {+..}"""
    dec = [s for v, _, _ in cr.decode(toks, plain, struck) for s in cr.syms(v)]
    words = cr.parse_reading(re.sub(r'\((fragment, )?[a-z-]+\)', '', txt)); rs, src = [], []
    for k, (kd, ss, raw) in enumerate(words): rs += ss; src += [k] * len(ss)
    ok = [False] * len(rs)
    for a, b in cr.align(dec, rs):
        if a is not None and b is not None and dec[a] == rs[b]: ok[b] = True
    mine = [ok[k] for k in range(len(rs)) if src[k] == i]
    if w.startswith('<'): return w + '{+}'
    if all(mine): return w + '{+}'   # an extra group inside the word
    o, j = '', 0
    for c in w:
        if c.isalpha(): o += c if mine[j] else '{+' + c + '}'; j += 1
        else: o += c
    return o.replace('}{+', '')

if __name__ == '__main__': main()
