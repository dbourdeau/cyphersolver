"""Apply key.tsv to transcription.txt and count what is read. Python standard library only.

    python decode.py           writes decryption.txt (the unedited output of the key, cipher words in capitals)
    python decode.py --check   makes it again and compares; then compares the cipher words with reading.md in order

transcription.txt: "@ f. N" starts a leaf; {text} stands in clear; other characters are cipher signs; | is a line end.
reading.md: cipher words in capitals; [?WORD] is a hole."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)


def one(s):
    out, clear = '', False
    for c in s:
        if c in '{}': clear = c == '{'
        else: out += c if clear or c not in KEY else KEY[c].upper()
    return out


def cipher_words(s):
    """The words with at least one cipher sign: (as written, key output)."""
    out, w, clear, has = [], '', False, False
    for c in s + ' ':
        if c in '{}': clear = c == '{'; w += c
        elif c == ' ':
            if has: out.append((w, one(w).strip()))
            w, has = ('{' if clear else ''), False
        else:
            w += c; has |= not clear and c in KEY
    return out


norm = lambda w: re.sub(r'[^A-Z]', '', w.upper().replace('V', 'U'))

if __name__ == '__main__':
    leaves, k = {}, None
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('@ '): k = l[2:]; leaves[k] = []
        elif k and l.strip(): leaves[k].append(l)
    out = '# Output of the key, not corrected. Cipher words in capitals; clear words as on the page.\n' + ''.join(
        f'\n@ {k}\n' + '\n'.join(map(one, v)) + '\n' for k, v in leaves.items())
    f = H / 'decryption.txt'
    if '--check' not in sys.argv:
        f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
    bad = f.read_text(encoding='utf-8') != out
    print('decryption.txt', 'DIFFERS' if bad else 'same')
    W, signs = [], 0
    for k, v in leaves.items():
        ws = [w for l in v for w in cipher_words(l)]
        n = sum(c in KEY for l in v for c in re.sub(r'\{.*?\}', '', l))
        print(f'{k}: {len(ws)} words, {n} signs'); W += ws; signs += n
    read = []
    for l in (H / 'reading.md').read_text(encoding='utf-8').split('\n## ', 1)[1].splitlines():
        if l.startswith('## '): continue
        for w in re.findall(r'\[\?\w+\]|\w+', l):
            if re.search(r'[A-Z]{2}', w): read.append(w)
    holes = sum('[' in w for w in read)
    if len(read) != len(W): bad = True; print('word counts differ', len(W), len(read))
    for (a, x), y in zip(W, read):
        if norm(x) != norm(y): bad = True; print('differs:', a, x, y)
    print(f'all: {len(W)} words, {signs} signs, {holes} holes, {(len(W) - holes) / len(W):.3f}')
    sys.exit(bad)
