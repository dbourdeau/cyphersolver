"""Replay for docs/_replay.py: key.tsv (figures 1-9 for nine letters) on transcription.txt against reading.md. The code keeps
word division; letters that are not in the key are written as themselves. python targets/collins1862/replay.py prints the
key's output (decryption.txt)."""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
def rd(n): return open(os.path.join(H, n), encoding='utf-8').read()
def key():
    return {l.split('\t')[0]: l.split('\t')[1] for l in rd('key.tsv').splitlines()[1:] if l.strip()}
def lines():
    for l in rd('transcription.txt').splitlines():
        if l.strip() and not l.startswith('#'):
            yield re.sub(r'\(clear:.*?\)', '', l.split(' ', 1)[1]).replace('[', '').replace(']', '').split()
def mechanical():
    k = key()
    return [('letter', [[(c, k.get(c, c)) for c in g] for ws in lines() for g in ws])]
def reading():
    t = rd('reading.md').split('## letter', 1)[1].split('\n## ', 1)[0]
    return {'letter': ' '.join(re.findall(r'\*\*(.+?)\*\*', t, re.S))}
if __name__ == '__main__':
    k = key()
    print('# key.tsv applied to transcription.txt, line by line (replay.py); nothing corrected')
    for ws in lines():
        print(' '.join(''.join(k.get(c, c) for c in g) for g in ws))
