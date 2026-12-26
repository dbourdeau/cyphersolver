"""Replay for docs/_replay.py: key.tsv (one small picture per letter) on transcription.txt against reading.md. The words are
divided. The two bracketed fish of line 12 carry no value and are one unread word. A small ring at a line end joins the word
to the next line. python targets/follett1928/replay.py prints the key's output (decryption.txt)."""
import os
H = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
def rd(n): return open(os.path.join(H, n), encoding='utf-8').read()
def key():
    return {l.split('\t')[0]: l.split('\t')[1] for l in rd('key.tsv').splitlines()[1:] if l.strip()}
def lines():
    for l in rd('transcription.txt').splitlines():
        if l.startswith('#') or ':' not in l: continue
        n, b = l.split(':', 1)
        yield n, [w.split() for w in b.split('/')]
def mechanical():
    k, out, join = key(), [], False
    for n, ws in lines():
        for w in ws:
            u = [(t, k.get(t)) for t in w if t in k or t == '?']
            if not u: continue
            if join: out[-1] += u
            else: out.append(u)
            join = 'o' in w
    return [('letter', out)]
def reading():
    return {'letter': rd('reading.md').split('## letter', 1)[1].split('\n## ', 1)[0].replace('**', '')}
if __name__ == '__main__':
    k = key()
    print('# key.tsv applied to transcription.txt, line by line (replay.py); nothing corrected; ? = sign without a value')
    for n, ws in lines():
        print(n, ' '.join(''.join(k.get(t, '?') for t in w if t in k or t == '?') for w in ws))
