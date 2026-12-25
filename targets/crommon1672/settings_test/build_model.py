"""Rebuild model.tsv, the 4-gram counts used by settings_test.py, from the register pages listed in pages.tsv.

python3 build_model.py FOLDER            reads FOLDER/<page id>.json and compares the result with model.tsv
python3 build_model.py FOLDER --fetch    first fetches the pages not yet there from openarchieven.nl, one every 6.5 seconds (30 minutes)

The pages are the Nationaal Archief's machine-read text (handwriting recognition) of registers of the States General (1.01.02), as
published at https://www.openarchieven.nl/transcripties/toon/<page id>. The text is not copied here; model.tsv holds counts only.
pages.tsv gives, for each page, the SHA-256 of the text as used on 21 December 2026, its letters, and when it was on disk:
  test = before the rule was tested (201 of these 203 pages also before it was frozen, ten minutes earlier);
  later = fetched afterwards; clear copy = this letter in clear, scans 0549 and 0550.
By the archive's titles the 203 pages come from registers of incoming secret letters of 1672 (inv. 11670, 8 pages), 1675 (11673, 87),
and 1682 to 1787 (106 pages of 22 registers), and from a West India bundle of 1781-1795 (5817, 2 pages).
Cipher pages of the Boreel, Brasser and Maastricht letters were left out of every model.
Letters: lower case, ij and y-diaeresis as y, j as i, u as v, words run together, pages in the order of pages.tsv."""
import csv
import hashlib
import json
import re
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parent
URL = 'https://api.openarchieven.nl/1.1/transcriptions/show.json?id=%s&format=json'
MODELS = {'test': lambda p: p['when'] == 'test',
          'test_1670s': lambda p: p['when'] == 'test' and p['page'].split('_')[2] in ('11670', '11673'),
          'test_other_registers': lambda p: p['when'] == 'test' and '_11670_' not in p['page'],
          'later_no_clear_copy': lambda p: p['when'] != 'clear copy',
          'later_all': lambda p: True}


def letters(t):
    t = t.lower().replace('„\n', '').replace('=\n', '').replace('ij', 'y').replace('ÿ', 'y')
    return ''.join(re.findall('[a-z]+', t)).replace('j', 'i').replace('u', 'v')


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    d = Path(sys.argv[1])
    pages = list(csv.DictReader(open(H / 'pages.tsv', encoding='utf-8'), delimiter='\t'))
    text, changed = {}, 0
    for p in pages:
        f = d / f"{p['page']}.json"
        if not f.exists() and '--fetch' in sys.argv:
            req = urllib.request.Request(URL % p['page'], headers={'User-Agent': 'historical cipher research (slow, one at a time)'})
            f.write_bytes(urllib.request.urlopen(req, timeout=120).read()); time.sleep(6.5)
        t = json.loads(f.read_text(encoding='utf-8'))['transcript']
        if hashlib.sha256(t.encode()).hexdigest() != p['sha256']:
            changed += 1; print('text differs from the one used:', p['page'])
        text[p['page']] = letters(t)
    count = {}
    for m, take in MODELS.items():
        s = ''.join(text[p['page']] for p in pages if take(p))
        count[m] = Counter(s[i:i + 4] for i in range(len(s) - 3))
        print(m, len(s), 'letters')
    out = ['gram\t' + '\t'.join(MODELS)] + [g + ''.join(f'\t{count[m][g]}' for m in MODELS) for g in sorted(set().union(*count.values()))]
    out = '\n'.join(out) + '\n'
    if (H / 'model.tsv').exists():
        print('model.tsv', 'rebuilt byte for byte' if (H / 'model.tsv').read_text(encoding='utf-8') == out else 'DIFFERS', f'({changed} pages changed)')
    else:
        (H / 'model.tsv').write_text(out, encoding='utf-8'); print('model.tsv written')


if __name__ == '__main__':
    main()
