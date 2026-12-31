"""Counts the six letters with key v6 and with key v6 plus the one value of key_value.tsv (~17 = je instead of se).
scripts/judge.py, the groups and the readings are used unchanged; no file of the folder is written.
Usage, from targets/monterrey1674: python3 -I dudout/count-3012/count.py"""
import os, re, subprocess, sys, tempfile
DOCS = ['0509', '0629', '04xx', '09xx_f247', 'undated_343R', '0505']
def count(key, d):
    out = subprocess.run([sys.executable, '-I', 'scripts/judge.py', key, f'transcription/reread_2026-12-26/{d}_prepared.tsv',
                          f'reading/{d}_keyv6_reading.md'], capture_output=True, text=True, check=True, env=dict(os.environ, KEEP_TILDE='1')).stdout
    return [int(x) for x in re.search(r'strict (\d+) holes (\d+)', out).groups()]
old = open('verification/key_v6.tsv', encoding='utf-8').read()
new = old.replace('\n~17\tse\n', '\n~17\tje\n')
if new == old: sys.exit('~17 = se not found in key v6')
with tempfile.TemporaryDirectory() as t:
    p = os.path.join(t, 'key.tsv'); open(p, 'w', encoding='utf-8').write(new)
    tot = [0, 0, 0]
    for d in DOCS:
        a, h = count('verification/key_v6.tsv', d); b, _ = count(p, d); n = a + h
        tot = [tot[0] + a, tot[1] + b, tot[2] + n]
        print(f'{d}: key v6 {a}/{n} = {a/n:.3f}; with ~17 = je {b}/{n} = {b/n:.3f}')
    print(f'total: {tot[0]}/{tot[2]} = {tot[0]/tot[2]:.3f}; {tot[1]}/{tot[2]} = {tot[1]/tot[2]:.3f}')
