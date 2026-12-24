"""Writes profile.json. Counts come from transcription.txt and the line readings (replay.counts()); the outcome.validation
block written by docs/_validate.py --write is kept when the file exists. Run: python3 make_profile.py"""
import json, os, replay
HERE = os.path.dirname(os.path.abspath(__file__))
counts = replay.counts()
K = replay.key()
meta = {
 'f105r': ('Kassel UB 4° Ms. chem. 60[8,1, f. 105r', '1549361605629', 209, 'Two recipes (Aqua cinamomi, Oleum croci) with single cipher words.'),
 'f114r': ('Kassel UB 4° Ms. chem. 60[8,1, f. 114r', '1549361605629', 227, 'A balsam recipe: the ingredients myrrh, saffron, hepatic aloe and cinnamon, and the vessel, in cipher.'),
 'f114v': ('Kassel UB 4° Ms. chem. 60[8,1, f. 114v', '1549361605629', 228, 'Primum ens of minerals and of gems (Paracelsian): the key materials and operations in cipher.'),
 'f115r': ('Kassel UB 4° Ms. chem. 60[8,1, f. 115r', '1549361605629', 229, 'Primum ens from herbs (celandine or melissa): almost the whole procedure is in cipher.'),
 'f115v': ('Kassel UB 4° Ms. chem. 60[8,1, f. 115v', '1549361605629', 230, "On the arcanum of the first matter and of the philosophers' stone: the operations in cipher."),
 'f191r': ('Kassel UB 4° Ms. chem. 60[8,1, f. 191r', '1549361605629', 381, 'Oil of vitriol: vitriol, burnt wine (brandy) and setting it in the sun, in cipher.'),
 'f117r': ('Kassel UB 4° Ms. chem. 60[8,2, f. 117r', '1548932034848', 233, "Water for a remedy: loam water drawn before sunrise, away from the stream, gathered in the waxing moon; with the writer's corrections above the lines."),
 'f118r': ('Kassel UB 4° Ms. chem. 60[8,2, f. 118r', '1548932034848', 235, 'Two marginal notes: use it three days after the full moon; purge three days before the new moon.'),
 'c8f370v': ('Kassel UB 4° Ms. chem. 8, ff. 370v to 371v', '1463471191467', 742, 'Secret urine tests for dropsy, jaundice, epilepsy, syphilis and leprosy; the things to throw in are in cipher.'),
 'c8f360v': ('Kassel UB 4° Ms. chem. 8, f. 360v', '1463471191467', 722, 'An oil against contracture from juniper, beech, savin and larch wood.'),
 'v2f129r': ('Kassel UB 4° Ms. chem. 60[8,2, ff. 129r, 129v and 131r', '1548932034848', 257, 'Four notes: the spirits of amber, oak and guaiacum wood, and how to sweeten vitriol.'),
 'words': ('Kassel UB 4° Ms. chem. 8, ff. 174v to 207r, and 60[8,1, f. 32v', '1463471191467', 350, 'Single words in twelve recipes and a charm: antimony, salt, sulphur, tartar, saltpetre.'),
}
ADDED = ('c8f370v', 'c8f360v', 'v2f129r', 'words')      # issue #3527, Tarruck Wheeler
nsig = {d: 0 for d in replay.DOCS}
for lab, ws in replay.mechanical():
    nsig[lab.split('.')[0]] += sum(len(w) for w in ws)
