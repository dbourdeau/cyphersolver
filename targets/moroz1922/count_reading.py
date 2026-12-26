"""Count the words of reading.txt (whole = no bracket) and check that each whole word stands in the key's output, in order."""
import pathlib, re
D = pathlib.Path(__file__).resolve().parent
dec = {l.split('|')[0]: l.split('|')[2].replace('\u00b7', '') for l in (D / 'decryption.txt').read_text(encoding='utf-8').splitlines()
       if '|edition|' in l}
tot = [0, 0]
for l in (D / 'reading.txt').read_text(encoding='utf-8').splitlines():
    if l[0] == '#':
        continue
    lab, s = l.split('|')
    words = re.findall(r'<[^>]*>|(?:\[[^\]]*\]|[^\s\[])+', s)
    words = [w for w in words if w[0] != '<']
    whole, at = [w for w in words if '[' not in w], 0
    for w in whole:
        i = dec[lab].find(w, at)
        assert i >= 0, (lab, w)
        at = i + len(w)
    tot[0] += len(whole); tot[1] += len(words)
    print(f'{lab}: {len(whole)} of {len(words)} words exact ({len(whole) / len(words):.1%})')
print(f'all: {tot[0]} of {tot[1]} ({tot[0] / tot[1]:.1%})')
