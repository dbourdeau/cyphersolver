"""Apply key.tsv to transcription_1675-04-10_received.txt (the letter as Fagel received it) and count what the key alone reads.

    python received.py           writes decryption_1675-04-10_received.tsv (the unedited output of the key beside the clerk's words)
    python received.py --check   makes it again, compares, checks the reading against it and recounts

The clerk's words stand after "=" in the transcription. They are printed for comparison only: a word counts as read when the
key gives it, and as a hole when a figure is wrong, whatever the clerk wrote."""
import json, pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent
KEY = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    p = l.split('\t')
    if not l.startswith('#') and len(p) > 3 and p[0] != 'alphabet':
        KEY[p[0], p[1]] = p[2]


def rows():
    side = table = ''
    for l in (H / 'transcription_1675-04-10_received.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('@'):
            side = l[1:].strip()
        elif re.fullmatch(r'#\d', l):
            table = l[1]
        elif l and not l.startswith('# '):
            clear = re.match(r'\[([^\]]*)\]\s*', l)
            rest = l[clear.end():] if clear else l
            if '=' not in rest:
                yield side, '', '', '', '', clear[1] if clear else rest
                continue
            nums, clerk = (x.strip() for x in rest.split('=', 1))
            n = nums.split()
            code = len(n) == 1 and len(n[0]) == 3
            out = '{' + KEY['code', n[0]] + '}' if code else ''.join(KEY.get((table, x), '#') for x in n)
            yield side, '-' if code else table, ','.join(n), out, clerk, clear[1] if clear else ''


def table_text():
    return 'side\ttable\tnumbers\tkey output\tclerk\tclear text before\n' + ''.join('\t'.join(r) + '\n' for r in rows())


fold = lambda s: re.sub('[^a-z#]', '', s.lower()).replace('v', 'u').replace('j', 'i')

if __name__ == '__main__':
    out = H / 'decryption_1675-04-10_received.tsv'
    if '--check' not in sys.argv:
        out.write_text(table_text(), encoding='utf-8', newline='\n'); sys.exit()
    ok = out.read_text(encoding='utf-8') == table_text()
    body = (H / 'reading_1675-04-10_received.md').read_text(encoding='utf-8').split('\n## Reading\n', 1)[1]
    words = [w for s in re.findall(r'\*([^*]+)\*', body.replace('**', '')) for w in re.findall(r'\{[^}]*\}|\S+', s)]
    cipher = [r[3] for r in rows() if r[2]]
    ok &= len(words) == len(cipher)
    for a, b in zip(cipher, words):
        if '[' not in b and fold(a) != fold(b):
            ok = False; print('not marked:', a, b)
    holes = sum('[' in w for w in words)
    t = [t for t in json.loads((H / 'profile.json').read_text(encoding='utf-8'))['outcome']['texts'] if t['doc'] == '1675-04-10-received'][0]
    ok &= (len(words), holes) == (t['cipher_words'], 4)  # 4 strict key-alone holes (0 after PR #4889 recount.py)
    print(f'{len(words)} cipher words, {holes} holes, read share {(len(words) - holes) / len(words):.4f}')
    print('result:', 'ok' if ok else 'DIFFERS')
    sys.exit(0 if ok else 1)
