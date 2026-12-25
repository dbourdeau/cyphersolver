"""Apply key.tsv (values of Kroll's codebook, NA 1.02.20 inv. 785) to transcription.txt. Python standard library only.

    python decode.py           writes decryption.txt
    python decode.py --check   makes it again and compares; compares the letters of reading.md with it; counts the words

decryption.txt: one entry per group, "|" between them; blank entries (nulls) are left out; <...> = not in the book.
Only the groups between "begin des Briefs" and the end mark are message; the others are padding, given in ( ).
In reading.md a word with [ ] is a hole. Codebook rule (Nota, scan 0005): infinitive + g = noun, last e becomes i."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])


def texts(name, mark):
    d, k = {}, None
    for l in (H / name).read_text(encoding='utf-8').splitlines():
        if l.startswith(mark): k = l[len(mark):].strip(); d[k] = []
        elif k and l.strip(): d[k].append(l.strip())
    return d


def run(lines):
    inside, out, msg, n = False, [], [], 0
    for l in lines:
        row = []
        for g in l.split():
            n += 1; q = g.endswith('?'); v = KEY.get(g.rstrip('?'))
            if v is None: x = f'<{g}>'
            elif not v: continue
            else: x = v + ('?' if q else '')
            if v and v.startswith('['): inside = v.startswith('[begin'); row.append(v); continue
            row.append(x if inside else f'({x})')
            if inside: msg.append('#' if v is None else v)
        out.append(' | '.join(row))
    return out, msg, n


norm = lambda s: re.sub(r'[^a-z#]', '', s.lower())
if __name__ == '__main__':
    T = texts('transcription.txt', '@ '); R = texts('reading.md', '## ')
    out, bad = '# Output of the key, not corrected.\n', False
    for k, v in T.items():
        o, msg, n = run(v); out += f'\n@ {k}\n' + '\n'.join(o) + '\n'
        if '--check' in sys.argv:
            r = ' '.join(R[k]); w = r.replace('?Dit Ministerie', '?Dit] [?Ministerie').split()
            h = sum('[' in x for x in w)
            a = norm(''.join(msg)).replace('opvolgeng', 'opvolging')
            b = norm(re.sub(r'\[[^\]]*\]', '#', r))
            same = a == b; bad |= not same
            print(f'{k}: {n} groups; {len(w)} words, {h} holes, {(len(w) - h) / len(w):.3f}; reading', 'agrees with the key' if same else 'DIFFERS\n' + a + '\n' + b)
    f = H / 'decryption.txt'
    if '--check' not in sys.argv: f.write_text(out, encoding='utf-8', newline='\n')
    else:
        same = f.read_text(encoding='utf-8') == out; print('decryption.txt', 'same' if same else 'DIFFERS'); sys.exit(bad or not same)
