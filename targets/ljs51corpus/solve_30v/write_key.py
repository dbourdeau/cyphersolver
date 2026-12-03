"""Write the 30v.7 reading into keys_eye/30v.7.json (fields of the other keyed chains) and set the chain as answered
in chains_0054_0077.jsonl and chains_all.json. Run from the repository root: python targets/ljs51corpus/solve_30v/write_key.py"""
import json, collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chain_v2 import LINES, GROUPS, KEY, WORDS, SEQ

D = 'targets/ljs51corpus/'
TEXT = ' '.join(WORDS)
RECORD = 'الشيخ من وسط نجد لا من الأكناف، وفي الفواحش مفنّن كامل الأوصاف، يرى دخول جهنّم إن حوى الأرداف، ويدّعي أنّها من جملة الألطاف'
NEWDESC = {
    'S6': 'angular head, like the numeral ٤ of the hand or a sigma, on a short base (g2.1, g6.1, g10.1, g11.3, g15.4)',
    'S10': 'ع-like head over a closed ring (g4.3, g14.1, g18.5)',
    'S15': 'ع-like head with an open sweeping tail below the line (g19.3 only); may be a loose S10',
    'S20': 'rounded head with a small loop, on a flat base line (g4.2, g15.1)',
    'S21': 'small loop on top of a long straight base line (g3.2 only)',
}
path = D + 'keys_eye/30v.7.json'
d = json.load(open(path, encoding='utf8'))
old_lines = d['cipher_lines']
align, key, w = [], collections.defaultdict(collections.Counter), 0
it = iter(TEXT.replace(' ', ''))
for line, s in LINES.items():
    pos = 0
    toks = s.split()
    for i, t in enumerate(toks):
        if t == '|':
            if i and pos: w += 1 if any(x != '|' for x in toks[:i]) else 0
            continue
        pos += 1
        align.append([line, pos, t, next(it), None])
# word index from the group list (groups run over line ends)
k = 0
for gi, g in enumerate(GROUPS, 1):
    for _ in g:
        align[k][4] = gi; k += 1
for _, _, sg, ch, _ in align: key[sg][ch] += 1
key = {s: dict(key[s]) for s in sorted(key, key=lambda x: int(x[1:]))}
occ = collections.Counter(SEQ)
l2s = collections.defaultdict(list)
for s, v in key.items():
    for ch in v: l2s[ch].append(s)
rep = sum(n for n in occ.values() if n > 1)
shapes = [dict(sh, description=NEWDESC.get(sh['label'], sh['description'])) for sh in d['shapes']]
for lab in ('S20', 'S21'):
    shapes.append({'label': lab, 'description': NEWDESC[lab], 'crop': 'output/ljs51/crops/eye_30v.7/z_L.png row 1' + ('; row 5' if lab == 'S20' else '')})
d.update({
    'label': "by-eye key from the adjacent clear line (30v l.5) and its continuation; not independently confirmed",
    'signs': 94, 'letters': 94,
    'plaintext': TEXT, 'plaintext_cipher_form': TEXT, 'plaintext_record': RECORD,
    'plaintext_source': ("the compiler's solution on f. 4r l.4-7, which followed f. 30v before the leaves were disordered "
                         "(the chain record had it under 3v.12). The 81 signs of f. 30v were read first, without it: "
                         "groups 1-7 from the cipherer's line in clear on 30v l.5, groups 8-20 with the key those seven "
                         "words give and six further signs fixed by the words (solve_30v/REPORT.md, 2 Dec 2026)"),
    'answered': 'yes (the compiler, f. 4r l.4-7; found after the project had read the 81 signs of f. 30v from the clear line of 30v l.5)',
    'plaintext_words': WORDS, 'cipher_lines_2026_11': old_lines, 'cipher_lines': LINES,
    'shapes': shapes, 'shapes_total': len(key),
    'singletons': [s for s in key if occ[s] == 1],
    'alignment': align, 'key': key,
    'measures': {'signs_total': 94, 'letters_total': 94, 'aligned_pairs': 94, 'surplus_signs': 0, 'dropped_letters': 0,
                 'shapes': len(key), 'singleton_shapes': sum(1 for n in occ.values() if n == 1),
                 'singletons': [s for s in key if occ[s] == 1], 'repeated_occurrences': rep,
                 'consistency_letter': 1.0, 'consistency_skeleton': 1.0, 'shapes_with_two_or_more_letters': {},
                 'letters_with_two_or_more_shapes': {ch: v for ch, v in l2s.items() if len(v) > 1},
                 'dividers': 23, 'groups': 23, 'words': 23},
    'verdict': ("consistent: 94 signs = 94 letters, 23 groups = 23 words, equal word for word to the compiler's solution on "
                '4r l.4-7; one letter per sign; ا has two signs (S1, the opening sign, once, and S11) and د two if S15 '
                'is a sign of its own (S10 three times, S15 once). 81 signs on f. 30v l.7-13, 13 on f. 4r l.1-2.'),
    'notes': d['notes'] + [
        'Read 2 Dec 2026 (solve_30v/REPORT.md). The verse-corpus search found no source (best position 50 violations, planted control 12). '
        'A dictionary beam search on the 27 Nov transcription gave الاكناف, كامل الاوصاف and مفنن with a rhyme in -اف; the page '
        'has الشيخ من وسط نجد لا من الاكناف in clear on l.5, whose word lengths 5 2 3 3 2 2 7 are those of groups 1-7.',
        'Re-read of the ayn-like signs on the master at 2x: the old S6, S10 and S15 are five shapes (S6, S10, S15, S20, S21, described under shapes). '
        'With them the clear line takes groups 1-7 with no conflict (24 of 24 letters; 22 of 24 on the old labels) and its 15 signs fix 48 of the 57 signs of groups 8-20. '
        'A second reader grouped the twelve crops blind into the same classes (S10 at g14.1 nearly closed; S21 leaning separate from S20).',
        'After the 81 signs were read the sentence had no end (ويدعي انها ...). The end is at the top of f. 4r: l.1-2 carry 13 signs in this alphabet, من جمله الالطاف, '
        "and l.2-7 the compiler's remark (فاحضرها الشيخ شهاب الدين الي فحللتها سريعا وهي) and his solution, which is the reading word for word, ويدعي and ان حوي الارداف included. "
        'The chain record had 4r l.1-2 and l.4-7 under 3v.12 and read لدن for لا من and انجى للارداف for ان حوى الارداف. F. 4 followed f. 30 when the text was written.',
        'On 4r l.1 the second sign (ن) is drawn as a double hook, not the 3 of f. 30v; the solution fixes it. S15 and S19 occur once each, in ويدعي, which the solution confirms.',
    ]})
