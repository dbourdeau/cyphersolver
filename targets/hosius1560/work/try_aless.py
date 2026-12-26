"""Apply Lasry's 1568 polyphonic key (targets/alessandrino1568/decrypt.py) to the Hosius figures, T-signs dropped."""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'alessandrino1568'))
import decrypt as D
lines = [l.strip() for l in open(os.path.join(os.path.dirname(__file__), '..', 'transcription.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
items = [c for c in re.findall(r'T\d|\d', ''.join(lines)) if not c.startswith('T')]
txt, per = D.decode(items)
print(len(items), round(per, 3)); print(txt)
