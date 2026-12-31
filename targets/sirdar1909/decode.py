"""Apply key.tsv to the cipher of transcription.txt and to the pairs. Python standard library only.

    python decode.py           writes decryption.txt
    python decode.py --check   makes it again, compares, and prints the checks"""
import difflib, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
def rows(n):
    L = [l.split('\t') for l in (H / n).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
    return [dict(zip(L[0], r)) for r in L[1:]]
KEY = {r['cipher']: ('' if r['plain'] == 'null' else r['plain']) for r in rows('key.tsv')}
def dec(c): return ''.join(KEY.get(x, '<%s>' % x) for x in c.lower() if x.isalpha())
def cipher():
    t = re.sub(r'^#.*$', '', (H / 'transcription.txt').read_text(encoding='utf-8'), flags=re.M)
    return re.sub(r'\{[^}]*\}', '', t.split('@A', 1)[1]).strip()
def output():
    c = cipher()
    return '# Output of the key, not corrected.\n@A\n' + c + '\n' + dec(c) + '\n'
if __name__ == '__main__':
    if '--check' not in sys.argv:
        (H / 'decryption.txt').write_text(output(), encoding='utf-8', newline='\n'); sys.exit()
    assert (H / 'decryption.txt').read_text(encoding='utf-8') == output(), 'decryption.txt differs'
    want = 'kindlywiremeanyremarksyoumayhavetomake'
    got = dec(cipher())
    diff = [i for i, (a, b) in enumerate(zip(got, want)) if a != b]
    print('target: %d letters, %d differ from the reading (positions %s)' % (len(want), len(diff), diff))
    for r in rows('key_evidence_pairs.tsv'):
        p = re.sub(r'[^a-z]', '', r['clear'].lower()); g = dec(r['cipher'])
        s = difflib.SequenceMatcher(None, g, p, autojunk=False)
        print('pair %s: %s -> %s | clear %s | %d of %d letters agree' % (r['pair'], r['cipher'], g, p, sum(b.size for b in s.get_matching_blocks()), len(p)))