json.dump(d, open(path, 'w', encoding='utf8', newline='\n'), ensure_ascii=False, indent=1)
open(path, 'a', encoding='utf8').write('\n')


JOIN = ('2 Dec 2026 (solve_30v/REPORT.md): 3v.12 is the cipher of 3v l.12-13 only, 28 signs in 8 groups, and is the first '
        'part of 49r.1: its groups take هتفن ضحى على بان بسلع سواجع كم سلين (49r l.6, the first eight words of the two '
        'verses) with the 49r.1 values (ن ٨, ج 6, ك double triangle, ع, ل ٤, س the ط shape). F. 49 followed f. 3. '
        'The signs of 4r l.1-2 and the text of 4r l.4-7 belong to 30v.7. A joint key file is still to be written.')


def fix(r):
    if r.get('chain_id') in ('3v.12', '49r.1'):
        r['notes'] = (r.get('notes') or '') + ' ' + JOIN
        r.setdefault('corrections', []).append({'note': JOIN, 'source': 'solve_30v/REPORT.md (2 Dec 2026)'})
        return r
    if r.get('chain_id') != '30v.7': return r
    r['plaintext'] = {'text': TEXT, 'folio_lines': "4r l.4-7 (the compiler's solution; f. 4 followed f. 30). Groups 1-7 are also the clear line of 30v l.5 without مولانا",
                      'certainty': 'high', 'source': 'master'}
    r['plaintext_letters'] = 94; r['plaintext_words'] = 23
    r['signs_total'] = 94; r['dividers_total'] = 23; r['word_groups'] = 23
    r['pages'] = r['pages'] + [{'image': 12, 'folio': '4r', 'lines': [1, 2], 'note': 'the last 13 signs of the block (11 on l.1, 2 at the right end of l.2 with the closing divider); formerly recorded under 3v.12'}]
    r['fit_check'] = 'fits: 94 signs = 94 letters, 23 groups = 23 words; one letter per sign (keys_eye/30v.7.json)'
    r['answered'] = 'yes'
    r['notes'] = (r.get('notes') or '') + " 2 Dec 2026: the 81 signs of f. 30v were read from the clear line of 30v l.5 (solve_30v/REPORT.md); the block then proved to run on at 4r l.1-2, with the compiler's solution on 4r l.4-7, equal to the reading."
    r.setdefault('corrections', []).append({'note': 'the block continues on 4r l.1-2 and is answered on 4r l.4-7 (f. 4 followed f. 30); those lines were recorded under 3v.12', 'source': 'solve_30v/REPORT.md (2 Dec 2026)'})
    return r


for p in sorted(__import__('glob').glob(D + 'chains_0*.jsonl')):
    if p.endswith('chains_0054_0077.jsonl'): continue
    raw = open(p, encoding='utf8').read()
    if '"chain_id": "3v.12"' in raw or '"chain_id": "49r.1"' in raw:
        o2 = [json.dumps(fix(json.loads(l)), ensure_ascii=False) for l in raw.split('\n') if l.strip()]
        open(p, 'w', encoding='utf8', newline='\n').write('\n'.join(o2) + '\n')
p = D + 'chains_0054_0077.jsonl'
out = [json.dumps(fix(json.loads(l)), ensure_ascii=False) for l in open(p, encoding='utf8') if l.strip()]
open(p, 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
p = D + 'chains_all.json'
allr = [fix(r) for r in json.loads(open(p, encoding='utf8').read())]
json.dump(allr, open(p, 'w', encoding='utf8', newline='\n'), ensure_ascii=False, indent=0)
print(TEXT); print(key)
