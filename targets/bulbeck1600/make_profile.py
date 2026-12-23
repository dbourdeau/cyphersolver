import json, build_texts, pages
rd, counts = build_texts.build()
meta = {
 'f105r': ('1549361605629', 209, 'Two recipes (Aqua cinamomi, Oleum croci) with single cipher words.'),
 'f114r': ('1549361605629', 227, 'A balsam recipe: the ingredients myrrh, saffron, hepatic aloe and cinnamon, and the vessel, in cipher.'),
 'f114v': ('1549361605629', 228, 'Primum ens of minerals and of gems (Paracelsian): the key materials and operations in cipher.'),
 'f115r': ('1549361605629', 229, 'Primum ens from herbs (celandine or melissa): almost the whole procedure is in cipher.'),
 'f115v': ('1549361605629', 230, 'On the arcanum of the first matter and of the philosophers\' stone: the operations in cipher.'),
 'f191r': ('1549361605629', 381, 'Oil of vitriol: vitriol, burnt wine (brandy) and setting it in the sun, in cipher.'),
 'f117r': ('1548932034848', 233, 'Water for a remedy: loam water drawn before sunrise, away from the stream, gathered in the waxing moon; with the writer\'s corrections above the lines.'),
 'f118r': ('1548932034848', 235, 'Two marginal notes: use it three days after the full moon; three days before the new moon.'),
}
docs, texts = [], []
nsig = {}
for d, title, lines in pages.DOCS:
    nsig[d] = sum(len([u for u in build_texts.units(t[2]) if u not in ':.,']) for lab, line in lines for t in build_texts.parse(line) if t[0] == 'c')
for d, title, lines in pages.DOCS:
    n, h = counts[d]
    rec, img, summ = meta[d]
    state = 'read' if (h / n <= 0.05 or (n < 40 and h <= 2)) else 'read in part'
    docs.append({
        'id': d, 'read': state,
        'shelfmark': title.split(' (ORKA')[0],
        'date': 'about 1600 (the volumes run from 1552 to about 1620)', 'year': 1600,
        'country': 'Germany', 'route': 'compiler\'s own recipe book (Alexander Bülbeck)',
        'language': 'German', 'pages': 1, 'cleartext_in_document': 'interspersed',
        'plaintext': {'location': ['none'], 'source': 'No decipherment on or with the page; the catalogue (Broszinski 2011, via the Handschriftenportal) gives none.'},
        'length': {'tokens': nsig[d], 'unit': 'symbols', 'file': 'transcription.txt', 'measured': True},
        'transcription': {'by': 'llm from images', 'source': f'https://orka.bibliothek.uni-kassel.de/viewer/image/{rec}/{img}/',
                          'image_quality': 'good',
                          'notes': 'Read from the ORKA viewer images (IIIF crops at full resolution) by an AI agent; no second human reader.'},
    })
    t = {'doc': d, 'label': title, 'transcription': 'transcription.txt', 'decryption': 'decryption.txt',
         'reading': f'reading_{d}.md', 'translation': f'translation_{d}.md', 'state': state,
         'cipher_markup': '⟦⟧', 'cipher_words': n, 'holes': h, 'read_share': round(1 - h / n, 3), 'summary': summ}
    if n < 40: t['floor_used'] = h > 0.05 * n
    texts.append(t)
