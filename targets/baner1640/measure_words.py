"""Strict word count of the cipher passages (README Conventions: holes by words, only sure words read; 20 Dec 2026).

Counts the words written in cipher in APUG568-239_reading.md (clear words in < > are out). A word is read only when
the key gives it with nothing supplied or corrected. Holes: a word with an unvalued code in it, a code read as a letter
from context alone (766, 770, 772, 778, 783: each occurs once), a supplied or corrected letter, a [?x] word, and each
unread run (counted at the least number of words the decode shows: one each, an estimate).

    python measure_words.py
"""
# (word as printed in the reading, read?)  per cipher span
W = {
 'S1': [('Jobs[508]', 0)],   # Jobs[t] + code 508: 't' not in the cipher, surname in code (one word, least count)
 'S2': [('in', 1), ('[513]n', 0), ('Johann', 1), ('[...] name, 11 figures', 0), ('über', 1), ('[568]', 0)],
 'S3': [(w, 1) for w in 'nach der Oberpfaltz und gegen die'.split()] + [('[442]', 0)],
 'S4': [('etwa', 1), ('auch', 1), ('d[i]e', 0), ('in', 1), ('Schlesie[n]', 0), ('agirende', 1), ('[361]', 0),
        ('dazu', 1), ('ziehen', 1)],
 'S5': [('darau[778]', 0)] + [(w, 1) for w in 'gute acht geben und sobaldt'.split()] +
       [('[?er]', 0), ('[?sich]', 0), ('sein', 1), ('gegen[773]', 0), ('ehender', 1), ('[464]', 0), ('au[772]', 0),
        ('solche', 1), ('[766](eise)', 0), ('[...] n o u i r e c h t e, 10 figures', 0), ('zu', 1), ('[775]', 0),
        ('dem', 1), ('[767]', 0), ('[?] o ?', 0)] +
       [(w, 1) for w in 'ein guten Fürsichtigkeit nachvolgen'.split()],
 'S6': [('durch', 1), ('Espionen', 1), ('sie', 1), ('ko[770]en', 0), ('das', 1), ('sie', 1), ('[?]o[783]en', 0)],
 'S7': [(w, 1) for w in 'wohin er seinen'.split()] + [('[M]arche', 0)] +
       [(w, 1) for w in 'zu richten entgegen wolten'.split()],
}

tot = sum(len(v) for v in W.values())
read = sum(ok for v in W.values() for _, ok in v)
for s, v in W.items():
    print(f"{s}: {sum(ok for _, ok in v)}/{len(v)}  holes: {', '.join(w for w, ok in v if not ok)}")
print(f"cipher words {tot}, read {read}, holes {tot - read}, read share {read / tot:.3f}")
