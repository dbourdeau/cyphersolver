"""Two counts of papers 1 to 5: the words the key gives alone, and the words read when the clear copies of the time count too.
Standard library only. Changes no other file.
    python medellin_clear_count.py            write medellin_clear_words.tsv and print the counts
    python medellin_clear_count.py --check    compare medellin_clear_words.tsv, and the counts with profile.json

Rule (Daniel Bourdeau, #4889): a word also counts as read when it stands in a clear copy of the same message.
A hole of the reading counts here only if
  1. the clear copy has the same word there (letters compared after folding the spelling of the time: b/v/u, i/y, h, c/z, n/m before p and f, ph/f, rr/r);
  2. that word stands between the nearest words that the key gives on its left and on its right, both found in the copy within three words of it;
  3. the letters that the cipher does give are letters of that word, in order.
Every other hole stays a hole. The number of words of each paper is the one in profile.json; the script counts the holes."""
import difflib, json, pathlib, re, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
# a misspelt word of the cipher, followed in the reading by the word meant
SLIPS = {'hever': 'haver', 'varios': 'barrios', 'avisi': 'avisa', 'enorahena': 'enhorabuena'}


def fold(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ç', 'z'))
    s = re.sub('[^a-z0-9]', '', s).replace('ph', 'f').replace('h', '').replace('y', 'i')
    s = re.sub('[vb]', 'u', s).replace('z', 'c').replace('j', 'i')
    s = re.sub('m(?=[pfuq])', 'n', s)
    return re.sub(r'([a-z])\1', r'\1', s)


def subseq(a, b):
    it = iter(b)
    return all(c in it for c in a)


def copies():
    out, cur = {}, None
    for l in rd('medellin_clear_copies.txt').splitlines():
        if l.startswith('## Paper'): cur = int(l[9]); out[cur] = ''
        elif cur and not l.startswith('#'): out[cur] += ' ' + l
    t = ' '.join(rd(f'medellin_clear_copy_f75{x}.txt').split('\n', 1)[1] for x in 'rv')
    out[5] = re.sub(r'[\[\]]', '', t).replace('Vuestra Eminencia', 'VEm').replace('minuta do', 'minutado')
    return {k: re.findall(r'\w+', v) for k, v in out.items()}


def readings():
    """paper -> [(word shown, letters given by the cipher, word wanted, hole?)]"""
    out = {}
    for sec in rd('medellin_reading.md').split('\n## ')[1:]:
        n = int(sec[6]); b = re.sub(r'V\. E(m?)\.', r'VE\1', sec.split('\n', 1)[1]); W = []; depth = 0
        b = re.sub(r'(%s) \[\w+\]' % '|'.join(SLIPS), r'\1', b)
        for w in b.split():
            if not re.search(r'\w', w): continue
            seen, o = '', depth
            for c in w:
                if c == '[': depth += 1
                elif c == ']': depth -= 1
                elif not depth: seen += c
            bare = re.sub(r'[^\w]', '', w); slip = bare in SLIPS
            W.append((w.strip('.,;:()?'), '' if slip else seen, SLIPS.get(bare, bare), bool(o or '[' in w or slip)))
        out[n] = W
    sec = rd('medellin_reading_3.md').split('## Paper 5')[1].split('\n## ')[0]
    out[5] = [(w.strip('.,;:?'), '', re.sub(r'\W', '', w), '{' in w) for l in sec.splitlines() if l.startswith('> ') for w in l[2:].split() if re.search(r'\w', w)]
    return out


def main():
    R, C = readings(), copies(); rows = ['paper\tword\tin the clear copy\tbefore\tafter\tcounts']; got = {}
    for n in sorted(R):
        A = [fold(w[2]) for w in R[n]]; B = [fold(w) for w in C[n]]; at = {}
        for i, j, k in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
            for d in range(k): at[i + d] = j + d
        ok = 0; holes = 0
        for i, (show, seen, want, hole) in enumerate(R[n]):
            if not hole: continue
            holes += 1; j = at.get(i)
            l = next((x for x in range(i - 1, -1, -1) if not R[n][x][3] and x in at), None)
            r = next((x for x in range(i + 1, len(A)) if not R[n][x][3] and x in at), None)
            good = j is not None and all(x is None or 0 < (j - at[x]) * s <= 3 + abs(i - x) - 1 for x, s in ((l, 1), (r, -1))) and subseq(fold(seen), B[j])
            ok += good
            nb = [C[n][at[x]] if x is not None else '-' for x in (l, r)]
            rows.append(f"{n}\t{show}\t{C[n][j] if j is not None else '-'}\t{nb[0]}\t{nb[1]}\t{'yes' if good else 'no'}")
        got[n] = (holes, holes - ok)
    text = '\n'.join(rows) + '\n'; f = H / 'medellin_clear_words.tsv'; bad = 0
    if '--check' in sys.argv:
        bad = f.read_text(encoding='utf-8') != text; print('medellin_clear_words.tsv', 'DIFFERS' if bad else 'same')
    else: f.write_text(text, encoding='utf-8', newline='\n')
    P = {t['doc']: t for t in json.loads(rd('profile.json'))['outcome']['texts']}
    for n, (key, both) in got.items():
        p = P[f'paper{n}']; w = p['cipher_words']
        print(f'Paper {n}: {w} words; key alone {w - key} ({(w - key) / w:.3f}); with the clear copy {w - both} ({(w - both) / w:.3f})')
        if '--check' in sys.argv and (p['holes'], p['read_share']) != (both, round((w - both) / w, 3)): bad = 1; print('  profile.json DIFFERS')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
