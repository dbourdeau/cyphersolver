"""Count the period decipherment (interlinear gloss) of Molinari's glossed pages and letters as readings, by words.

Run from the repository root:  python targets/molinari1765/reading/count_glosses.py
Sources: Viktor Kvant's adjudicated transcription (contributor_kvant/D/*.tsv, column 'klartext') for the glossed pages
in his files, and reading/glosses_*.txt for pages transcribed here. A word is a run of letters or digits; an elided
article or pronoun (qu', l', d', s', n', m') counts as its own word. '[?]' is a word not read; '[word?]' is a doubtful
reading and counts as read. Bare duplicates (no gloss) and glossed duplicates (00064_R = dup of 00062_R,
archived in reading/duplicate_00064.txt; 00111-00114 = dup of 00107-00110) are listed and not counted.
"""
import csv, glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'contributor_kvant', 'D')
WORD = re.compile(r"\[\?\]|[^\W_]+'?", re.UNICODE)

LETTERS = [
    ("1764-09-06", "6 Sept 1764",  ["00011_L", "00011_R", "00012_L"], []),
    ("1765-01-22", "22 Jan 1765",  ["00062_R"], ["00064_R (glossed duplicate, archived in duplicate_00064.txt)"]),
    ("1765-02-09", "9 Feb 1765",   ["00070_L", "00070_R", "00071_L"], []),
    ("1765-02-22", "22 Feb 1765",  ["00107_R", "00108_L", "00108_R", "00109_L", "00109_R", "00110_L", "00110_R"], ["00111-00114 (glossed duplicate)"]),
    ("1765-03-21", "21 Mar 1765",  ["00116_L", "00116_R", "00117_L", "00117_R", "00118_L", "00118_R", "00119_L"], []),
    ("1765-04-18", "18 Apr 1765",  ["00133_L", "00133_R", "00134_L"], ["00132_R (1 unglossed bottom cipher row)", "00138_L (bare duplicate)"]),
    ("1765-05-20", "20 May 1765",  ["00139_R", "00140_L", "00140_R", "00141_L"], []),
    ("1765-06-08", "8 Jun 1765",   ["00149_L", "00149_R", "00150_L"], ["00153_L (bare duplicate)"]),
    ("1765-06-14", "14 Jun 1765",  ["00155_R", "00156_L"], ["00158_L (bare duplicate)"]),
    ("1765-07-08", "8 Jul 1765",   ["00172_L", "00172_R"], []),
    ("1770-07-07", "7 Jul 1770",   ["00363_R", "00364_L", "00364_R"], ["00366_R (bare duplicate)"]),
]

def count(text):
    toks = WORD.findall(text)
    return len(toks), sum(1 for t in toks if t == '[?]')

pages, bare = {}, []
for f in sorted(glob.glob(os.path.join(D, '*.tsv'))):
    name = os.path.basename(f)[len('R0003585_'):-4]
    rows = list(csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'))
    text = ' '.join((r.get('klartext') or '').strip() for r in rows)
    if not text.strip():
        bare.append(name); continue
    n, h = count(text)
    pages[name] = {'source': 'Kvant D/', 'gloss_lines': sum(1 for r in rows if (r.get('klartext') or '').strip()), 'words': n, 'not_read': h}

for f in sorted(glob.glob(os.path.join(HERE, 'glosses_*.txt'))):
    cur = None; buf = {}
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('#') or not line.strip():
            continue
        if line.startswith('== '):
            cur = line[3:].strip().replace(' left', '_L').replace(' right', '_R'); buf[cur] = []; continue
        buf[cur].append(line)
    for p, lines in buf.items():
        n, h = count(' '.join(lines))
        pages[p] = {'source': os.path.basename(f), 'gloss_lines': len(lines), 'words': n, 'not_read': h}

# Verify 1-to-1 coverage of all counted pages in LETTERS
assigned = [p for _, _, plist, _ in LETTERS for p in plist]
assert sorted(assigned) == sorted(pages.keys()), f"Mismatch: {set(assigned) ^ set(pages.keys())}"

letters_out = []
for iso, label, plist, notes in LETTERS:
    l_lines = sum(pages[p]['gloss_lines'] for p in plist)
    l_words = sum(pages[p]['words'] for p in plist)
    l_holes = sum(pages[p]['not_read'] for p in plist)
    letters_out.append({
        'date': iso,
        'label': label,
        'pages': plist,
        'gloss_lines': l_lines,
        'words': l_words,
        'read': l_words - l_holes,
        'not_read': l_holes,
        'notes': notes,
    })

tot = sum(v['words'] for v in pages.values()); holes = sum(v['not_read'] for v in pages.values())
out = {
    'pages': pages,
    'letters': letters_out,
    'bare_duplicates_not_counted': bare,
    'glossed_duplicates_not_counted': ['00064_R', '00111-00114'],
    'unglossed_cipher_pages': ['00132_R (1 bottom row)'],
    'letter_count': len(letters_out),
    'page_count': len(pages),
    'words': tot,
    'read': tot - holes,
    'not_read': holes,
}
json.dump(out, open(os.path.join(HERE, 'gloss_counts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

for p, v in pages.items():
    print(f"{p:10} {v['source']:30} lines {v['gloss_lines']:3} words {v['words']:4} not read {v['not_read']}")
print("-" * 78)
for L in letters_out:
    print(f"{L['date']} ({L['label']:11})  pages {len(L['pages']):2}  lines {L['gloss_lines']:3}  words {L['words']:4}  read {L['read']:4}/{L['words']:4}")
print("-" * 78)
print(f"total: {tot - holes} read of {tot} gloss words across {len(pages)} glossed pages ({len(letters_out)} letters)")
print(f"bare duplicates not counted: {', '.join(bare)}")
print("glossed duplicates not counted: 00064_R (dup of 00062_R), 00111-00114 (dup of 00107-00110)")