docs, texts = [], []
for d in replay.DOCS:
    n, h = counts[d]
    shelf, rec, img, summ = meta[d]
    read = h <= 0.05 * n or (n < 40 and h <= 2)
    state = 'read' if read else 'read in part'
    tstate = 'not prose' if d == 'words' else state
    docs.append({
        'id': d, 'read': state, 'shelfmark': shelf,
        'date': 'about 1600 (the volumes run from 1552 to about 1620)', 'year': 1600,
        'country': 'Germany', 'route': "compiler's own recipe book (Alexander Bülbeck)",
        'language': 'German', 'pages': 1, 'cleartext_in_document': 'interspersed',
        'plaintext': {'location': ['none'], 'source': 'No decipherment on or with the page; the catalogue (Broszinski 2011, via the Handschriftenportal) gives none.'},
        'length': {'tokens': nsig[d], 'unit': 'symbols', 'file': 'transcription.txt', 'measured': True},
        'transcription': {'by': 'llm from images', 'source': f'https://orka.bibliothek.uni-kassel.de/viewer/image/{rec}/{img}/',
                          'image_quality': 'good',
                          'notes': 'Signs written down from the ORKA viewer images (IIIF crops, about 2x per line, 3-8x for doubtful signs) by an AI agent on 23 Dec 2026, page by page; the doubtful signs and what they look like are noted under each line of transcription.txt. No second human reader.'},
    })
    t = {'doc': d, 'label': f'{shelf} (ORKA {rec}, image {img})', 'transcription': 'transcription.txt', 'decryption': 'decryption.txt',
         'reading': f'reading_{d}.md', 'translation': f'translation_{d}.md', 'state': tstate,
         'cipher_markup': '⟦⟧', 'cipher_words': n, 'holes': h, 'read_share': round(1 - h / n, 3), 'summary': summ,
         'reading_review': {'grade': 'A', 'by': 'Anthropic Claude Opus 5.5 (the model that made the reading, same session)', 'date': '2026-12-24',
                            'reader_kind': 'model', 'independent': False,
                            'note': 'Read as sentences against the clear German around each cipher word; the holes are single words.'}}
    if d in ADDED:
        docs[-1]['pages'] = {'c8f370v': 3, 'c8f360v': 1, 'v2f129r': 3, 'words': 11}[d]
        docs[-1]['transcription']['notes'] = "Signs as given in issue #3527 (Tarruck Wheeler with Claude Opus 5.6), written in the notation of key.tsv; not compared with the scan by the maintainers."
        docs[-1]['route'] = "recipe book"
        t['reading_review'] = {'grade': 'A', 'by': 'PR review of #3527 (AI agent, for the maintainers); not a person', 'date': '2026-12-24', 'reader_kind': 'model', 'note': 'German sentences; every cipher word fits the clear words around it. Signs not compared with the scan.'}
    else:
        t['reading_review'] = {'grade': 'A', 'by': 'PR review of #3317 (AI agent, for the maintainers); not a person', 'date': '2026-12-24', 'reader_kind': 'model', 'note': 'German recipe sentences with recipe Latin; the cipher words fit the clear text. The scans were opened in the earlier rounds.'}
    if tstate == 'not prose':
        t['note'] = f'Single words in other recipes, not a running text: {n} words, {h} not sure.'
        t.pop('reading_review')
    elif n < 40:
        t['floor_used'] = h > 0.05 * n
        if t['floor_used']:
            t['note'] = f'Read by the short-text floor: {n} cipher words, {h} hole{"s" if h != 1 else ""}.'
    texts.append(t)
