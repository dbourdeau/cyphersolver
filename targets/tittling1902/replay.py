"""Key replay for the Tittling postcard of 1 October 1902 (catalogue 7263).

Adapter for docs/_replay.py: `python docs/_replay.py tittling1902 --check` applies key.tsv to transcription.txt and
compares the result with reading_de.md, in three parts: the salutation initials, the message (34 cipher words) and the
closing initials. A doubtful sign [x|y] is replayed with its first listed reading; where the reading takes the second
(o for an a-shaped sign), the letter is bracketed in the reading. The lone sign at the end of line 1 is joined to the
word before it. h" (h with two dots) is u-umlaut. `&` has no value in the key.

Run directly, `python3 targets/tittling1902/replay.py` checks that decryption.tsv and validation.tsv are the key's
output, that the counts in profile.json are those of the decryption, and the hashes in SHA256SUMS.txt (line ends
normalised, so a CRLF checkout gives the same result); `--write` regenerates the three files.
"""
import argparse, csv, hashlib, itertools, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading_de.md'}
JOIN = ('1', 3)              # line 1, token 4 (the lone a-shaped sign) belongs to token 3 (Nmcuafttmg)
BODY_END = 'Gstt.'           # the message ends with this word on line 6; the closing initials follow
SKIP_HASH = ('SHA256SUMS.txt', 'replay.json', 'replay.tsv', 'profile.json', 'NOTES.md', 'PRIOR_ART.md')  # edited by reviewers


def _read(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def key():
    k = {}
    for r in csv.DictReader(_read('key.tsv').splitlines(), delimiter='\t'):
        if r['cipher'] != '*':
            k[r['cipher']] = r['plain']
    return k


def lines():
    out = []
    for l in _read('transcription.txt').splitlines():
        if l.startswith('#') or not l.strip(): continue
        lab, txt = l.split('\t', 1)
        out.append((lab, txt))
    return out


def signs(word):
    """[(unit, [alternatives])] of one cipher word as transcribed; unit is the sign as written."""
    out, i, w = [], 0, word.replace('^', '')
    while i < len(w):
        c = w[i]
        if c == '[':
            j = w.index(']', i); alts = w[i + 1:j].split('|'); i = j + 1
            if max(len(a) for a in alts) > 1:                      # a whole word read three ways: its first reading
                out += [(ch, [ch]) for ch in alts[0]]
            else:
                out.append(('|'.join(alts), alts))
            continue
        if i + 1 < len(w) and w[i + 1] == '"':
            out.append((c + '"', [c + '"'])); i += 2; continue
        if c.isalpha() or c == '&':
            out.append((c, [c]))
        i += 1
    return out


def value(sign, k):
    if sign == '&': return None
    low = sign if sign.endswith('"') else sign.lower()
    return k.get(low, low)


def words():
    """[(part, line, n, cipher word)] in text order; part is salutation, message or closing."""
    out, part, n = [], 'salutation', 0
    for lab, txt in lines():
        if lab == 'date': continue
        toks = txt.split()
        if lab == JOIN[0]:
            toks[JOIN[1] - 1] = toks[JOIN[1] - 1] + toks[JOIN[1]]; del toks[JOIN[1]]
        for t in toks:
            if lab != 'salutation' and part == 'salutation': part = 'message'
            n += part == 'message'
            out.append((part, lab, n if part == 'message' else '', t))
            if t == BODY_END: part = 'closing'
    return out


def mechanical():
    k, parts = key(), {}
    for part, lab, n, w in words():
        parts.setdefault(part, []).append([(u, value(alts[0], k)) for u, alts in signs(w)])
    return [(p, parts[p]) for p in ('salutation', 'message', 'closing')]


def reading():
    paras = [p.strip() for p in _read('reading_de.md').split('\n\n') if p.strip()]
    assert paras[0].startswith('{'), 'first paragraph is the clear date'
    return dict(zip(('salutation', 'message', 'closing'), paras[1:4]))


def outputs(w, k):
    """Every decryption the listed alternatives allow (first = first listed signs)."""
    opts = [[(value(a, k) or '?') for a in alts] for _, alts in signs(w)]
    return [''.join(p) for p in itertools.product(*opts)]


def fold(s):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalpha())


def reading_words():
    r = reading()
    return {p: r[p].split() for p in r}


def classify(w, rw, k):
    outs = outputs(w, k)
    if '…' in rw or '..' in rw: return 'unread'
    if '[' in rw:
        plain = fold(rw)
        if fold(re.sub(r'\[[^\]]*\]', '', rw)) == '' : return 'context'
        if plain in [fold(o) for o in outs[1:]]: return 'second listed sign'
        return 'marked'
    return 'exact' if fold(rw) == fold(outs[0]) else 'DIFFERS'


