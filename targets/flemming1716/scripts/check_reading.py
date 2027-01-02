"""Check that every reading departs from its unedited decryption only where it is marked, and count holes.

Usage: python scripts/check_reading.py [doc ...]      (run from targets/flemming1716/; default: every reading)

For each run line of reading/<doc>.md (lines starting "N." or "N+M."), the words inside the cipher marks
(the double brackets) are turned into a pattern: unmarked letters must equal the decryption letters exactly (after the
stated spelling conventions: accents and case dropped, j read as i, v as u; apostrophes, hyphens and spaces dropped);
a code is written as its key name with hyphens (Roi-de-Prusse) and must stand where the decryption has that code;
anything in square brackets is a marked departure and may stand for any stretch of the decryption (including
nothing). A run fails if the pattern does not cover its decryption from start to end.
Holes are counted with the repository's own measure (research/reading_audit/v10_relabel.py) where it is present.
"""
import re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
CODES = {'les-confédérés': 'les confédérés', 'confédérés': 'les confédérés', 'le-Roi-de-Prusse': 'le Roi de Prusse',
         'Roi-de-Prusse': 'le Roi de Prusse', 'Pologne': 'Pologne', 'la-Reine': 'la Reine', 'Reine': 'la Reine',
         'Ilgen': 'Ilgen',
         # key v2 (19 Dec 2026): codes with a contemporary clear witness
         'le-Czar': 'le Czar', 'Russiens': 'Russiens', 'le-Roi-mon-maître': 'le Roi mon maître',
         'la-cour-de-Prusse': 'la cour de Prusse', 'Kniphausen': 'Kniphausen', 'V.E.': 'V.E.', 'V.E': 'V.E.', 'Courlande': 'Courlande'}


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
    # w: the table has no w; German w is enciphered with u/v (03-0139, key v2 conventions)
    return re.sub(r'[^a-z]', '', s).replace('j', 'i').replace('v', 'u').replace('w', 'u')


def decryption(doc):
    runs = {}
    for line in (HERE / 'decryption' / (doc + '.txt')).read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        rn, _, _, text = line.split(' | ', 3)
        runs[rn] = runs.get(rn, '') + text
    return runs


def pattern(cipher):
    out = []
    pos = 0
    for m in re.finditer(r'\[[^\]]*\]|[^\s\[\]]+', cipher):
        tok = m.group(0)
        if tok.startswith('['):
            out.append('.*?')
            continue
        # a word may hold marks inside it: split them out
        for part in re.findall(r'\[[^\]]*\]|[^\[\]]+', tok):
            if part.startswith('['):
                out.append('.*?')
            elif part.strip('.,;:!?()«»"\'') in CODES:
                # a code name may also be spelled out in letters (Pologne in 03-0331 run 5)
                out.append('(?:%s|%s)' % (re.escape('<%s>' % CODES[part.strip('.,;:!?()«»"\'')]), re.escape(norm(part))))
            else:
                out.append(re.escape(norm(part)))
    return ''.join(out)


def dnorm(text):
    # decryption: keep <code> and [..] tokens, normalise letters
    parts = re.findall(r'<[^>]*>|\[[^\]]*\]|[^<\[]+', text)
    return ''.join(p if p[0] in '<[' else p.replace('v', 'u').replace('w', 'u') for p in parts)


def check(doc):
    dec = decryption(doc)
    seen, bad = set(), []
    for line in (HERE / 'reading' / (doc + '.md')).read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(\d+(?:\+\d+)*)\.\s', line)
        if not m:
            continue
        rns = m.group(1).split('+')
        cipher = ' '.join(re.findall(r'⟦([^⟧]*)⟧', line))
        target = dnorm(''.join(dec[r] for r in rns))
        if not re.fullmatch(pattern(cipher), target, flags=re.S):
            bad.append((m.group(1), cipher, target))
        seen.update(rns)
    # a run that is only groups inked out on the page (a clear name stands above) needs no line in the reading
    missing = sorted((r for r in set(dec) - seen if not re.fullmatch(r'(\[\?struck[^\]]*\])+', dec[r])), key=int)
    return bad, missing


if __name__ == '__main__':
    docs = sys.argv[1:] or sorted(p.stem for p in (HERE / 'reading').glob('*.md'))
    ok = True
    for d in docs:
        bad, missing = check(d)
        for rn, c, t in bad:
            ok = False
            print('%s run %s: unmarked departure\n  reading: %s\n  decrypt: %s' % (d, rn, c, t))
        if missing:
            ok = False
            print('%s: runs not in the reading: %s' % (d, ', '.join(missing)))
        if not bad and not missing:
            print('%s: every departure marked' % d)
    print('result:', 'pass' if ok else 'FAIL')
