"""Apply key.tsv to the five transcriptions, nothing corrected, and count the words. Standard library only.
    python decode.py            write decryption/*.txt and print the count
    python decode.py --check    compare with them"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
KEY = {}
for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    s, v, kind, _ = r.split('\t')
    KEY[s] = (v, kind)
DOCS = ['1676-bergeyck', '1675-02-28', '1675-07-03', '1675-08-14', '1675-08-28', '1675-09-11', '1678-06-15']


def value(sign):
    """-> text of the key for the sign as written, None when it has no sure value, '' for a null."""
    v, kind = KEY.get(sign, (None, 'none'))
    return '' if kind == 'null' else None if kind in ('sense only', 'none') else v


def sign(token):
    """One token of a letter -> (sign as written or None, doubt mark or '', the sign or letters the reader takes)."""
    if token.startswith('+'): return None, '+', token[1:]
    if token in ('…', '?'): return '…', '…', None
    if '!' in token: a, b = token.rstrip('~?').split('!'); return a, '!', b
    if ':' in token: a, b = token.rstrip('~?').split(':'); return a, ':', b
    if token[-1] in '~?': return token.rstrip('~?'), token[-1], token.rstrip('~?')
    return token, '', token


def lines(doc):
    """-> [(line, [word])], word = clear text or a list of tokens; a word that runs on is joined to its first line."""
    out, run = [], None
    for l in (H / 'transcription' / (doc + '.txt')).read_text(encoding='utf-8').splitlines():
        if not l.strip() or l.startswith('#'): continue
        if doc == '1676-bergeyck':
            if l.startswith('@'): folio, n = l.split()[1], 0; continue
            n += 1
            row = []; out.append((f'{folio}.{n:02d}', row))
            for g in l.split('|'):
                toks = ['…' if t.endswith('?') else t for t in g.split('.') if t]   # 2? = only its beginning is seen
                open_word = toks.pop() if re.fullmatch('[a-z]{3,}', toks[-1]) else None   # muy, mas: written openly
                if toks: row.append(toks)
                if open_word: row.append('[' + open_word + ']')
            continue
        ref, *ws = l.split(); row = []; out.append((ref, row))
        ws = [x for x in ws if x != '=' and not re.fullmatch(r'\{[^}]*\}', x)]
        goes_on = bool(ws) and ws[-1].endswith('-') and ws[-1][0] != '['
        for i, x in enumerate(ws):
            if x[0] == '[': row.append(x); continue
            if i == len(ws) - 1 and goes_on: x = x[:-1]
            toks = [t for t in x.split('.') if t and not t.startswith('{')]
            if i == 0 and run is not None: run += toks; cur, run = run, None
            else: cur = toks; row.append(cur)
            if i == len(ws) - 1 and goes_on: run = cur
    return out


def show(token):
    s, m, _ = sign(token)
    if m == '+': return ''
    if m == '…' or '/' in token: return '_'
    v = sign(token)[2] if m == ':' else value(s)
    return ('{%s}' % s if v is None else v.replace(' ', '')) + ({'~': '~', '?': '?'}.get(m, ''))


def clean(word):
    """True when every sign is seen, as written, and has a sure value. (77:n 77:i is one sign, ni, shared by two words.)"""
    return all(sign(t)[1] in ('', ':') and value(sign(t)[0]) is not None for t in word)


def count(doc):
    if doc != '1676-bergeyck':
        ws = [x for _, row in lines(doc) for x in row if isinstance(x, list)]
        return sum(map(clean, ws)), len(ws)
    t = (H / 'reading/1676-bergeyck_words.txt').read_text(encoding='utf-8')
    t = ' '.join(l for l in t.splitlines() if l and l[0] not in '#@')
    ok = n = depth = 0
    for x in re.sub(r'= ', '', t).split():
        if x[0] == '*': continue   # written openly
        bad = depth or any(c in x for c in '[]{}?(')
        depth = max(0, depth + x.count('[') - x.count(']'))
        n += 1; ok += not bad
    return ok, n


if __name__ == '__main__':
    same = True; tot = [0, 0]
    for d in DOCS:
        text = ('# Output of the key for the signs as written, not corrected. ~ a sign partly or wholly covered by the binding, '
                '? a doubtful sign,\n# _ a sign that is not seen, {125} a sign without a sure value, *x* clear text. Nulls are left out.\n')
        for ref, row in lines(d):
            text += ref + ' ' + ' '.join('*' + x.strip('[]').replace('_', ' ') + '*' if isinstance(x, str) else ''.join(map(show, x)) for x in row) + '\n'
        f = H / 'decryption' / (d + '.txt')
        if '--check' in sys.argv: same &= f.read_text(encoding='utf-8') == text
        else: f.write_text(text, encoding='utf-8', newline='\n')
        ok, n = count(d); tot[0] += ok; tot[1] += n
        print(f'{d}: {ok} of {n} words ({100 * ok / n:.1f}%)')
    print(f'all: {tot[0]} of {tot[1]} ({100 * tot[0] / tot[1]:.1f}%)')
    if '--check' in sys.argv: print('same' if same else 'DIFFERS'); sys.exit(not same)
