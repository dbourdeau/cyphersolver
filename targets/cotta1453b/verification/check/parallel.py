"""R5443 (settled transcription, reader I) against its copy R5499 (reader D), both decoded with the key: share of R5443's
decoded letters in matching blocks (difflib), and runs of 8+ letters. usage: python3 parallel.py"""
import os, re, difflib
here = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(here, '..', '..')
K = {}
for ln in open(os.path.join(T, 'key_albertoni97_f48r.tsv')).read().splitlines()[1:]:
    f = ln.split('\t'); K.setdefault(f[1], f[2])
def dec(path, fix_o=False):
    s = ''
    for ln in open(path).read().splitlines():
        m = re.match(r'^L\w+:(.*)$', ln)
        if not m: continue
        for t in re.sub(r'<clear>.*?</clear>', ' ', m.group(1)).split():
            if t == '/': continue
            if not t.startswith('{') and '|' in t: t = t.split('|')[0]
            if t != '?': t = t.rstrip('?')
            if fix_o and t == 'o|': t = 'oI'
            v = K.get(t)
            if v is None or v.startswith('NAME:') or v == '?': s += '_'
            elif v != 'NULL': s += v
    return s
a = dec(os.path.join(T, 'transcription_r5443.txt')); b = dec(os.path.join(here, 'R5499_readerD_transcription.txt'), True)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False); m = sum(x.size for x in sm.get_matching_blocks())
runs = [a[x.a:x.a + x.size] for x in sm.get_matching_blocks() if x.size >= 8]
print(f'R5443 letters {len(a)}; R5499 letters {len(b)}; letters in matching blocks {m} ({m/len(a):.3f} of R5443); runs of 8+ letters {len(runs)} ({sum(map(len, runs))} letters)')
print('\n'.join(runs))
