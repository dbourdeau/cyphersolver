"""monterrey1674, 22 Dec 2026: the six bare letters judged word by word against key v5 (passed H6) with scripts/judge.py, the
definition used for all three Villahermosa targets. Transcriptions: transcription/judge/*_merged.tsv (scripts/build_m1674.py: the two
blind readers' files, disputes kept as a|b, the fifth round's third calls applied where they match); readings: reading/judge/*.md
(the existing readings, line labels normalised). The documents read from clears of the time are shown separately (scripts/count_v4.py).
Usage (from the target folder): KEEP_TILDE=1 python3 -I scripts/count_judge.py"""
import os, subprocess, sys, re
DOCS = [('9 May 1674 (ff. 156-157)', '0509'), ('29 Jun 1674 (f. 188)', '0629'), ('April 1674 (f. 337r-v)', '04xx'),
        ('September 1674 (f. 247)', '09xx_f247'), ('29 Apr 1674, end (image 343 R)', 'undated_343R'), ('May 1674 (f. 332r)', '0505')]
S = H = 0; env = dict(os.environ, KEEP_TILDE='1')
for label, d in DOCS:
    out = subprocess.run([sys.executable, '-I', 'scripts/judge.py', 'verification/key_v5.tsv', f'transcription/judge/{d}_merged.tsv',
                          f'reading/judge/{d}.md'], capture_output=True, text=True, check=True, env=env).stdout
    s, h = (int(x) for x in re.search(r'strict (\d+) holes (\d+)', out).groups()); S += s; H += h
    print(f'{label} | {s} | {h} | {s + h} | {s / (s + h):.3f}')
print(f'total, read by key v5 alone | {S} | {H} | {S + H} | {S / (S + H):.3f}')
