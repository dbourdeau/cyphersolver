"""Strict recount of lead 2330, 427 c. 237r, with the round-4 key on Jason Alan Merchant's transcription (lead2330/, no image opened).

    python3 targets/babbi1555/round4/recount_427_237r.py

His labels are turned into figures by the round-4 shape rule (9 -> 4, y -> 9, u -> 15 alone or 0 in a pair). In the decode `!3` is a figure
with no dot that will not pair: an error of the copy or of the page. In WORDS a word with * is a hole: the key does not give
it from his figures (his own restorations are holes too). A word with + rests on a figure he corrected on the image
(CONTRIBUTOR_NOTES.md, 10 Dec). Every other word must stand in the decode, in order, or the script stops.
"""
import csv, re
from pathlib import Path

H = Path(__file__).resolve().parent
K = {(r['sign'], r['dot']): r['value'] for r in csv.DictReader(open(H / 'key.tsv', encoding='utf-8'), delimiter='\t')}
WORDS = '''
L01: intendo da uno amico di fede che +hauendo V.Ecc.a non *so
L02: *ri *inteligentia *con *alcun *seminar detto *danari questo *Duca
L03: gli ha *messo per *spie atorno per *scoprire che
L04: pratiche sieno *protette e *ueder la *restitutione
L05: *di *78 che se *a *quale che *haueua gia in questo *stato
L06: se le uuole *scoprire V.Ecc.a puo *tener la +briglia
L07: in mano *con questo *tale *essendo *duna +famiglia
L08: da *laltra *forestierie et *massime
L09: per premio essendo *stato preso in *75
L10: quel *Sebastiano dal +Bagnio *quale lo facci *esaminare
L11: *sopra la pratica che *ha *tenuto questo *tesoriero
L12: *lomeo mirena et con uergilio *dalla riua di rua
L13: *darli la *fede di *uca et ad instantia di *cpi et *come
L14: *restassi *questa inuernata *73 li *non *fusse li *uergilio
L15: a il morena et che *inteligentia *habbi
L16: *al presente uergilio in quella *montagnia
L17: *meriut tre uolte il giorno si spediscie
L18: di *72 a la *31 di *lodeua e sempre
L19: *50 *scriue con man *propria
'''


def decode(l):
    """Cheapest cut: dotted figure = letter, undotted figures in pairs; an undotted figure alone costs most."""
    l = re.sub(r'\[del:[^\]]*\]', '', l)
    l = re.sub(r'[, ]', '', re.sub(r'\[([0-9yu])/[^\]]*\]', r'\1', l))
    f = [({'9': '4', 'y': '9'}.get(a, a), '.' in d, '^' in d) for a, d in re.findall(r'([0-9yu])([.^]*)', l)]
    best = [(0, None, '')] + [(1e9, None, '')] * len(f)
    for i, (a, b, u) in enumerate(f):
        o = [(1, 0 if (a, 'below') in K else 2, K.get((a, 'below'), '!' + a))] if b else [(1, 3, '!' + a + ' ')]
        if a == 'u':
            o.append((1, 0.3, 'm'))
        if i + 1 < len(f) and not b and not f[i + 1][1]:
            s = (a + f[i + 1][0]).replace('u', '0')
            n = u + f[i + 1][2]
            v = K.get((s, 'above' if n else 'none'))
            if n == 2 or (n == 1 and len(K.get((s, 'none'), 'xx')) == 1):
                o.append((2, 0.5 * (n == 1), '|'))
            elif v:
                o.append((2, 0, v if len(v) == 1 else f' <{v}> '))
            else:
                o.append((2, 1.5, f' [{s}{"^" * n}] '))
        for st, co, t in o:
            if best[i][0] + co < best[i + st][0]:
                best[i + st] = (best[i][0] + co, i, t)
    out, j = [], len(f)
    while j:
        out.append(best[j][2]); j = best[j][1]
    return re.sub(' +', ' ', ''.join(reversed(out))).strip()


src = H.parent / 'lead2330' / 'transcription_427_237r.txt'
dec = {l[:3]: decode(l[4:]) for l in open(src, encoding='utf-8') if re.match(r'L\d\d', l)}
text = re.sub(r'[^A-Za-z!0-9\[\]]', '', ''.join(dec.values())).lower()
pos = n = holes = plus = 0
for w in re.sub(r'L\d\d:', '', WORDS).split():
    n += 1
    if w[0] == '*':
        holes += 1
    elif w[0] == '+':
        plus += 1
    else:
        i = text.find(w.lower().replace('.', ''), pos)
        assert 0 <= i < pos + 45, (w, text[pos:pos + 50])
        pos = i + len(w.replace('.', ''))
for k, v in dec.items():
    print(k + ':', v)
print(f'427 c. 237r, strict: {n} words, {n - holes} read ({(n - holes) / n:.1%}), {holes} holes; {plus} of the read words rest on his image corrections')
