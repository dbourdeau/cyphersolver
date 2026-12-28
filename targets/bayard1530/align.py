"""Pair the decipherer's glosses with the cipher signs under them, and count sign -> letter evidence.

    python targets/bayard1530/align.py <transcription.md> [--pairs]

The transcription has, per cipher line, "L7r.12 signs: ..." and "L7r.12 gloss: word [a-b] | word [c-d]" lines
(the format of the transcription brief). For each gloss word whose sign range has exactly as many letter signs as
the word has letters, the signs are paired letter by letter; ranges that do not match in length are listed apart,
since they hold code signs, nulls or abbreviations. Prints each sign with the letters it was paired with.
"""
import re, sys, collections, unicodedata

def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    return ''.join(c for c in w if c.isalpha() and not unicodedata.combining(c))

def parse(path):
    signs, gloss = {}, {}
    for l in open(path, encoding='utf8'):
        m = re.match(r'\s*(L7[rv]\.\d+)\s+(signs|gloss):\s*(.*)', l)
        if not m: continue
        key, kind, body = m.groups()
        if kind == 'signs':
            signs[key] = [s for s in body.split() if s != '/']
            signs[key + '/raw'] = body.split()
        else:
            items = []
            if body.strip().lower() not in ('none', ''):
                for part in body.split('|'):
                    mm = re.match(r'\s*(.*?)\s*\[(\d+)\s*(?:-\s*(\d+))?\]\s*$', part)
                    if mm: items.append((mm.group(1), int(mm.group(2)), int(mm.group(3) or mm.group(2))))
            gloss[key] = items
    return signs, gloss

def main():
    path = sys.argv[1]; show = '--pairs' in sys.argv
    signs, gloss = parse(path)
    ev = collections.defaultdict(collections.Counter); odd = []
    for key, items in gloss.items():
        raw = signs.get(key + '/raw', [])
        for word, a, b in items:
            seg = [s for s in raw[a - 1:b] if s != '/']   # positions count every recorded item, dividers included
            letters = norm(word)
            if '?' in word or not letters: continue
            if len(seg) == len(letters):
                for s, c in zip(seg, letters): ev[s.rstrip('?')][c] += 1
                if show: print(f'{key:8} {word:14} {" ".join(seg)}')
            else:
                odd.append((key, word, seg))
    for s, c in sorted(ev.items(), key=lambda kv: -sum(kv[1].values())):
        print(f'{s:6} {sum(c.values()):3}  ' + ' '.join(f'{k}:{v}' for k, v in c.most_common()))
    print(f'\n{len(odd)} gloss words whose sign count differs from their letter count:')
    for key, word, seg in odd: print(f'  {key:8} {word:16} ({len(norm(word))} letters) {" ".join(seg)} ({len(seg)})')

if __name__ == '__main__':
    main()
