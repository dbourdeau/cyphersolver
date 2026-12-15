"""Write the by-eye keys of 12v.8 and 12v.11 into keys_eye/<chain>.json (format of the other keyed chains).
Plaintext: the two verses of Abd al-Samad ibn al-Muadhdhal (d. c. 240/853), found by the isomorph search in
solve_12v/ (REPORT.md); as enciphered. Run from the repository root."""
import json, collections
SKEL = {c: k for k, cs in {'ٮ': 'بتثني', 'ح': 'جحخ', 'د': 'دذ', 'ر': 'رز', 'س': 'سش', 'ص': 'صض', 'ط': 'طظ',
                           'ع': 'عغ', 'ف': 'فق'}.items() for c in cs}
SRC = ('Ashaar corpus (aldiwan.net via arbml/Ashaar_dataset), poem of two verses by Abd al-Samad ibn al-Muadhdhal '
       '(Abbasid, Basra, d. c. 240/853), also https://poetry.dctabudhabi.ae/diwan/poem/53826')
CASES = {
 '12v.8': dict(
   lines={'12v.8': 'S1 S2 S3 S4 S5 S6 | S7 S8 S3 S7 S3 | S5 S4 S9 S6 |',
          '12v.9': 'S3 S10 S11 S12 S7 | S13 S12 S7 S5 | S10 S3 S6 S12 S7',
          '12v.10': '| S7 S5 | S14 S12 S15 S5 | S15 S1 S2 S16 S17 S7 |'},
   words='تكلفني اذلال نفسي لعزها وهان عليها ان اهان لتكرما',
   poem='تكلفني إذلال نفسي لعزها / وهان عليها أن أهان لتكرما',
   verdict=('consistent: 41 signs = 41 letters, 9 groups = 9 words (lengths 6,5,4,5,4,5,2,4,6 equal); one key for '
            '40 of 41 signs; S15 (bowl with three dots) is alif in اهان and lam in لتكرما, one slip or a second value; '
            'alif has three signs (S7, S14, S15)'),
   notes=('Plaintext not in the manuscript (12v l.4-7: al-ʿAlāʾī "solved it and wrote nothing on it"). Found 1 Dec 2026 '
          'by isomorph search against the classical Arabic poetry corpus (solve_12v/poetry_search.py, tolerant.py): '
          'the first verse of a two-verse piece by ʿAbd al-Ṣamad ibn al-Muʿadhdhal; 12v.11 is its second verse. '
          'Transcription re-read on the master 1 Dec 2026 (crops output/ljs51/crops/v12/), agreeing sign for sign '
          'with the earlier inventory.')),
 '12v.11': dict(
   lines={'12v.11': 'S1 S2 S3 S4 | S5 S4 | S6 S4',
          '12v.12': 'S7 S8 S9 S3 S10 | S11 S12 S13 S13 | S6 S14 S15 | S6 S16 S1',
          '12v.13': 'S7 | S10 S2 S4 S1 | S5 S4 S13 S17 | S9 S14 |'},
   words='تقول سل المعروف يحيي ابن اكثم فقلت سليه رب',
   poem='تقول سل المعروف يحيى بن أكثم / فقلت سليه ربَّ يحيى بن أكثما',
   verdict=('consistent: 34 signs = 34 letters, 9 groups = 9 words (two words run over a line end: ال|معروف, اكث|م); '
            'one letter per sign except S1, which writes ت twice and ث once (dots not distinguished); ي has two '
            'signs (S11 teardrop, S13 ring); the cipher stops at رب: the closing يحيى بن أكثما, a repeat of the '
            'first hemistich, is not enciphered'),
   notes=('Plaintext not in the manuscript; found 1 Dec 2026 by isomorph search (solve_12v/), the second verse of the '
          'piece whose first verse is 12v.8. Re-read on the master 1 Dec 2026: a 34th sign stands at the gutter end '
          'of l.12, a ring with a curl and a top stroke in greyer ink, the form of S1 (output/ljs51/crops/v12/'
          'z_row5_end.png); the earlier inventory (33 signs) left it out. Its value ث is what اكثم needs. The stem '
          'with one dot (S16) is a letter (ك), not a divider. ابن is enciphered with its alif.')),
}
for cid, c in CASES.items():
    path = f'targets/ljs51corpus/keys_eye/{cid}.json'
    d = json.load(open(path, encoding='utf8'))
    words = c['words'].split()
    seq = []
    for ln, s in c['lines'].items():
        for pos, sg in enumerate([x for x in s.split() if x != '|'], 1): seq.append((ln, pos, sg))
    letters = ''.join(words)
    assert len(seq) == len(letters), (cid, len(seq), len(letters))
    widx = [i + 1 for i, w in enumerate(words) for _ in w]
    align = [[ln, pos, sg, letters[k], widx[k]] for k, (ln, pos, sg) in enumerate(seq)]
    key = collections.OrderedDict()
    for _, _, sg, ch, _ in align: key.setdefault(sg, collections.Counter())[ch] += 1
    key = {s: dict(v.most_common()) for s, v in sorted(key.items(), key=lambda kv: int(kv[0][1:]))}
    occ = collections.Counter(sg for _, _, sg, _, _ in align)
    rep = sum(n for s, n in occ.items() if n >= 2)
    minority = sum(sum(v.values()) - max(v.values()) for v in key.values())
    sk = {}
    for _, _, sg, ch, _ in align: sk.setdefault(sg, collections.Counter())[SKEL.get(ch, ch)] += 1
    sk_min = sum(sum(v.values()) - max(v.values()) for v in sk.values())
    l2s = collections.defaultdict(set)
    for _, _, sg, ch, _ in align: l2s[ch].add(sg)
    ndiv = sum(s.split().count('|') for s in c['lines'].values())
    d.update({
      'label': "by-eye key from an external plaintext (the verse found in the poetry corpus), not independently confirmed",
      'signs': len(seq), 'letters': len(letters),
      'plaintext_cipher_form': c['words'], 'plaintext_record': c['poem'], 'plaintext_source': SRC,
      'answered': 'yes (by the project, from an external source: the manuscript has no plaintext)',
      'corrections': d.get('corrections') or [], 'plaintext_words': words, 'cipher_lines': c['lines'],
      'alignment': align, 'key': key,
      'measures': {'signs_total': len(seq), 'letters_total': len(letters), 'aligned_pairs': len(seq),
                   'surplus_signs': 0, 'dropped_letters': 0, 'shapes': len(key),
                   'singleton_shapes': sum(1 for n in occ.values() if n == 1),
                   'singletons': [s for s in key if occ[s] == 1], 'repeated_occurrences': rep,
                   'consistency_letter': round((rep - minority) / rep, 3),
                   'consistency_skeleton': round((rep - sk_min) / rep, 3),
                   'shapes_with_two_or_more_letters': {s: v for s, v in key.items() if len(v) > 1},
                   'letters_with_two_or_more_shapes': {ch: sorted(v, key=lambda x: int(x[1:])) for ch, v in l2s.items() if len(v) > 1},
                   'dividers': ndiv, 'groups': len(words), 'words': len(words)},
      'red_check': None, 'verdict': c['verdict'], 'notes': c['notes']})
    if cid == '12v.11':
        for sh in d['shapes']:
            if sh['label'] == 'S16': sh['description'] = 'stem with ONE dot on top (a letter sign, ك, not a divider)'
            if sh['label'] == 'S1': sh['description'] += '; a third instance in greyer ink at the gutter end of l.12 (output/ljs51/crops/v12/z_row5_end.png)'
    json.dump(d, open(path, 'w', encoding='utf8', newline='\n'), ensure_ascii=False, indent=1)
    open(path, 'a', encoding='utf8').write('\n')
    print(cid, d['measures']['consistency_letter'], d['measures']['consistency_skeleton'], d['measures']['shapes_with_two_or_more_letters'])
