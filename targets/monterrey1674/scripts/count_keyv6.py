"""monterrey1674, 26 Dec 2026: the bare letters judged word by word against key v6 with scripts/judge.py (unchanged).
Groups: transcription/reread_2026-12-26/<letter>_prepared.tsv; readings: reading/<letter>_keyv6_reading.md.
This is the count from the image alone. The last line says how many counted words use a value that no translated letter shows
("sense" in the column basis of verification/key_v6_evidence.tsv). Words cut by the binding: scripts/cut_groups.py.
Usage (from the target folder): python3 -I scripts/count_keyv6.py [--sense lists those words]"""
import os, re, subprocess, sys
DOCS = [('9 May 1674 (ff. 156-157)', '0509'), ('29 Jun 1674 (f. 188)', '0629'), ('April 1674 (f. 337r-v)', '04xx'),
        ('September 1674 (f. 247)', '09xx_f247'), ('29 Apr 1674, end (image 343 R)', 'undated_343R'), ('May 1674 (f. 332r)', '0505')]
SENSE = {l.split('\t')[0] for l in open('verification/key_v6_evidence.tsv', encoding='utf-8') if 'sense' in ''.join(l.split('\t')[3:4])}
def count():
    env = dict(os.environ, KEEP_TILDE='1'); res = []; sense = []
    for label, d in DOCS:
        out = subprocess.run([sys.executable, '-I', 'scripts/judge.py', 'verification/key_v6.tsv', f'transcription/reread_2026-12-26/{d}_prepared.tsv',
                              f'reading/{d}_keyv6_reading.md', '--list'], capture_output=True, text=True, check=True, env=env).stdout
        s, h = (int(x) for x in re.search(r'strict (\d+) holes (\d+)', out).groups()); res.append((label, d, s, h))
        for l in out.splitlines():
            f = l.split('\t')
            if len(f) == 5 and f[3] == 'strict' and SENSE & set(f[4].split()): sense.append((label, f[0], f[2], f[4]))
    return res, sense
if __name__ == '__main__':
    res, sense = count(); S = sum(r[2] for r in res); H = sum(r[3] for r in res)
    for label, _, s, h in res: print(f'{label} | {s} | {h} | {s + h} | {s / (s + h):.3f}')
    print(f'total, read with key v6, image alone | {S} | {H} | {S + H} | {S / (S + H):.3f}')
    print(f'of these, words that use a value known from the sense only: {len(sense)}')
    if '--sense' in sys.argv:
        for x in sense: print('  ', *x)
