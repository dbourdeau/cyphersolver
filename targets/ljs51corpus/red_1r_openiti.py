"""Search the OpenITI corpus for the plaintext of 1r.2 (f. 1r) from the reader's sure letters.

python targets/ljs51corpus/red_1r_openiti.py <transcription.tsv> <openiti dir> [--window 9 --minfix 5 --top 25]

<openiti dir> holds clones of OpenITI period repositories (github.com/OpenITI/0775AH ...): data/<author>/<book>/<version
files>. One version per book is read (mARkdown, completed, inProgress, else the bare file), its mARkdown furniture
dropped and its text reduced to Arabic letters: vowel signs gone, alif forms to ا, ى to ي, ة to ه, hamza seats
ؤ ئ to و ي, lone hamza dropped, spaces dropped (the cipher's word dividers are not used: a quotation may run its words
differently).

The cipher is 79 slots. A sure letter fixes its slot (a dotless tooth ٮ allows ب ت ث ن ي, a dotless bowl ں ن ي);
probable and guess letters only score; open slots are wildcards. Every window of --window consecutive slots holding at
least --minfix sure letters is searched exactly (a regular expression over the corpus); each hit is then aligned to
the whole run and scored: sure letter +3 match / -3 mismatch, probable +1/-1, guess +0.5/-0.5. The best alignments
are printed with the corpus text they cover and the book they come from. A real quotation should match nearly every
sure letter (a score near 3 x 45); chance alignments stay far below.
"""
import argparse, csv, re, sys, collections
from pathlib import Path

AR = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
TEETH = 'بتثني'


def norm(t):
    t = re.sub(r'[ً-ٰٟۖ-ۭـ]', '', t)          # vowel signs, tatweel
    t = t.translate(str.maketrans({'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ى': 'ي', 'ة': 'ه', 'ؤ': 'و', 'ئ': 'ي', 'ء': '', 'ک': 'ك', 'ی': 'ي'}))
    return re.sub('[^' + AR + ']', '', t)


def strip_markdown(t):
    t = t.split('#META#Header#End#', 1)[-1]
    t = re.sub(r'PageV\d+P\d+|ms\d+|~~|#+ ?\|*|@[A-Z0-9]+|\bQ\d+\b', ' ', t)
    return t


def books(root):
    pref = ['.mARkdown', '.completed', '.inProgress', '']
    for bdir in Path(root).glob('*/data/*/*'):
        if not bdir.is_dir():
            continue
        vers = [p for p in bdir.iterdir() if p.is_file() and not p.name.endswith('.yml') and p.suffix in ('.mARkdown', '.completed', '.inProgress', '') and '-' in p.name]
        if not vers:
            continue
        vers.sort(key=lambda p: (pref.index(p.suffix) if p.suffix in pref else 9, -p.stat().st_size))
        yield bdir.name, vers[0]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('tsv'); ap.add_argument('root')
    ap.add_argument('--window', type=int, default=9); ap.add_argument('--minfix', type=int, default=5); ap.add_argument('--top', type=int, default=25)
    a = ap.parse_args()
    rows = [r for r in csv.DictReader((l for l in open(a.tsv, encoding='utf-8') if not l.startswith('#')), delimiter='\t')]
    slots = []
    for r in rows:
        g = r['gloss'] if r['gloss'] not in ('', '?') else None
        cls = None
        if g:
            cls = TEETH if g == 'ٮ' else 'ني' if g == 'ں' else norm(g)
        slots.append({'id': r['sign'], 'cls': cls, 'conf': r['conf'] if g else ''})
    n = len(slots)
    W = {'sure': 3.0, 'probable': 1.0, 'guess': 0.5}
    nsure = sum(1 for s in slots if s['conf'] == 'sure')
    windows = []
    for i in range(n - a.window + 1):
        fixed = [k for k in range(i, i + a.window) if slots[k]['conf'] == 'sure']
        if len(fixed) >= a.minfix:
            pat = ''.join('[' + slots[k]['cls'] + ']' if slots[k]['conf'] == 'sure' else '.' for k in range(i, i + a.window))
            windows.append((i, re.compile('(?=' + pat + ')')))
    print(f'{n} slots, {nsure} sure; {len(windows)} search windows of {a.window} slots with >= {a.minfix} sure letters', flush=True)

    def score(T, start):
        sc, ms = 0.0, 0
        for k, s in enumerate(slots):
            p = start + k
            if p < 0 or p >= len(T):
                return None
            if not s['cls']:
                continue
            w = W.get(s['conf'], 0)
            if T[p] in s['cls']:
                sc += w
            else:
                sc -= w; ms += s['conf'] == 'sure'
        return sc, ms
    best = []; seen = set(); nb = 0; letters = 0
    for name, path in books(a.root):
        try:
            T = norm(strip_markdown(path.read_text(encoding='utf-8', errors='ignore')))
        except Exception:
            continue
        nb += 1; letters += len(T)
        for i, rx in windows:
            for m in rx.finditer(T):
                start = m.start() - i
                key = (name, start)
                if key in seen:
                    continue
                seen.add(key)
                r = score(T, start)
                if r and r[0] > 0:
                    best.append((r[0], r[1], name, start, T[max(0, start):start + n]))
        if len(best) > 5000:
            best.sort(reverse=True); best = best[:a.top * 4]
        if nb % 200 == 0:
            print(f'  {nb} books, {letters / 1e6:.0f} M letters; best so far {max([b[0] for b in best], default=0):.1f}', flush=True)
    best.sort(reverse=True)
    print(f'done: {nb} books, {letters / 1e6:.0f} M letters. Perfect score {3 * nsure + sum(W.get(s["conf"], 0) for s in slots if s["conf"] in ("probable", "guess")):.0f}.')
    for sc, ms, name, start, txt in best[:a.top]:
        print(f'{sc:6.1f}  {ms:2d} sure letters missed  {name} @{start}\n        {txt}')


if __name__ == '__main__':
    main()
