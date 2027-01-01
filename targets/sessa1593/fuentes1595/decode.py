"""Applies key.tsv to transcription.txt, compares it with words.tsv and counts. Maintainers' own script; it reads data files only.

    python decode.py            writes decryption.txt and prints the count
"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
KEY = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l and l[0] != '#' and not l.startswith('sign\t'):
        s, v, src = l.split('\t')[:3]; KEY[s] = (v, src)
VOW = 'aeiou'


def value(t, strict=False):
    """Text of one group with its marks; None when the key has no value (strict: also when the value is a hole)."""
    t = t.replace('¿', '').replace('?', '')
    t = re.sub(r'^(\d)"(\d)', r'\1\2"', t)               # 4"6: the dots stand between the two figures
    if t == '2y': return 'or'
    if t in KEY:
        v, src = KEY[t]
        return None if src == 'open' or strict and src == 'hole' else v.replace(' ', '')
    base = next((t[:n] for n in range(len(t), 0, -1) if t[:n] in KEY), None)
    if base is None: return None
    v, src = KEY[base]
    if src == 'open' or strict and src == 'hole': return None
    v = v.replace(' ', '')
    for m in t[len(base):]:
        if m == '.': v += 'n'
        elif m == ':': v += 'r'
        elif m == '^': v += 's'
        elif m == "'": v += 'l'
        elif m == '"': v = v[0] + v
        elif m == 'r': v = v[0] + 'r' + v[1:]          # 68r pro
        elif m == 'h': v = v[0] + 'h' + v[1:]          # 16h cho
        elif m == 'e': v = v + 'a'
        elif m == 'o': v += 'o'
        elif m == 'n': v += 'n'
        else: return None
    return v


def lines():
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#': yield l.split()[0], l.split()[1:]


def words():
    for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#' and not l.startswith('line\t'): yield l.split('\t')


def fold(s): return s.replace('v', 'u').replace('j', 'i').replace('ñ', 'nn').replace(' ', '').lower()


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    (H / 'decryption.txt').write_text('# key.tsv on transcription.txt. <..> = no value; a group with ? is partly in the binding\n' + ''.join(
        ln + ' ' + ' '.join((value(t) or '<' + t + '>') + ('?' if '?' in t else '') for t in ts) + '\n' for ln, ts in lines()), encoding='utf-8', newline='\n')
    sig = {}
    for ln, s, w, g, c in words(): sig.setdefault(ln, []).extend(s.split())
    bad = [ln for ln, ts in lines() if sig[ln] != ts]
    tot = ok = 0
    for ln, s, w, g, c in words():
        if g == '-': continue
        n = len(w.split()); tot += n; ok += n * (c == '1')
        d = ''.join(value(t, True) or '#' for t in s.split())
        if c == '1' and fold(d) != fold(w): bad.append(f'{ln}: {s} = {d}, not {w}')
    print('signs', sum(len(t) for _, t in lines()), '; lines or words that differ:', bad or 0)
    print(f'words {tot}, whole {ok} = {100 * ok / tot:.1f}%')
