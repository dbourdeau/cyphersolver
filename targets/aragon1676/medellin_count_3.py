"""Decode medellin_transcription_3.txt with medellin_key.tsv (unchanged) and count the sure words of medellin_reading_3.md.
Standard library only.
    python medellin_count_3.py            write medellin_decryption_3.txt, then check and count
    python medellin_count_3.py --check    compare medellin_decryption_3.txt, then check and count

A word outside { } is sure: its letters must stand, in order and with nothing between, in the decode, from signs that carry no doubt mark (?).
A word inside { } is a hole. The script fails if a word outside braces is not given by the signs, or rests on a doubtful one.
The control compares the decode with the clear copy of the time (ff. 75r-v) against 200 tables with the values shuffled among the signs."""
import difflib, pathlib, random, re, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
K = dict(r.split('\t')[:2] for r in (H / 'medellin_key.tsv').read_text(encoding='utf-8').splitlines()[1:])


def fold(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ñ', '1'))
    return re.sub('[^a-z01]', '', s).replace('v', 'u')          # ñ is kept apart (1); 0 = a sign with no value


def lines():
    for l in (H / 'medellin_transcription_3.txt').read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            a, s = l.split('\t')
            yield a, s.split()


def decode(signs, key):
    """[(value, sign is sure)]; xe cancels the sign before it."""
    out = []
    for k in signs:
        if k == '…': out.append(('…', False)); continue
        sure = '?' not in k
        k = k.replace('[cut]', '').rstrip('?')
        if k == 'xe':
            if out: out.pop()
            continue
        out.append((key.get(k, f'[{k}]'), sure))
    return out


def text(first):
    o = []
    for a, s in lines():
        if a.split('.')[0] in first:
            o += decode(s, K)
    return o


def main():
    dec = '# Output of medellin_key.tsv on medellin_transcription_3.txt, not corrected. [x] = sign with no value in the key; … = lost in the fold.\n'
    dec += ''.join(a + '\t' + ''.join(' . ' if v == '.' else v for v, _ in decode(s, K)).rstrip() + '\n' for a, s in lines())
    f = H / 'medellin_decryption_3.txt'
    if '--check' in sys.argv:
        if f.read_text(encoding='utf-8') != dec: sys.exit('medellin_decryption_3.txt DIFFERS')
    else: f.write_text(dec, encoding='utf-8', newline='\n')
    md = (H / 'medellin_reading_3.md').read_text(encoding='utf-8')
    bad = 0
    for paper, pages in (('Paper 5', ('72r', '72v', '73r', '73v')), ('Paper 6', ('660r',))):
        body = [l[2:] for l in md.split('## ' + paper)[1].split('\n## ')[0].splitlines() if l.startswith('> ')]
        words = ' '.join(body).split()
        letters, sure = '', []
        for v, ok in text(pages):
            x = '0' if v and v[0] in '[…' else fold(v)
            letters += x; sure += [ok] * len(x)
        pat = ''.join('(.{0,14}?)' if w.startswith('{') else '(' + re.escape(fold(w)) + ')' for w in words if re.search(r'\w', w))
        words = [w for w in words if re.search(r'\w', w)]
        m = re.fullmatch(pat, letters)
        if not m:
            n = len(words)
            while n and not re.match(''.join('(.{0,14}?)' if w.startswith('{') else '(' + re.escape(fold(w)) + ')' for w in words[:n]), letters): n -= 1
            print(paper, 'NOT GIVEN BY THE SIGNS near:', ' '.join(words[max(0, n - 4):n + 2])); bad = 1; continue
        for i, w in enumerate(words, 1):
            if not w.startswith('{') and not all(sure[m.start(i):m.end(i)]):
                print(paper, 'rests on a doubtful sign:', w); bad = 1
        holes = [w for w in words if w.startswith('{')]
        print(f'{paper}: {len(words)} words, {len(holes)} holes, {len(words) - len(holes)} sure = {(len(words) - len(holes)) / len(words):.3f}')
        print('   holes:', ' '.join(holes))
    clear = ' '.join((H / f'medellin_clear_copy_f75{x}.txt').read_text(encoding='utf-8').split('\n', 1)[1] for x in 'rv')
    clear = fold(re.sub(r'[\[\]]', '', clear)).replace('uuestraeminencia', 'uem')
    def score(key):
        d = ''.join(fold(v) for a, s in lines() if a[:3] in ('72r', '72v', '73r', '73v') for v, _ in decode(s, key) if v and v[0] not in '[…')
        return sum(b.size for b in difflib.SequenceMatcher(None, d, clear, autojunk=False).get_matching_blocks()) / len(clear)
    rnd, best = random.Random(1676), []
    for _ in range(200):
        v = list(K.values()); rnd.shuffle(v); best.append(score(dict(zip(K, v))))
    print(f'paper 5 against the clear copy: {score(K):.3f} of its letters; 200 shuffled tables: mean {sum(best) / 200:.3f}, best {max(best):.3f}')
    sys.exit(bad)


if __name__ == '__main__':
    main()
