"""Write keys_eye/3v.12+49r.1.json, the joint key of the cipher that begins on f. 3v l.12-13 and ends on f. 49r l.1-4
(solve_30v/REPORT.md, 2 Dec 2026), and bring the chain record of 3v.12 into line with it. The two older key files
(3v.12.json, an inventory that still counted the 13 signs of f. 4r, and 49r.1.json) are removed: the viewer places
every key file's lines on the page, so they would letter the same signs twice. Run once, from the repository root:

    python targets/ljs51corpus/solve_30v/write_join.py
"""
import collections, glob, json, os

D = 'targets/ljs51corpus/'
old = json.load(open(D + 'keys_eye/49r.1.json', encoding='utf-8'))

WORDS = 'هتفن ضحي علي بان بسلع سواجع كم سلين شج يرجع سفكن دمي وما يدرين شوقا ولا يدرين يوما در دمع'.split()
LINES = collections.OrderedDict([
    ('3v12', 'H5 T1 S7 S9 | D1 H1 S12 | S5 S17 S12 | S3 A2 S9 |'),
    ('3v13', 'S3 S6b S17 S5 | S6 S13 A2 S2 S5 | S8 S11 | S6 S17 S3 S9 |'),
])
for n, labs in old['cipher_lines'].items():
    LINES['49r%02d' % int(n)] = None
# the 49r rows with their dividers, from the alignment of the older record (word numbers shifted by the 8 words of 3v)
rows49 = collections.OrderedDict()
for line, pos, lab, letter, word in old['alignment']:
    rows49.setdefault(line, []).append((lab, letter, word))
for line, items in rows49.items():
    out = []
    for i, (lab, letter, word) in enumerate(items):
        out.append(lab)
        if i + 1 == len(items) or items[i + 1][2] != word:
            out.append('|')
    LINES['49r%02d' % line] = ' '.join(out)

alignment, w, k = [], 0, 0
for key, seq in LINES.items():
    pos = 0
    for tok in seq.split():
        if tok == '|':
            assert k == len(WORDS[w]), (key, w, k)
            w, k = w + 1, 0
            continue
        pos += 1
        alignment.append([key, pos, tok, WORDS[w][k], w + 1])
        k += 1
assert w == len(WORDS) == 20 and len(alignment) == 70 == sum(map(len, WORDS))
# the 49r part must come out as in the older record
assert [(a[2], a[3]) for a in alignment[28:]] == [(r[2], r[3]) for r in old['alignment']]

key = collections.OrderedDict()
for _, _, lab, letter, _ in alignment:
    key.setdefault(lab, collections.Counter())[letter] += 1
key = {lab: dict(c.most_common()) for lab, c in sorted(key.items(), key=lambda kv: -sum(kv[1].values()))}
by_letter = collections.defaultdict(list)
for lab, c in key.items():
    for letter in c:
        by_letter[letter].append(lab)
singles = sorted(lab for lab, c in key.items() if sum(c.values()) == 1)
repeated = sum(sum(c.values()) for c in key.values() if sum(c.values()) > 1)
majority = sum(max(c.values()) for c in key.values() if sum(c.values()) > 1)

