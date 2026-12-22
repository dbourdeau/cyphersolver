"""Apply key.tsv to transcription.txt, unit by unit, nothing edited: prints the decryption and checks it against
decryption.txt.  Then counts the reading's cipher words and holes.
    python targets/canterac1824/replay.py
Also the adapter for docs/_replay.py: one label per cipher run (the runs are cut by the clear 'U.' of the print), one
unit per word because the cipher has no word division; ll is one unit; x has the single value r."""
import pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    k = {}
    for l in (D / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or l.startswith('cipher\t') or not l.strip(): continue
        c, p, _ = l.split('\t'); k[c] = p
    return k


def _runs():
    body = [l for l in (D / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    t = ' '.join(body).replace('Hasta ahora', '')
    out = []
    for r in t.split('U.'):
        r = r.replace('ll', 'L'); out.append(['ll' if c == 'L' else c for c in r if c.isalpha() or c == 'ñ'])
    return out


def mechanical():
    k = _key()
    return [(f'run{i + 1}', [[(u, k.get(u))] for u in r]) for i, r in enumerate(_runs())]


def reading():
    s = (D / 'reading.md').read_text(encoding='utf-8')
    t = s.split('<!-- replay -->')[1].split('<!-- /replay -->')[0]
    return {f'run{i + 1}': ' '.join(p.split()) for i, p in enumerate(t.split('U.'))}
if __name__ == '__main__':
    K = {}
    for l in (D / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or l.startswith('cipher\t') or not l.strip(): continue
        c, p, _ = l.split('\t'); K[c] = p
    lines = [l for l in (D / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    out = []
    for l in lines:
        l = l.replace('Hasta ahora', '#H#')
        s, i = '', 0
        while i < len(l):
            if l.startswith('ll', i): s += K['ll']; i += 2; continue
            if l.startswith('#H#', i): s += 'Hasta ahora'; i += 3; continue
            if l.startswith('U.', i): s += 'U.'; i += 2; continue
            c = l[i]; s += K.get(c, c); i += 1
        out.append(s)
    text = '\n'.join(out) + '\n'
    ref = (D / 'decryption.txt').read_text(encoding='utf-8')
    body = '\n'.join(l for l in ref.splitlines() if not l.startswith('#')) + '\n'
    print(text, end='')
    print('decryption.txt matches:', body == text)
    r = (D / 'reading.md').read_text(encoding='utf-8')
    sp = r.split('<!-- replay -->')[1].split('<!-- /replay -->')[0]
    words = [w for w in re.findall(r"[^\s]+", sp.replace('Hasta ahora', '').replace('U.', '')) if re.search(r'\w|\?', w)]
    holes = [w for w in words if '[' in w]
    print(f'cipher words {len(words)}, holes {len(holes)}, read {len(words)-len(holes)} = {(len(words)-len(holes))/len(words):.3f}')
    sys.exit(0 if body == text else 1)