TW = sum(c[0] for d, c in counts.items() if d != 'words'); TH = sum(c[1] for d, c in counts.items() if d != 'words')
frac = round(1 - TH / TW, 3)
values = sorted(set(K.values()))
profile = {
 'schema_version': 1,
 'target': 'bulbeck1600',
 'title': "Alexander Bülbeck's recipes partly in cipher, Kassel UB 4° Ms. chem. 60[8,1, 60[8,2 and chem. 8 (catalogue 11859): a simple substitution in planet signs, digits and invented signs, German",
 'documents': docs,
 'system': {
  'types': ['monoalphabetic'],
  'summary': "One sign per letter (w written as two u-circles on one bar, ꝏ; nn once as n with a stroke): planet signs (♀ m, ♁ g, ⊙ h), digits (4-shapes l, 7 n, 8 s, 9 r) and invented or reversed letters (ɔ e, ƨ i, ϶ o, ⊏ t, θ u/v, € z, ħ a, † b, ɛ c, ⟜ d, ʃ f, E k, ρ p, ∂ q). Variant shapes listed in the key: Θ and ● for h, ɥ for a, a Latin-b shape for b (once). Words in German and in recipe Latin, enciphered inside clear German sentences; the dividers , and . are the writer's.",
  'symbol_kind': 'digits and symbols',
  'distinct_symbols': len([v for v in values if len(v) == 1]),
  'diacritics': {'used': False}, 'homophones': {'used': False}, 'nomenclator': {'present': False}, 'nulls': {'present': False},
  'key_order': 'random', 'word_division': 'kept',
 },
 'conditions': {
  'prior_solution': {'exists': 'online', 'found': 'after reading', 'used': False,
                     'where': 'Matthew Kennedy, "Paleographic Cryptanalysis, Diplomatic Edition, and Cross-Codex Key Analysis of Early Modern Hessen-Kassel Alchemical Ciphers" (preprint, Zenodo, 26 Nov 2026, https://doi.org/10.5281/zenodo.24574566, CC BY 4.0): a key of 17 sign classes found from the signs of the same eight folios, and a partial reading. Not known here and not used: the maintainers pointed to it in their second review of PR #3317 (23 Dec 2026), after this key and reading were made; the catalogue vetting of 21 Dec 2026 (DECODE harvest, Cryptiana, GL.htm, Broszinski 2011, the HistoCrypt survey of alchemical cryptography) had found no reading. Compared in NOTES.md, "Earlier work". F. 212r (named in the catalogue note) carries two rows of a different sign alphabet with no letter values; it is not this cipher and was not used.'},
  'inputs': ['images', 'transcription'],
  'attack': 'ciphertext-only',
  'human_role': 'The person behind the handle twocool asked the agent to work on catalogue entries and to publish under that handle; they did not read the signs. No blind sign sheet.',
  'tools': ['ORKA Kassel IIIF viewer', 'Python', 'C substitution annealer with an Early New High German 5-gram model (solve/)'],
  'models': ['Anthropic Claude (agent): transcription, solve, reading, this folder'],
  'first_date': '2026-12-22', 'last_date': '2026-12-24',
 },
 'solution': [
  {'date': '2026-12-22', 'kind': 'transcription', 'technique': ['manual reconstruction'],
   'what': 'First-pass sign transcription of f. 115r (11 lines, solve/ct_115r_firstpass.txt) with provisional codes; several shapes merged (4/7, 9 with and without its crossing stroke).', 'result': 'worked'},
  {'date': '2026-12-22', 'kind': 'solver', 'technique': ['simulated annealing', 'language-model scoring'],
   'what': 'Substitution annealer on the f. 115r signs alone (no clear words, no crib) with a 5-gram model of German print 1520-1660 (DTA, 542 texts): 3 seeds x 24 restarts give the same best key (score -928.8), which reads "zerstos zu einem mus ... rosmist zu dieseriren ... das rein uom unreinen ... an uer sonnen steuen ein monat so finstu am toden ein nisueor ... das sartz daraue ... das seleidt uon einander". With the clear words of the page as context the same key comes out.', 'result': 'worked'},
  {'date': '2026-12-22', 'kind': 'control', 'technique': ['statistical test'],
   'what': 'solve/control_shuffle.py: the same solver on 20 shuffles of the f. 115r sign stream (word lengths kept): best scores -1216 to -1341 (median -1300) against -928.8 for the real text, all gibberish.', 'result': 'worked'},
  {'date': '2026-12-22', 'kind': 'reading', 'technique': ['manual reconstruction', 'contextual inference'],
   'what': "The solver's wrong values (♁ s, ɛ e, ⊙ r, Θ l, † t) and the merged shapes were corrected at the scan from words the key nearly gave (versigillire, sigillo hermetis, scheidt, boden, schweben); the key then read ff. 105r, 114r, 114v, 115v and 191r without change.", 'result': 'worked'},
  {'date': '2026-12-23', 'kind': 'reading', 'technique': ['manual reconstruction'],
   'what': "Second volume, ff. 117r-118r (not opened by the catalogue): the same key reads the cipher runs and the writer's interlinear corrections (leimen wasser, vor aufgangh der sonnen geschöpfet, nicht gegen dem stram, zunemenden mon, drei tage nach dem vollen mon, vor dem neuen monde).", 'result': 'worked'},
  {'date': '2026-12-23', 'kind': 'transcription', 'technique': ['manual reconstruction'],
   'what': "After the maintainers' review of PR #3317 (the transcription had been generated from the reading): all eight pages transcribed again sign by sign from the scans, and the decryption, replay, validation and count rerun from that file. The scan changed 14 cipher words (per for mer, arrena, findstu, spissuni for spis suai, andern, resolviert, resolviers, coagulirs twice, aufgangh twice, eher for oder, k: for t:, schben for the struck schdben), two words read as clear before are cipher (auf ein, f. 105r), and the run on f. 118r gebrauchen has a b-shaped sign; the key is unchanged but for variant shapes.", 'result': 'worked'},
  {'date': '2026-12-24', 'kind': 'transcription', 'technique': ['manual reconstruction'],
   'what': "After the maintainers' second review: at the scans, the first sign of pellican (f. 114r) is the m-sign, so the key gives mellican, a slip of the writer, read [p]ellican; the correction above f. 117r line 5 has four signs, deme, which closes a hole (ihn deme zunemenden mon); the sign after leimen (f. 117r line 4) has the 4-head of l with a second bar and stays a hole. The clear text the reviewer named was checked at the scans and corrected (ff. 105r, 114r, 114v, 115v, 117r, 118r, 191r), the English changed to match, and the count, replay and validation rerun. Matthew Kennedy's earlier preprint is named and compared (NOTES.md).", 'result': 'worked'},
  {'date': '2026-12-24', 'kind': 'reading', 'technique': ['key matching'],
   'what': 'Tarruck Wheeler with Claude (issue #3527): the unchanged key reads 27 words on ff. 370v to 371v and 12 on f. 360v of 4° Ms. chem. 8, 18 on ff. 129r to 131r of 60[8,2, and 31 of 35 single words in other recipes.', 'result': 'worked'},
 ],
 'outcome': {
  'first_break': False,
  'class': 'read' if TH <= 0.05 * TW and all(t['state'] in ('read', 'not prose') for t in texts) else 'read in part',
  'key': 'recovered',
  'method': 'key recovered from ciphertext-only',
  'method_basis': 'The key came from the f. 115r signs alone with a language model (solve/), and was then corrected by hand at the scan. An earlier key and partial reading of the same folios (Matthew Kennedy, Zenodo preprint, 26 Nov 2026) was not known here and was not used, so this is an independent solution.',
  'key_evidence': 'The key, fixed on f. 115r, reads the other seven pages, and more pages in a third volume, without change, including words it was never fitted to (salormoniack, aloepatico, zunemenden mon, gebrandten wein); shuffled controls score far below.',
  'verification': ['statistical test', 'historical consistency'],
  'provenance': 'contributed',
  'credits': [{'who': 'two-cool', 'role': 'solution', 'date': '2026-12-23',
               'note': 'twocool (GitHub: two-cool), with Anthropic Claude (transcription, solve, reading, this folder). Independent of the earlier preprint, which was not used.',
               'source': 'pull request (this folder)'},
              {'who': 'dragstripfarm', 'role': 'prior solution', 'date': '2026-11-26',
               'note': 'Matthew Kennedy: key from the signs and a partial reading of the same eight folios, Zenodo preprint of 26 Nov 2026 (https://doi.org/10.5281/zenodo.24574566). Credited as dragstripfarm on the maintainers\' word that the preprint\'s author is the contributor of that name; not used here.',
               'source': 'https://doi.org/10.5281/zenodo.24574566'},
              {'who': 'tarruckwheeler', 'role': 'new cipher with solution', 'date': '2026-12-24',
               'note': 'Found the same alphabet in 4° Ms. chem. 8 and on more pages of 60[8,1 and 60[8,2; transcription, reading and translation of those pages, with Claude Opus 5.6 (issue #3527). The key was already public.'},
              {'who': 'bourdeau', 'role': 'new cipher', 'date': '2026-12-21', 'note': 'Catalogue entry 11859.'}],
  'contribution': ['transcription', 'key recovered'],
  'key_file': 'key.tsv',
  'fraction_read': frac, 'fraction_read_method': 'measured', 'fraction_read_unit': 'words',
  'fraction_read_source': f'{TW} cipher words in the eleven running texts, {TH} holes (unread [..], guessed [?x], or with a supplied letter), counted by replay.counts() from transcription.txt and lines_<page>.md; clear words not counted. A word that runs on into the next line counts once. The single words in other recipes are counted apart: {counts["words"][0]} words, {counts["words"][1]} not sure.',
  'gaps': [
   {'item': 'f. 105r line 1, ρʃ (key: pf)', 'blocker': 'too-short', 'detail': 'two signs after "Laß ein", beside the marginal "putre:"; perhaps an abbreviation (p...f...), not resolved.'},
   {'item': 'f. 115r L9, ⟜♀ (key: dm)', 'blocker': 'too-short', 'detail': 'read as a guess, [?dem], with the e left out as in schwben; not sure.'},
   {'item': 'f. 115r L9-L10, 8ρƨ8= 8θ7ƨ (key: spissuni)', 'blocker': 'too-short', 'detail': 'the key gives the word whole; it is not a German or Latin word as written, perhaps spissum (thick) with ni for m; marked [?spissuni].'},
   {'item': 'f. 117r line 4, ɋ: (key: l:)', 'blocker': 'too-short', 'detail': 'a one-sign abbreviation after "Der leimen": the 4-head of l with a second bar below it (the crossbar of the m-sign); l or m, not resolved.'},
   {'item': 'f. 114r line 5, ♀ɔɋɋƨɛħ7 (key: mellican)', 'blocker': 'too-short', 'detail': 'the writer wrote the m-sign for p; read [p]ellican, counted as a hole.'},
   {'item': 'f. 115v line 11, mona[t]', 'blocker': 'illegible', 'detail': 'the last sign is in the gutter; only a faint upright shows.'},
   {'item': '4° Ms. chem. 8, f. 191r: thon, bolus, armenus; 60[8,1, f. 32v: geples', 'blocker': 'illegible', 'detail': 'one sign in each word does not match the key table, or is too small; the sense gives the letter.'},
   {'item': '4° Ms. chem. 8, f. 179r, right edge', 'blocker': 'illegible', 'detail': 'about five signs, half covered by the next leaf on the scan.'},
   {'item': 'f. 117r, cancelled stretches', 'blocker': 'illegible', 'detail': 'three stretches cancelled by the writer (blotted, or overwritten with loops) are not transcribed; the words written above them replace them and are read.'},
  ],
  'texts': texts,
 },
}
p = os.path.join(HERE, 'profile.json')
if os.path.exists(p):
    old = json.load(open(p, encoding='utf-8')).get('outcome', {}).get('validation')
    if old: profile['outcome'] = {'validation': old, **profile['outcome']}
json.dump(profile, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(TW, TH, frac, profile['outcome']['class'], {d: counts[d] for d in replay.DOCS})