SECOND_READER = 'Second reader (2 Dec 2026): a separate model session, given the rows of 3v and of 49r as images with no letters and no text, counted 13 and 15 signs in groups of 4 3 3 3 and 4 5 2 4 and matched every 3v sign to the 49r sign this key gives it; it found no 49r counterpart for H5, T1, D1, H1, A2 and S6b (A2 close to a mirror image of S10), and judged S6b a different shape from S6. It also saw S17 angular once (3v l.13, بسلع) and rounded twice (3v l.12 على, l.13 سلين), against the angular S17 of 49r l.3; all three are ل here. No person has checked the rows.'
NEW = [
    ('H5', 'two uprights joined at the foot by a bowl whose tail runs out to the left (لے-like)', '3v l.12, sign 1'),
    ('T1', 'U whose left arm is tall and curls at the top (ك-like)', '3v l.12, sign 2'),
    ('D1', 'three-tooth comb on a long base with a tail (سے-like)', '3v l.12, group 2, sign 1'),
    ('H1', 'lying ص-loop with a base tail (صے-like)', '3v l.12, group 2, sign 2'),
    ('A2', 'small loop on a stem with an open arm running out to the right', '3v l.12, group 4, sign 2; 3v l.13, group 2, sign 3'),
    ('S6b', 'tall stem with a long wavy base to the left and no closed loop (the ط shape S6 with its loop open?)', '3v l.13, sign 2'),
]
shapes = [dict(s, crop=s['crop'] + '; also f. 3v l.12-13 where it recurs') if s['label'] in ('S3', 'S5', 'S7', 'S9', 'S12', 'S13', 'S17', 'S2', 'S6', 'S8', 'S11') else s
          for s in old['shapes']]
shapes += [dict(label=a, description=b, crop='master 0084_0011.tif, f. ' + c) for a, b, c in NEW]

