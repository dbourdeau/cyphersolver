"""Check that reading_blind.txt covers every group once, and class each word mechanically.
sure     = the letters given by the frozen key (5 Dec 2026), with the mark rule below, are the word, group for group.
probable = the word is given, but needs a new, split or changed value. unread = "?" in the word.
Mark rule: a ring makes the last a/o of the value an a-ring, two dots make it a-/o-umlaut. Doubled letters, w/v/fw, k/ck and
the marks on a, o are not counted as differences (the key's values were taken down without the marks). Writes words.tsv. Run from any place."""
import pathlib, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
key = {p[0]: p[1] for p in (l.split('\t') for l in (H.parent / 'contributor_kvant/nyckel_full.tsv').read_text(encoding='utf-8').splitlines()[1:])}
def tr():
    d = {}
    for l in (H / 'blind_transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#'): continue
        pg, ln, t = l.split(' ', 2)
        d.setdefault(pg, []).extend((ln, g) for g in re.findall(r'(?<!\d)1\d{3}[°¨]?', re.sub(r'\[[^\]]*\]', ' ', t)))
    return d
def val(g, k=key):
    v = '' if k.get(g[:4]) == '<NULL>' else k.get(g[:4], '#')
    if g[4:] == '°': v = re.sub(r'[ao](?=[^aoåäö]*$)', 'å', v)
    if g[4:] == '¨': v = re.sub(r'[ao](?=[^aoåäö]*$)', lambda m: {'a': 'ä', 'o': 'ö'}[m[0]], v)
    return v
def fold(w):
    w = re.sub(r'[^a-zåäö?#]', '', w.lower())
    w = w.replace('fw', 'w').replace('v', 'w').replace('ck', 'k').replace('j', 'i').replace('é', 'e').translate(str.maketrans('åäö', 'aao'))
    return re.sub(r'(.)\1+', r'\1', w)
if __name__ == '__main__':
    T = tr(); rows = []; tot = {}
    for l in (H / 'reading_blind.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#'): continue
        pg, *ws = l.split(); G = T[pg]; i = 0
        for w in ws:
            if w == '|': continue
            w, n = w.rsplit(':', 1); n = int(n); gs = G[i:i + n]; i += n
            dec = ''.join(val(g) for _, g in gs)
            c = 'unread' if '?' in w else 'sure' if fold(dec) == fold(w) else 'probable'
            rows.append((pg, gs[0][0] if gs else '-', w, ' '.join(g for _, g in gs), dec, c))
            tot.setdefault('A' if pg[:2] == '17' else 'B', Counter())[c] += 1
        if i != len(G): print(pg, 'groups', len(G), 'covered', i)
    (H / 'words.tsv').write_text('page\tline\tword\tgroups\tfrozen_key\tclass\n' + '\n'.join('\t'.join(r) for r in rows) + '\n', encoding='utf-8', newline='\n')
    for k, c in tot.items():
        n = sum(c.values()); print(k, n, 'cipher words:', ', '.join(f'{x} {c[x]} ({100*c[x]/n:.1f}%)' for x in ('sure', 'probable', 'unread')))
    print('probable:', '; '.join(f'{r[0]} {r[2]}={r[4]}' for r in rows if r[5] == 'probable'))
