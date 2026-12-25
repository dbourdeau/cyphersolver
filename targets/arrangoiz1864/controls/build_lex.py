"""Period Spanish word list for solve.py and controls.py: every form used 5 times or more, with counts and word pairs.

    python controls/build_lex.py TEXT [TEXT ...]      writes lex.json (not kept in the repository)

The counts in NOTES.md are from Internet Archive texts: apuntesparalahis00arra and mejicodesde1808h34arra (Arrangoiz, 1869 and
1871-72) and the volumes of M. Romero, Correspondencia de la legacion mexicana ... (items correspondencia*goog), 1860s.
"""
import collections, json, os, re, sys, unicodedata

counts, pairs = collections.Counter(), collections.Counter()
for name in sys.argv[1:]:
    with open(name, encoding='utf-8', errors='replace') as f:
        t = unicodedata.normalize('NFD', f.read().lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    words = re.findall(r'[a-z]+', re.sub(r'-\s*\n\s*', '', t))
    counts.update(words)
    pairs.update(zip(words, words[1:]))
lex = {w: n for w, n in counts.items() if n >= 5 and (len(w) > 1 or w in 'aeyo')}
print(len(sys.argv) - 1, 'texts;', sum(counts.values()), 'words;', len(lex), 'forms used 5 times or more')
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lex.json'), 'w') as f:
    json.dump({'lex': lex, 'N': sum(counts.values()),
               'bg': [[a, b, n] for (a, b), n in pairs.items() if a in lex and b in lex and n > 1]}, f)
