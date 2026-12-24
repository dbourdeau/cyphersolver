"""Decipher the telegram with key.tsv, compare with decryption.txt and count what the key gives. Standard library only.
python verify.py [--write]"""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
groups = [g for l in (H/'transcription.txt').read_text(encoding='utf-8').splitlines()
          if l and l[0] != '#' for g in l.split()]
i = groups.index('aozsf'); assert groups[i+1] == 'aozsf'; del groups[i+1]      # sent twice, see CX233/0093
groups[groups.index('xjsait')] = 'xjs??'       # six letters stand for five: the last two places are open
text = ''.join(groups)
add = [int(r['add_to_cipher_letter']) for r in csv.DictReader((H/'key.tsv').open(encoding='utf-8'), delimiter='\t')]
out = ''.join('?' if c == '?' else chr((ord(c)-97+add[n % 3]) % 26+97) for n, c in enumerate(text))
lines = '\n'.join(out[n:n+60] for n in range(0, len(out), 60))+'\n'
if '--write' in sys.argv: (H/'decryption.txt').write_text(lines, encoding='utf-8', newline='\n')
assert (H/'decryption.txt').read_text(encoding='utf-8') == lines
body = [l for l in (H/'reading.md').read_text(encoding='utf-8').splitlines() if l.startswith('> ')]
words = re.findall(r"[A-Za-z\[\]+]+", ' '.join(l[2:] for l in body))
holes = [w for w in words if '[' in w]
plain = re.sub(r'\[\+[a-z]\]', '', ' '.join(words))       # [+x]: a letter the telegram does not have
plain = re.sub(r'[^a-z]', '', plain.lower())
assert len(plain) == len(out), (len(plain), len(out))
marked = [bool(m) for w in words for m in [k.startswith('[') for k in re.findall(r'\[[a-z]\]|[A-Za-z]', re.sub(r'\[\+[a-z]\]', '', w))]]
diff = [a != b for a, b in zip(plain, out)]
assert diff == marked, [n for n in range(len(out)) if diff[n] != marked[n]]
print(f'{len(out)} letters, {len(out)-sum(diff)} as the key gives them; {len(words)} words, {len(words)-len(holes)} without a corrected letter')
