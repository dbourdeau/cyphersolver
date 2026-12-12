"""Strict word count of reading_*.md (README Conventions). The L-lines are joined (a word split over a line end,
'Pao-' / '-lucci', counts once); clear text in { } (it may run over a line end) and punctuation are not counted;
a cipher word is read unless it carries [?...], [...] (one word; [... n] n words) or a supplied letter {+x}.
usage: python -I count_words.py reading_R8374.md reading_R8376.md reading_R8380.md"""
import re, sys, json
res = {}
for f in sys.argv[1:]:
    body = ' '.join(l[6:].rstrip('\n') for l in open(f, encoding='utf-8') if re.match(r'P\dL\d\d ', l))
    body = re.sub(r'-\s+-', '', body)                       # rejoin split words
    body = re.sub(r'\{(?!\+)[^}]*\}', ' ', body)             # clear text out
    holes = sum(int(n) for n in re.findall(r'\[\.\.\. (\d+)\]', body)); body = re.sub(r'\[\.\.\. \d+\]', ' ', body)
    holes += body.count('[...]'); body = body.replace('[...]', ' ')
    read = 0
    for w in re.findall(r"\[\?[^\]]*\]|[\w'{}+]+", body):
        if not re.search(r'\w', w): continue
        if w.startswith('[?') or '{+' in w: holes += 1
        else: read += 1
    n = read + holes
    res[f] = {'cipher_words': n, 'read': read, 'holes': holes, 'share': round(read / n, 3)}
    print(f, res[f])
tot = {k: sum(r[k] for r in res.values()) for k in ('cipher_words', 'read', 'holes')}
tot['share'] = round(tot['read'] / tot['cipher_words'], 3); print('ALL', tot)
json.dump({'documents': res, 'all': tot}, open('COUNTS.json', 'w'), indent=1)
