"""Apply key.tsv to transcription.txt (standard library only).

    python decode.py            print the key's output, line by line (clear words kept in [ ])
    python decode.py --check    check decryption.txt; compare the key's output with the cipher words of reading.md,
                                run by run, list every word that differs and check it is marked [ ] and declared
                                below; print the counts (from the key, and from the image alone)

One two-figure number stands for one letter. For a doubtful figure {a/b} the first shape is used. A number the key
leaves open (13, 46, 71: tied votes) or the number lost under the punch hole ({??}) prints as ?.
Words are compared over letters (accents, case and punctuation dropped; u/v and i/j folded, as docs/_replay.py does).
"""
import sys, re, difflib, unicodedata
from pathlib import Path

HERE = Path(__file__).parent

# Every word of the reading that is not the key's output, by message, as (key output, reading). Each is a hole in the
# count: a wrong, missing or extra number on the telegram, an open number (13, 46, 71) or the lost number (NOTES.md).
DECLARED = {
    'no997': [('ha?', 'hay'), ('?equisistlan', 'tequisistlan')],
    'no79': [('ata?ue', 'ataque'), ('psazas', 'plazas'), ('refueuzos', 'refuerzos'), ('salcna', 'salina'),
             ('do', 'de'), ('llguen', 'lleguen'), ('diput?do', 'diputado'), ('fecca', 'fecha')],
    'no1': [('attque', 'ataque'), ('pro?imo', 'proximo'), ('rnemigo', 'enemigo'), ('simfltaneo', 'simultaneo'),
            ('posiseones', 'posiciones'), ('gial', 'gral'), ('lpez', 'lopez'), ('confusiion', 'confusion'),
            ('lluaremob', 'lleuaremos'), ('nuess', 'nuestros'), ('goiones', 'guiones'), ('azoles', 'azules'),
            ('?uspender', 'suspender'), ('blaca', 'blanca'), ('uigiia', 'uigia'), ('guorrnician', 'guarnicion'),
            ('posiceon', 'posicion'), ('dist?ntiuo', 'distintiuo'), ('amaeecer', 'amanecer'), ('atgcando', 'atacando')],
}


def rows(name):
    return [l.rstrip('\n').split('\t') for l in (HERE / name).read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')]


KEY = {r[0]: r[1] for r in rows('key.tsv')} if (HERE / 'key.tsv').exists() else {}


def tokens(text):
    """-> [('c', clear words) | ('n', number, doubtful)] for one line; struck items dropped."""
    s = re.sub(r'~[^~]*~', ' ', text)
    out = []
    for t in re.findall(r'\[[^\]]*\]|\{[^}]*\}|\d\d', s):
        if t.startswith('['):
            out.append(('c', t[1:-1]))
        elif t.startswith('{'):
            out.append(('n', t[1:-1].split('/')[0], True))
        else:
            out.append(('n', t, False))
    return out


def segments(label):
    """-> [('c', text) | ('n', [(number, doubtful), ...])]: the message as clear blocks and cipher runs."""
    segs = []
    for lab, pg, ln, text in rows('transcription.txt'):
        if lab != label:
            continue
        for t in tokens(text):
            if t[0] == 'c':
                if segs and segs[-1][0] == 'c':
                    segs[-1] = ('c', segs[-1][1] + ' ' + t[1])
                else:
                    segs.append(('c', t[1]))
            else:
                if segs and segs[-1][0] == 'n':
                    segs[-1][1].append((t[1], t[2]))
                else:
                    segs.append(('n', [(t[1], t[2])]))
    return segs


def value(num):
    return '?' if num == '??' else KEY.get(num, '?')


def output():
    out = []
    for lab, pg, ln, text in rows('transcription.txt'):
        out.append(f'{lab}\t{pg}\t{ln}\t' + ' '.join('[' + t[1] + ']' if t[0] == 'c' else value(t[1])
                                                      for t in tokens(text)) + '\n')
    return ''.join(out)


def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and (c.isalpha() or c == '?'))
    return s.replace('v', 'u').replace('j', 'i')


