"""Apply key.txt to transcription.txt sign by sign; write decryption.txt (unedited) and print the counts.
Run from this folder:  python decode.py"""
import re, pathlib, collections
here = pathlib.Path(__file__).resolve().parent
key = {}
for l in (here / 'key.txt').read_text(encoding='utf8').splitlines():
    if l.strip() and not l.startswith('#'):
        s, v = l.split('\t')[:2]; key[s] = v
RESTORED = {(12, 'D5pLFq4'), (13, 'uaF4545t5'), (16, 'bF45Lp7K7bgu'), (29, 'gq7a')}   # simpir, prsrsus, prsmitat, it
out, n = [], collections.Counter()
for l in (here / 'transcription.txt').read_text(encoding='utf8').splitlines():
    m = re.match(r'(\d+)\s+(.*)', l)
    if not m or l.startswith('#'): continue
    no, body = int(m.group(1)), re.sub(r'\{[^}]*\}', '', m.group(2))   # editorial notes dropped
    toks = re.findall(r'\[[^\]]*\]|\{[^}]*\}|//|[.:\-]|\S+', body)
    dec = []
    for t in toks:
        if t[0] == '[': dec.append('{' + t[1:-1] + '}'); continue          # clear words of the manuscript
        if t in ('.', ':', '-', '//'): dec.append(t); continue
        vals = [key[c] for c in t]
        lone8 = '8' in t and all(key[c] == '_' for c in t if c != '8')
        if lone8: vals = ['[38]' if c == '8' else '_' for c in t]
        dec.append(''.join(vals))
        n['groups'] += 1; n['signs'] += len(t); n['nulls'] += vals.count('_')
        codes = sum(v.startswith('[') for v in vals); n['codes'] += codes
        letters = len(t) - vals.count('_') - codes; n['letters'] += letters
        if all(v == '_' for v in vals): n['null_groups'] += 1
        elif codes: n['code_groups'] += 1
        elif (no, t) in RESTORED: n['restored_groups'] += 1; n['restored_signs'] += letters
        else: n['read_groups'] += 1
    out.append(f'{no:<2d} ' + ' '.join(dec))
(here / 'decryption.txt').write_text(
    '# Unedited output of key.txt applied to transcription.txt, sign by sign. _ = null; [37] [38] [39] = code signs;\n'
    '# {..} = words written in clear in the manuscript. Nothing corrected.\n' + '\n'.join(out) + '\n', encoding='utf8')
nonnull = n['letters'] + n['codes']
floor = nonnull - n['codes'] - n['restored_signs']
print(dict(n))
print(f"signs {n['signs']}: nulls {n['nulls']}, letters {n['letters']}, code signs {n['codes']}")
print(f"non-null signs with a key value: {n['letters']}/{nonnull} = {n['letters']/nonnull:.4f}")
print(f"conservative floor (codes and the four restored words left out): {floor}/{nonnull} = {floor/nonnull:.4f}")
words = n['groups'] - n['null_groups']
ok = n['read_groups'] + n['restored_groups']
print(f"cipher groups {n['groups']} ({n['null_groups']} all-null): read {n['read_groups']}, code {n['code_groups']}, "
      f"with a letter emended {n['restored_groups']}; share {ok}/{words} = {ok/words:.4f} with the emended words "
      f"counted, {n['read_groups']}/{words} = {n['read_groups']/words:.4f} with them as holes")
