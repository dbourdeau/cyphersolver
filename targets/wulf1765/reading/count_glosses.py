"""Count the glossed passages of the Salé code (Wenström 1775-1776) as readings, by words.

Run from the repository root:  python targets/wulf1765/reading/count_glosses.py
Sources: Viktor Kvant's adjudicated transcription of Wenström's glossed pages (contributor_kvant/D/3633_0*.tsv, column
'tolkning'; 00018 and 00019 are the same page photographed twice, 00019 counted, 00018 used as a check), and the gloss
of R0003633_00013 right transcribed here (reading/other_passages_transcription.txt, lines G1-G9), and the clear
text written between the struck-through rows of 00024 left and 00027 left (reading/struck_passages_clear_text.txt). A word is a run of
letters or digits; '[?]' is a word not read. Writes reading/gloss_counts.json.
"""
import csv, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'contributor_kvant', 'D')
WORD = re.compile(r"\[\?\]|[^\W_]+", re.UNICODE)

def count(text):
    t = WORD.findall(text)
    return len(t), sum(1 for x in t if x == '[?]')

pages = {}
for name in ('3633_015_L', '3633_015_R', '3633_016_L', '3633_016_R', '3633_019_L', '3633_019_R'):
    rows = list(csv.DictReader(open(os.path.join(D, name + '.tsv'), encoding='utf-8'), delimiter='\t'))
    text = ' '.join(r['tolkning'].strip() for r in rows)
    n, h = count(text)
    pages[name] = {'source': 'Kvant D/ (tolkning)', 'gloss_lines': len(rows), 'words': n, 'not_read': h}
for name in ('3633_018_L', '3633_018_R'):
    a = ' '.join(r['tolkning'] for r in csv.DictReader(open(os.path.join(D, name + '.tsv'), encoding='utf-8'), delimiter='\t'))
    b = ' '.join(r['tolkning'] for r in csv.DictReader(open(os.path.join(D, name.replace('018', '019') + '.tsv'), encoding='utf-8'), delimiter='\t'))
    wa, wb = WORD.findall(a.lower()), WORD.findall(b.lower())
    pages[name.replace('018', '019')]['check_018'] = {'same_word_count': len(wa) == len(wb), 'spelling_differences': [f'{x}/{y}' for x, y in zip(wa, wb) if x != y]}
g = [l.split(':', 1)[1].strip() for l in open(os.path.join(HERE, 'other_passages_transcription.txt'), encoding='utf-8')
     if re.match(r'G\d: ', l)]
n, h = count(' '.join(g))
pages['3633_013_R'] = {'source': 'other_passages_transcription.txt (G1-G9)', 'gloss_lines': len(g), 'words': n, 'not_read': h}
cur = None
for line in open(os.path.join(HERE, 'struck_passages_clear_text.txt'), encoding='utf-8'):
    line = line.rstrip('\n')
    if line.startswith('#') or not line.strip():
        continue
    if line.startswith('== '):
        cur = line[3:].strip(); pages[cur] = {'source': 'struck_passages_clear_text.txt', 'gloss_lines': 0, 'words': 0, 'not_read': 0}; continue
    n, h = count(re.sub(r'\[one word struck through\]', '', line))
    pages[cur]['gloss_lines'] += 1; pages[cur]['words'] += n; pages[cur]['not_read'] += h
tot = sum(v['words'] for v in pages.values()); holes = sum(v['not_read'] for v in pages.values())
json.dump({'pages': pages, 'words': tot, 'read': tot - holes, 'not_read': holes},
          open(os.path.join(HERE, 'gloss_counts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
for k, v in pages.items():
    print(k, v)
print(f'total: {tot - holes} read of {tot} gloss words')
