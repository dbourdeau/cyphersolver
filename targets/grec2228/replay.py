"""Key replay adapter (docs/_replay.py). The cipher spells by sound, so both sides are respelled by sound before the comparison:
η ι υ = i, ω ο = o, αι = e, double consonants single, υ after α or ε = b; ordinary letters are kept only as anchors."""
import pathlib, re, unicodedata, sys
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.tsv', 'reading': 'reading.txt'}
LAT = dict(zip('αβγδεζηθικλμνξοπρστυφχψω', 'abgdezihiklmnxoprstifcqo'))

HEADINGS = ('μον', 'α μον')

def bare(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ').replace('ϛ', 'στ')

def letters(s, edited=False, full=0):
    """one romanised letter for each Greek letter; '' for a letter that adds no sound. The cipher writes ε for αι and ι for οι;
    ει and οι it writes now in full, now as ι. In the edited reading (one word at a time) the digraphs are resolved, except where the
    signs of the same recipe have the word with the digraph in full (no difference in sound)."""
    out = []; k = -1
    for i, c in enumerate(s):
        p = s[i-1] if i else ''; n = s[i+1] if i + 1 < len(s) else ''
        if n == 'ι' and c in 'αεο': k += 1                       # k-th digraph of the word; full is a bit mask
        dig = edited and not full >> max(k, 0) & 1
        if c == 'υ' and p == 'ο': v = 'u'
        elif c == 'υ' and p in 'αε' and p: v = 'b'
        elif edited and c == p and c not in 'αεηιουω': v = ''
        elif dig and c == 'α' and n == 'ι': v = ''
        elif dig and c == 'ι' and p == 'α': v = 'e'
        elif dig and n == 'ι' and c in 'εο': v = ''
        else: v = LAT.get(c, '')
        out.append(v)
    return out

def mechanical():
    k = decode.key(); items = []; cur = None
    for ref, row in decode.lines():
        if ref.endswith('i'): continue
        for kind, t, struck in row:
            if kind == 'item': cur = (t, []); items.append(cur)
            elif struck or kind in ('number', 'point') or t in HEADINGS: continue
            elif kind == 'sign': cur[1].append((t, bare(k.get(t, '#'))))
            else: cur[1].extend((None, c) for c in bare(t).replace('αι', 'ε') if c.isalpha())
    out = []
    for name, u in items:
        v = letters(''.join(c for _, c in u))
        out.append((name, [[(t, 'i' if t == 'υ3' else x) for (t, _), x in zip(u, v)]]))
    return out

def reading():
    out = {}; cip = {n: ''.join(x for _, x in ws[0] if x) for n, ws in mechanical()}
    for m in re.finditer(r'^(R\d\d) [^\n]*\n([^\n]+)', (H/'reading.txt').read_text(encoding='utf8'), re.M):
        t = re.sub(r'\(\?\)|[†"“”]', '', m[2])
        ws = []; at = 0; c = cip[m[1]]
        for w in t.split():
            flat = bare(w); idx = [i for i, ch in enumerate(flat) if ch in LAT]
            if ''.join(flat[i] for i in idx) == 'πιη': idx = idx[:2]; flat = flat[:idx[1]+1]      # πιῇ, one syllable, written πι
            s = ''.join(flat[i] for i in idx); best = None
            for full in range(4 if bare(re.sub(r"\[.*?\]", "", w)).strip(".,·;") else 0):                                   # which digraphs of the word are written in full
                v = letters(s, True, full); f = c.find(''.join(v), max(at - 2, 0), at + len(v) + min(6, 2 * len(s)))
                if f >= 0 and (best is None or f < best[0]): best = (f, v)
            if best: at = best[0] + len(''.join(best[1]))
            else: at += len(letters(bare(re.sub(r'\[.*?\]', '', w)))) - 1
            v = dict(zip(idx, best[1] if best else letters(s, True)))
            ws.append(''.join(v.get(i, ch) for i, ch in enumerate(flat)))
        out[m[1]] = ' '.join(ws)
    return out