TW = sum(c[0] for c in counts.values()); TH = sum(c[1] for c in counts.values())
profile = {
 'schema_version': 1,
 'target': 'bulbeck1600',
 'title': "Alexander Bülbeck's recipes partly in cipher, Kassel UB 4° Ms. chem. 60[8,1 and 60[8,2 (catalogue 11859): a simple substitution in planet signs, digits and invented signs, German",
 'documents': docs,
 'system': {
  'types': ['monoalphabetic'],
  'summary': 'One sign per letter (w written as two u-circles on one bar, ꝏ; nn once as n with a stroke): planet signs (♀ m, ♁ g, ⊙ h), digits (4 l, 7 n, 8 s, 9 r) and invented or reversed letters (ɔ e, ƨ i, ϶ o, ⊏ t, θ u/v, € z, ħ a, † b, ɛ c, ⟜ d, ʃ f, E k, ρ p, ∂ q). Words in German and in recipe Latin, enciphered inside clear German sentences; word dividers , and . are the writer\'s.',
  'symbol_kind': 'digits and symbols',
  'distinct_symbols': 22,
  'diacritics': {'used': False}, 'homophones': {'used': False}, 'nomenclator': {'present': False}, 'nulls': {'present': False},
  'key_order': 'random', 'word_division': 'kept',
 },
 'conditions': {
  'prior_solution': {'exists': 'no', 'found': 'not found', 'used': False,
                     'where': 'Catalogue 11859 vetting (21 Dec 2026): DECODE harvest, Cryptiana, GL.htm, Broszinski 2011 and the HistoCrypt survey of alchemical cryptography give no reading. No key on the pages. F. 212r (named in the catalogue note) carries two rows of a different sign alphabet with no letter values; it is not this cipher and was not used.'},
  'inputs': ['images', 'transcription'],
  'attack': 'ciphertext-only',
  'human_role': 'The person behind the handle twocool asked the agent to work on catalogue entries and to publish under that handle; he did not read the signs. No blind sign sheet.',
  'tools': ['ORKA Kassel IIIF viewer', 'Python', 'C substitution annealer with an Early New High German 5-gram model (solve/)'],
  'models': ['Anthropic Claude (agent): transcription, solve, reading, this folder'],
  'first_date': '2026-12-22', 'last_date': '2026-12-23',
 },
 'solution': [
  {'date': '2026-12-22', 'kind': 'transcription', 'technique': ['manual reconstruction'],
   'what': 'First-pass sign transcription of f. 115r (11 lines, solve/ct_115r_firstpass.txt) with provisional codes; several shapes merged (4/7, 9 with and without its crossing stroke).', 'result': 'worked'},
  {'date': '2026-12-22', 'kind': 'solver', 'technique': ['simulated annealing', 'language-model scoring'],
   'what': 'Substitution annealer on the f. 115r signs alone (no clear words, no crib) with a 5-gram model of German print 1520-1660 (DTA, 542 texts): 3 seeds x 24 restarts give the same best key (score -928.8), which reads "zerstos zu einem mus ... rosmist zu dieseriren ... das rein uom unreinen ... an uer sonnen steuen ein monat so finstu am toden ein nisueor ... das sartz daraue ... das seleidt uon einander". With the clear words of the page as context the same key comes out.', 'result': 'worked'},
  {'date': '2026-12-22', 'kind': 'control', 'technique': ['statistical test'],
   'what': 'solve/control_shuffle.py: the same solver on 20 shuffles of the f. 115r sign stream (word lengths kept): best scores -1216 to -1341 (median -1300) against -928.8 for the real text, all gibberish.', 'result': 'worked'},
  {'date': '2026-12-22', 'kind': 'reading', 'technique': ['manual reconstruction', 'contextual inference'],
   'what': 'The solver\'s wrong values (♁ s, ɛ e, ⊙ r, Θ l, † t) and the merged shapes were corrected at the scan from words the key nearly gave (versigillire, sigillo hermetis, scheidt, boden, schweben); the key then read ff. 105r, 114r, 114v, 115v and 191r without change.', 'result': 'worked'},
  {'date': '2026-12-23', 'kind': 'reading', 'technique': ['manual reconstruction'],
   'what': 'Second volume, ff. 117r-118r (not opened by the catalogue): the same key reads the cipher runs and the writer\'s interlinear corrections (leimen wasser, vor aufgang der sonnen geschöpfet, nicht gegen dem stram, zunemenden mon, drei tage nach dem vollen mon, vor dem neuen monde).', 'result': 'worked'},
 ],
 'outcome': {
  'class': 'read in part',
  'key': 'recovered',
  'method': 'key recovered from ciphertext-only',
  'method_basis': 'No key or decipherment exists for these pages; the key came from the f. 115r signs alone with a language model (solve/), and was then corrected by hand at the scan.',
  'key_evidence': 'The key, fixed on f. 115r, reads six other pages in two volumes without change, including words it was never fitted to (salormoniack, aloepatico, zunemenden mon, gebrandten wein); shuffled controls score far below.',
  'verification': ['statistical test', 'historical consistency'],
  'provenance': 'contributed',
  'credits': [{'who': 'two-cool', 'role': 'solution', 'date': '2026-12-23',
               'note': 'twocool (GitHub: two-cool), with Anthropic Claude (transcription, solve, reading, this folder).',
               'source': 'pull request (this folder)'}],
  'contribution': ['transcription', 'key recovered'],
  'key_file': 'key.tsv',
  'fraction_read': round(1 - TH / TW, 3), 'fraction_read_method': 'measured', 'fraction_read_unit': 'words',
  'fraction_read_source': f'{TW} cipher words over eight pages, {TH} holes (unread, guessed or with a supplied letter), counted by build_texts.py from pages.py; clear words not counted. F. 115r alone: 65 words, 5 holes (0.923).',
  'gaps': [
   {'item': 'f. 115r L5 ħ99ɔ4♁ (key: arre?g)', 'blocker': 'workable', 'detail': 'one word after "darnach mer"; no German or Latin word fits the key output.'},
   {'item': 'f. 115r L9-L10 ⟜♀ 8ρƨ8 8θɥƨ (key: dm spis suai)', 'blocker': 'workable', 'detail': 'what the liquor is like; "dm" may be "dem" with e left out, as in "schwben"; spis/suai not found.'},
   {'item': 'f. 117r ɋ: after "Der leimen" and the interlinear ⟜ɔ♀ɔ7 (key: l:, deme?n)', 'blocker': 'workable', 'detail': 'an abbreviation and the end of the writer\'s correction above line 5.'},
   {'item': 'f. 105r ρʃ (key: pf)', 'blocker': 'workable', 'detail': 'two signs after "nim"; may be a clear abbreviation rather than cipher.'},
   {'item': 'f. 115v mona[t]', 'blocker': 'illegible', 'detail': 'last sign hidden in the gutter.'},
   {'item': 'f. 117r cancelled stretches', 'blocker': 'illegible', 'detail': 'three stretches struck out by the writer (blotted or overwritten with loops) are not counted.'},
  ],
  'texts': texts,
 },
}
import os
if os.path.exists('profile.json'):
    old = json.load(open('profile.json', encoding='utf-8')).get('outcome', {}).get('validation')
    if old: profile['outcome'] = {'validation': old, **profile['outcome']}
json.dump(profile, open('profile.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(TW, TH, round(1 - TH / TW, 3), profile['outcome']['class'])
