"""Rebuild the 261,640-word candidate list used for the keyword search (22 Dec 2026): the words of /usr/share/dict/words
(macOS, 235,976 lines), the names in gaz_memory.txt (about 960 Irish places, regiments and persons typed from memory by an AI
agent) and every word in ocr_words.txt. Upper case, one per line.
usage: python3 wordlist.py > wordlist_all.txt      (sha256 of the full list: 8a22b50a175cd0ec4eba5f84cda17c4f5219649e1bccc996912931a53b91eac3)

ocr_words.txt is not in the repository: it is a raw machine reading, used only to widen this list. 32,551 lines, sha256
d527bd816e179b5b1c2d45554ddae5fdb68a5a9e490349a0d3c2b00a2405c07b. To rebuild it: run Apple Vision text recognition (accurate,
no language correction) on every page of the PDFs of 21 Collins Papers files (IE-MA-CP-02-16, 04-31, 04-36, 04-37, 05-02-01,
-03, -04, -05, -06, -12, -14, -18, -21, -23, -25, -29, -35, -36, -37, -40, -42; militaryarchives.ie) and of Bureau of Military
History witness statements 819, 1100 and 1468; take every match of [A-Za-z]{4,15}, upper case, once each, sorted, one per line.
Without the file this script still runs, says so, and gives a shorter list (235,132 words) that has ATHLONE, PALSTER and YAPOK."""
import hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); U = set()
OCR = os.path.join(HERE, 'ocr_words.txt')
for f in ('/usr/share/dict/words', os.path.join(HERE, 'gaz_memory.txt'), OCR):
    if f == OCR and not os.path.exists(f):
        print('ocr_words.txt is not here (see the top of this script): shorter list', file=sys.stderr); continue
    for l in open(f, errors='ignore'):
        if not l.startswith('#'): U |= {x.upper() for x in re.findall(r'[A-Za-z]+', l)}
out = '\n'.join(sorted(U)); sys.stdout.write(out)
print(len(U), 'words, sha256', hashlib.sha256(out.encode()).hexdigest(), file=sys.stderr)
