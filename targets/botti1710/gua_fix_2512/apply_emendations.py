"""Apply GUA-FIX emendations to copies of the botti1710 transcription files.
python3 -I apply_emendations.py <src_transcription_dir> <emendations.tsv> <out_dir>
Class L (label normalisation): in R8715 files, a group-internal composite "1⟨cs⟩" (the transcriber's
own label for 1 + i-sign) is written "1a", the key's ciphertext-only code for u. No key value changes.
"""
import re, sys, pathlib, collections

src, tsv, out = map(pathlib.Path, sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
FILES = sorted(p.name for p in src.glob('R871[245]_T00*_digits.txt'))
text = {f: (src / f).read_text(encoding='utf-8').splitlines() for f in FILES}
log = []
for ln in tsv.read_text(encoding='utf-8').splitlines():
    if ln.startswith('#') or not ln.strip():
        continue
    n, f, row, old, new, cls = ln.split('\t')[:6]
    fn = f + '_digits.txt'
    lines = text[fn]
    hit = [i for i, l in enumerate(lines) if l.startswith(row + ' ')]
    assert len(hit) == 1, (n, 'row', row)
    i = hit[0]
    lab, body = lines[i].split(' ', 1)
    b = ' ' + body
    k = b.find(' ' + old)
    assert k >= 0, (n, 'old not found', old, body)
    assert b.find(' ' + old, k + 1) < 0, (n, 'old not unique', old)
    b = b[:k] + ' ' + new + b[k + 1 + len(old):]
    lines[i] = lab + ' ' + b[1:]
    log.append(f'{n}\t{f}\t{row}\t{cls}\tapplied')
# class L
nL = collections.Counter()
for fn in FILES:
    if not fn.startswith('R8715'):
        continue
    new = []
    for l in text[fn]:
        if re.match(r'^C\d+ ', l):
            l2, c = re.subn(r'(?<=[ .\]])1⟨cs⟩(?=[ .\[]|$)|^(?<=)1⟨cs⟩', '1a', l)
            # row-initial composite after label
            l2, c2 = re.subn(r'^(C\d+ )1⟨cs⟩', r'\g<1>1a', l2)
            nL[fn] += c + c2
            l = l2
        new.append(l)
    text[fn] = new
for fn in FILES:
    (out / fn).write_text('\n'.join(text[fn]) + '\n', encoding='utf-8')
print('\n'.join(log))
print('classL', dict(nL), 'total', sum(nL.values()))