def reading_runs():
    """{label: [[reading words of run 1], ...]}: '## <label>' sections of reading.md, split at the { } clear blocks."""
    out, lab = {}, None
    for l in (HERE / 'reading.md').read_text(encoding='utf-8').splitlines():
        m = re.match(r'## (\S+)', l)
        if m:
            lab = m.group(1); out[lab] = []
        elif lab and l.strip() and l[0] not in '>(#':
            for seg in re.split(r'\{[^}]*\}', l):
                if seg.split():
                    out[lab].append(seg.split())
    return out


def compare(keyrun, words):
    """keyrun: [(letter, doubtful)] of one cipher run; words: its reading words.
    -> [(key output, reading, exact, doubtful)] per reading word."""
    k = ''.join(fold(c) or '?' for c, d in keyrun)
    dk = [d for c, d in keyrun]
    r = ''.join(fold(w).replace('?', '') for w in words)
    bounds, pos = [], 0
    for w in words:
        n = len(fold(w).replace('?', '')); bounds.append((pos, pos + n)); pos += n
    sm = difflib.SequenceMatcher(None, k, r, autojunk=False)
    r2k = {}
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == 'equal':
            for i in range(b2 - b1):
                r2k[b1 + i] = a1 + i
    res = []
    for (s, e), w in zip(bounds, words):
        exact = all(j in r2k for j in range(s, e)) and (e - s) > 0 and \
            all(r2k[j + 1] == r2k[j] + 1 for j in range(s, e - 1))
        # the key letters this word spans: from the key position of its first letter to that of its last
        ks = [r2k[j] for j in range(s, e) if j in r2k]
        if exact:
            a, b = r2k[s], r2k[e - 1] + 1
            # an extra key letter just inside the word boundary would show as a gap: exact needs a contiguous span
        else:
            prev = [r2k[j] for j in range(0, s) if j in r2k]
            nxt = [r2k[j] for j in range(e, len(r)) if j in r2k]
            a = prev[-1] + 1 if prev else 0
            b = nxt[0] if nxt else len(k)
        res.append((k[a:b], fold(w).replace('?', ''), exact, any(dk[a:b])))
    # an exact word next to unaligned key letters (an extra number between words) is not exact
    for i, (kk, rr, ex, d) in enumerate(res):
        if ex and kk != rr:
            res[i] = (kk, rr, False, d)
    return res


def check():
    text = output()
    kept = ''.join('\t'.join(r) + '\n' for r in rows('decryption.txt'))
    ok = kept == text
    print('decryption.txt matches the key output:', ok)
    runs = reading_runs()
    T = {'words': 0, 'read': 0, 'image': 0}
    for lab in ('no997', 'no79', 'no1'):
        krs = [[(value(v), d) for v, d in x] for kind, x in segments(lab) if kind == 'n']
        rr = runs.get(lab, [])
        if len(krs) != len(rr):
            print(f'{lab}: {len(krs)} cipher runs but {len(rr)} reading runs'); ok = False; continue
        res = [x for kr, words in zip(krs, rr) for x in compare(kr, words)]
        raw = [w for words in rr for w in words]
        diffs = [(kk, rr_) for kk, rr_, ex, d in res if not ex]
        unmarked = [w for (kk, rr_, ex, d), w in zip(res, raw) if not ex and not (w.startswith('[') and w.rstrip('.,').endswith(']'))]
        n, rd = len(res), sum(ex for _, _, ex, _ in res)
        im = sum(ex and not d for _, _, ex, d in res)
        flag = 'as declared' if diffs == DECLARED.get(lab, []) else 'NOT AS DECLARED'
        print(f'{lab}: {n} cipher words; from the key {rd} ({100 * rd / n:.1f}%); from the image alone {im}; '
              f'{len(diffs)} holes ({flag}): {diffs}')
        if unmarked:
            print('  unmarked differences:', unmarked); ok = False
        ok &= diffs == DECLARED.get(lab, [])
        T['words'] += n; T['read'] += rd; T['image'] += im
    print(f"all: {T['words']} cipher words; from the key {T['read']} ({100 * T['read'] / T['words']:.1f}%); "
          f"from the image alone {T['image']} ({100 * T['image'] / T['words']:.1f}%)")
    return 0 if ok else 1


if __name__ == '__main__':
    if '--check' in sys.argv:
        sys.exit(check())
    print(output(), end='')
