"""Apply key_coptic.tsv to transcription_upright.txt, and test the contributed copy against the project's own signs_merged.txt.
python decode_upright.py          writes decryption_upright.txt
python decode_upright.py --check  compares it and prints the comparison"""
import pathlib, sys, difflib
H = pathlib.Path(__file__).resolve().parent
T = lambda n: [l for l in (H / n).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
K = {l.split('\t')[0]: l.split('\t')[1] for l in T('key_coptic.tsv')[1:]}
R = [l.split(' | ') for l in T('transcription_upright.txt')]
out = '# The key applied, nothing edited. . = a sign without a value.\n' + ''.join(f"{a} | {''.join(K.get(x, '.') for x in b.split())}\n" for a, b in R)
if '--check' in sys.argv:
    assert (H / 'decryption_upright.txt').read_text(encoding='utf-8') == out
    n = [len(b.split()) for a, b in R]; v = sum(x in K for a, b in R for x in b.split())
    print(sum(n), 'signs,', v, 'with a value')
    old = {}
    for l in T('signs_merged.txt'):
        p = l.split(); old.setdefault(p[0][0], []).append([x.rstrip('?') for x in p[1:]])
    same = tot = 0
    for f in 'ABCD':
        a = [x for r in old[f][::-1] for x in r[::-1]]; b = [x for q, s in R if q[0] == f for x in s.split()]
        a = [x.replace('L', 'K') for x in a]; b = [x.replace('L', 'K') for x in b]       # K was split from L by the contributor
        same += sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()); tot += len(b)
    print(same, 'of', tot, "signs are the same as in the project's own copy, read backwards (B too: our copy had it turned)")
else: (H / 'decryption_upright.txt').write_text(out, encoding='utf-8', newline='\n')
