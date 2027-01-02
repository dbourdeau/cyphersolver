"""Strict word count of reading_*.md (README Conventions). The L-lines are joined (a word split over a line end,
'Pao-' / '-lucci', counts once); clear text in { } (it may run over a line end) and punctuation are not counted;
a cipher word is read unless it carries [?...], [...] (one word; [... n] n words) or a supplied letter {+x}.
image_alone = the same count without the words of context_words.tsv; per_by_sentence_as_holes = without the per of that list only.
usage (from this folder): python -I count_words.py reading_R3764.md reading_R3767.md reading_R3768.md"""
import re, sys, json
res = {}
ctx = {}; per = {}                                                     # words per letter that the image alone does not settle
for l in open('context_words.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    k = l.split()[0] if l.startswith('R') else 'R3764'; ctx[k] = ctx.get(k, 0) + 1
    per[k] = per.get(k, 0) + ('\tper\t' in l)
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
    c = ctx.get(re.search(r'R\d+', f).group(0), 0)                # words settled by the sentence (context_words.tsv)
    res[f].update(image_alone=read - c, image_alone_share=round((read - c) / n, 3))
    p = per.get(re.search(r'R\d+', f).group(0), 0); res[f].update(per_by_sentence_as_holes=read - p, per_by_sentence_as_holes_share=round((read - p) / n, 3))
    print(f, res[f])
tot = {k: sum(r[k] for r in res.values()) for k in ('cipher_words', 'read', 'holes', 'image_alone', 'per_by_sentence_as_holes')}
tot['share'] = round(tot['read'] / tot['cipher_words'], 3); tot['per_by_sentence_as_holes_share'] = round(tot['per_by_sentence_as_holes'] / tot['cipher_words'], 3); tot['image_alone_share'] = round(tot['image_alone'] / tot['cipher_words'], 3); print('ALL', tot)
json.dump({'documents': res, 'all': tot}, open('COUNTS.json', 'w'), indent=1)