d = {
    'chain_id': '3v.12+49r.1',
    'label': "by-eye key from the compiler's plaintext, not independently confirmed",
    'signs': 70, 'letters': 70,
    'plaintext': ' '.join(WORDS),
    'plaintext_record': old['plaintext_record'] and 'هتفن ضحى على بان بسلع سواجع كم سلين شج يرجع / سفكن دمي وما يدرين شوقا ولا يدرين يوما در دمع',
    'plaintext_words': WORDS,
    'cipher_lines': dict(LINES),
    'groups': 20,
    'group_lengths': [len(x) for x in WORDS],
    'shapes': shapes,
    'alignment': alignment,
    'key': key,
    'measures': {
        'signs_total': 70, 'letters_total': 70, 'words': 20, 'groups': 20, 'aligned_pairs': 70, 'surplus_signs': 0,
        'dropped_letters': 0, 'shapes': len(key), 'singleton_shapes': len(singles), 'singletons': singles,
        'repeated_occurrences': repeated, 'consistency_letter': round(majority / repeated, 3), 'consistency_skeleton': 1.0,
        'letters_with_two_or_more_shapes': {l: v for l, v in by_letter.items() if len(v) > 1},
        'shapes_with_two_or_more_letters': {lab: list(c) for lab, c in key.items() if len(c) > 1},
    },
    'surplus_signs': [], 'dropped_letters': [], 'mismatches': [],
    'red_check': None,
    'verdict': ('consistent: f. 3v l.12-13 (28 signs, 8 groups) and f. 49r l.1-4 (42 signs, 12 groups) are one cipher of the two '
                'verses written in clear on 49r l.6-7: 70 signs = 70 letters, 20 groups = 20 words, every group as long as its '
                'word. One sign (S3) is ب twice and ي twice: the tooth letters are not told apart. ي has three shapes, '
                'د two, ا two (S14 on 49r, A2 on 3v) and س two if S6b is not the ط shape S6 with its loop left open.'),
    'notes': [
        'Labels S1-S18 are those of the older record of 49r.1 (42 signs, confirmed sign for sign there). The 3v rows were '
        'read on the master (0084_0011.tif) at 2x on 2 Dec 2026, after the eight words were known from 49r l.6: this part of '
        'the key is not blind. Sixteen of its 28 signs carry 49r labels with the letter they have on 49r (S9 ن three times, '
        'S5 ع three, S17 ل three, S6 س twice, S7 ف, S13 و, S2 ج, S8 ك, S11 م) and S3 is ي once as on 49r; the rest are '
        'S3 as ب (twice), S12 as final ي (twice; S12 and S15 were not told apart on 3v), and six shapes that 49r does not '
        'have: H5 ه, T1 ت, D1 ض, H1 ح (once each, their letters rest on the verse alone), A2 ا (twice) and S6b س (once).',
        'The alif of 3v (A2: loop on a stem, arm to the right) is not the alif of 49r (S14: loop with a tail down-right). '
        'It was compared with the د of 49r (S10: loop with a stem and a tail to the left) and kept apart from it.',
        'The earlier record of 3v.12 counted 29 signs on 3v (its S3 S4 at the start of l.12 are one sign, the ف: a small '
        'tooth joined to a tall stem with a bowl, as on 49r l.1), put the last group of l.13 in another order, and took the '
        '13 signs of f. 4r l.1-2 with it; those are the end of 30v.7 (keys_eye/30v.7.json).',
        'F. 49 followed f. 3 when the text was written: the introduction on 3v l.9-11 and the remark on 49r l.4-5 are '
        'one item. A join of text; the volume itself has not been checked. ' + SECOND_READER,
        'This file replaces keys_eye/3v.12.json (a sign inventory with no letters) and keys_eye/49r.1.json; both are in '
        'the git history before 2 Dec 2026.',
        old['notes'],
    ],
    'parts': {'3v.12': '3v l.12-13', '49r.1': '49r l.1-4'},
}
json.dump(d, open(D + 'keys_eye/3v.12+49r.1.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
open(D + 'keys_eye/3v.12+49r.1.json', 'a', encoding='utf-8', newline='\n').write('\n')
for f in ('3v.12.json', '49r.1.json'):
    os.remove(D + 'keys_eye/' + f)

VERSES = 'هتفن ضحى على بان بسلع سواجع كم سلين شج يرجع / سفكن دمي وما يدرين شوقا ولا يدرين يوما در دمع'


def fix(r):
    if r.get('chain_id') != '3v.12':
        return r
    r['pages'] = [p for p in r['pages'] if p['folio'] == '3v']
    r['signs_per_line'] = [13, 15]
    r['signs_total'] = 28
    r['dividers_total'] = 8
    r['word_groups'] = 8
    r['group_lengths'] = [4, 3, 3, 3, 4, 5, 2, 4]
    r['count_method'] = 'by eye on the master at 2x (2 Dec 2026); the earlier count of 48 took in the 13 signs of 4r l.1-2, which end 30v.7'
    r['style'] = ('cursive Arabic-letter-like signs (لے, ك, سے, صے, ط and ع shapes, the numerals ٨ ٤ 6, a double triangle); '
                  'dotted-stem dividers; black ink, no red. The alphabet of 49r.1')
    r['plaintext_withdrawn'] = r['plaintext']
    r['plaintext'] = {'text': VERSES,
                      'folio_lines': '49r l.6-7 (two verses). 3v l.12-13 enciphers the first 8 words, 49r l.1-4 the last 12',
                      'certainty': 'high', 'source': 'master'}
    r['plaintext_letters'] = 28
    r['plaintext_words'] = 8
    r['fit_check'] = ('fits with 49r.1 as one cipher: 70 signs = 70 letters, 20 groups = 20 words (keys_eye/3v.12+49r.1.json); '
                      'the 28 signs of 3v l.12-13 are هتفن ضحى على بان بسلع سواجع كم سلين')
    r['answered'] = 'yes'
    r['technique_note'] = ("3v l.9-11 (before the block): 'وتعجبت من سرعة حلهما ... وحذف الياء ثم كتب ايده الله في المعنى من نظمه السعيد' "
                           "(then he, may God support him, wrote on the matter from his fortunate verse). The remark after the "
                           "cipher is on 49r l.4-5 (see 49r.1)")
    return r


for p in sorted(glob.glob(D + 'chains_0*.jsonl')):
    raw = open(p, encoding='utf-8').read()
    if '"chain_id": "3v.12"' in raw:
        out = [json.dumps(fix(json.loads(l)), ensure_ascii=False) for l in raw.split('\n') if l.strip()]
        open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
p = D + 'chains_all.json'
recs = [fix(r) for r in json.load(open(p, encoding='utf-8'))]
json.dump(recs, open(p, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
print('ok', d['measures'])
