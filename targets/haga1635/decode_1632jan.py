"""decode_1632jan.py: the key's output for 1632jan_transcription.txt, unedited, and the word count.

    python decode_1632jan.py            writes 1632jan_decryption.txt
    python decode_1632jan.py --count    checks 1632jan_words.tsv against the output and counts the words

Key: key.tsv with 1632jan_key_additions.tsv. 6 is q before u, otherwise p."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    for l in open(os.path.join(HERE, name), encoding='utf-8'):
        if not l.startswith('#') and '\t' in l:
            yield l.rstrip('\n').split('\t')


def lines():
    k = {f[0]: f[1] for f in rows('key.tsv')}
    k.update({f[0]: f[1] for f in rows('1632jan_key_additions.tsv') if f[0] != '6'})
    for l in open(os.path.join(HERE, '1632jan_transcription.txt'), encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l.startswith('#'):
            continue
        if l.startswith('@'):
            yield l
            continue
        toks = re.findall(r'\[[^\]]*\]|\S+', l)
        out = ''
        for i, s in enumerate(toks):
            if s.startswith('['):
                out += ' ' + s + ' '
            elif s == '6':
                out += 'q' if i + 1 < len(toks) and k.get(toks[i + 1]) == 'u' else 'p'
            else:
                out += k.get(s, '?')
        yield re.sub(' +', ' ', out).strip()


def main():
    out = list(lines())
    if '--count' not in sys.argv:
        head = "# 1632jan: the key's output (decode_1632jan.py), unedited; clear words of the leaf in [ ]\n"
        open(os.path.join(HERE, '1632jan_decryption.txt'), 'w', encoding='utf-8', newline='\n').write(head + '\n'.join(out) + '\n')
        return
    stream, sec = {}, None
    for l in out:
        if l.startswith('@'):
            sec = l
            stream[sec] = ''
        else:
            stream[sec] += re.sub(r'\[[^\]]*\]', '', l).replace(' ', '')
    words, n, holes = {}, 0, 0
    for f in rows('1632jan_words.tsv'):
        if f[0] == 'n':
            continue
        n += 1
        holes += f[4] != 'read'
        assert (f[2].replace('v', 'u') == f[3].replace('v', 'u')) == (f[4] == 'read'), f
        words[f[1]] = words.get(f[1], '') + f[2]
    for s in stream:
        assert stream[s].replace('v', 'u') == words[s].replace('v', 'u'), s
    print('%d cipher words, %d read as the key gives them (%.1f%%), %d with a slip' % (n, n - holes, 100 * (n - holes) / n, holes))


if __name__ == '__main__':
    main()