def decryption_rows():
    k, rw, rows, idx = key(), reading_words(), [], {'salutation': 0, 'message': 0, 'closing': 0}
    for part, lab, n, w in words():
        r = rw[part][idx[part]]; idx[part] += 1
        outs = outputs(w, k)
        cls = classify(w, r, k)
        if part != 'message': cls = 'initial (outside the count)' + ('' if cls == 'exact' else ', ' + cls)
        rows.append([part, lab, str(n), w, ' '.join(f'{u}={value(a[0], k) or "?"}' for u, a in signs(w)),
                     outs[0], ' '.join(sorted(set(outs[1:]) - {outs[0]})), r, cls])
    for p in idx:
        assert idx[p] == len(rw[p]), (p, idx[p], len(rw[p]))
    return rows


def validation_lines():
    """One line per cipher sign of the message: sign TAB letter of the reading ('?' = not counted as read)."""
    k = key(); out = ['# model: de-modern', '# source: transcription.txt (message, 34 words) and reading_de.md',
                      '# note: Signs lower-cased (the key ignores case). ? marks the signs of the unread word, of the word [Uhr] '
                      'supplied from context, and the three a-shaped signs the reading takes as o. Initials left out.']
    for row in decryption_rows():
        part, _, _, w, _, _, _, r, cls = row
        if part != 'message': continue
        for u, alts in signs(w):
            v = value(alts[0], k)
            unread = cls in ('unread', 'context') or (len(alts) > 1 and cls == 'second listed sign' and set(alts) == {'a', 'o'})
            out.append(f'{alts[0].lower()}\t{"?" if unread else v}')
    return out


def counts():
    rows = [r for r in decryption_rows() if r[0] == 'message']
    exact = sum(r[8] == 'exact' for r in rows)
    alt = sum(r[8] in ('exact', 'second listed sign') for r in rows)
    return dict(cipher_words=len(rows), exact=exact, holes=len(rows) - exact, with_second_listed=alt,
                differs=sum(r[8] == 'DIFFERS' for r in rows))


def sha_lines():
    out = []
    for root, dirs, files in os.walk(HERE):
        dirs[:] = sorted(d for d in dirs if d != '__pycache__')
        for f in sorted(files):
            if f in SKIP_HASH or f.endswith('.pyc'): continue
            p = os.path.join(root, f)
            data = open(p, 'rb').read().replace(b'\r\n', b'\n')
            out.append(f'{hashlib.sha256(data).hexdigest()}  {os.path.relpath(p, HERE).replace(os.sep, "/")}')
    return out


def _save_or_check(name, lines_, write):
    content = '\n'.join(lines_) + '\n'
    p = os.path.join(HERE, name)
    if write:
        with open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(content)
        return True
    return _read(name).replace('\r\n', '\n') == content


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--write', action='store_true'); a = ap.parse_args()
    head = ['part\tline\tword\tcipher\tsigns (first listed)\tkey output\tother outputs of listed signs\treading\tclass']
    ok = True
    for name, lines_ in (('decryption.tsv', head + ['\t'.join(r) for r in decryption_rows()]),
                         ('validation.tsv', validation_lines())):
        same = _save_or_check(name, lines_, a.write)
        print(f'{name}: ' + ('written' if a.write else ('is the key output' if same else 'DIFFERS from the key output')))
        ok &= same
    c = counts()
    print(f"message: {c['cipher_words']} cipher words, {c['exact']} exact from the key, {c['holes']} holes "
          f"({c['with_second_listed']} with the second listed a/o reading); unmarked differences {c['differs']}")
    ok &= c['differs'] == 0
    prof = json.loads(_read('profile.json'))
    t = prof['outcome']['texts'][0]
    same = (t['cipher_words'], t['holes']) == (c['cipher_words'], c['holes']) and abs(t['read_share'] - c['exact'] / c['cipher_words']) < 1e-4
    print('profile.json counts: ' + ('match' if same else 'DO NOT match'))
    ok &= same
    if a.write:
        _save_or_check('SHA256SUMS.txt', sha_lines(), True); print('SHA256SUMS.txt: written')
    else:
        same = _save_or_check('SHA256SUMS.txt', sha_lines(), False)
        print('SHA256SUMS.txt: ' + ('all files match' if same else 'MISMATCH'))
        ok &= same
    raise SystemExit(0 if ok else 1)


if __name__ == '__main__':
    main()
