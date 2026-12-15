# Build targets/brandolini1453/profile.json from fixed data here, the family C steps of ../sforza1598/profile.json and
# counts.json (work/assemble.py). usage: python work/gen_profile.py   (run from targets/brandolini1453)
import json, subprocess, sys

DOCS = [  # rec, cart. no., pages, date, summary
    ('R5505', 31, 2, '[3] January [1453], Fosa',
     'Brandolini reports reaching the Mirandola on New Year\'s day and the offers made to him through ser Cristoforo, '
     'the cancelliere of conte Iacomo (probably Piccinino); he discusses an enterprise proposed to him, his men and horses, and asks '
     'for Francesco Sforza\'s direction.'),
    ('R5506', 32, 2, '[7] January [1453], Fosa',
     'On conte Iacomo (probably Piccinino) gathering men-at-arms, the losses Brandolini suffered (his horses taken by the party '
     'written with the sign B6), and his wish to bring men over to Sforza\'s side.'),
    ('R5504', 30, 2, '[10] January [1453]',
     'A long reply to a letter of Sforza brought by a courier: news passed through the country, the people around '
     'Brandolini at the Mirandola, and how he means to govern himself; signed "Brandolinus".'),
    ('R5514', 40, 1, 'penultimate day of January [1453], Fosa',
     'News learned on the return of ser Antonio da Pesaro: the death of a messer [unread] is being planned through '
     'mediation; he stays ready for Sforza\'s orders.'),
    ('R5517', 43, 1, '[5] February [1453], Fosa',
     'Advice on an enterprise (Urbino is named in the letter): the place is weak and could be taken easily before it '
     'is fortified; it would need at least seven thousand men; he leaves the decision to Sforza.'),
    ('R5515', 41, 1, '13 February [1453], Fose',
     'Ser Francesco, his cancelliere, came back in the night from "the friend" with full commission and money; '
     'the country is exhausted and he needs Sforza\'s backing to stay; the Urbino enterprise again.'),
    ('R5518', 44, 1, '27 February [1453], Fosa(?)',
     'He cannot stay longer in this country for the dearth of straw and of everything else and the dangers; he asks '
     'Sforza to decide where he is to go, so that he can supply himself and serve Sforza\'s state.'),
    ('R5503', 29, 1, '[day not read] January [1453]',
     'News from Legnago (the Venetian provveditore there), the ingratitude shown to him, the horses of his company '
     'held back; signed in cipher "servitor ... Tiberto Brandolinus", with a clear note that the sign below gives his '
     'name.'),
    ('R5502', 28, 1, 'not read [Jan-Feb 1453]',
     'He answers that he is content for conte Iacomo to settle his affair as he pleases but asks for a quick '
     'conclusion, since staying as he is is dangerous; how hated the other party is; names lo conte Iacomo, Lodovico, '
     'the Mirandola.'),
]

C = json.load(open('counts.json'))
SIL = json.load(open('work/marked_letters.json'))  # letters of read words the key replay does not give (replay.tsv)
for _r in list(C):
    if _r != 'all': C[_r]['strict'] = C[_r]['read'] - SIL.get(_r, 0)
C['all']['strict'] = sum(C[_r]['strict'] for _r in C if _r != 'all')
import glob
ALL = [x for f in sorted(glob.glob('transcription_*.txt')) for l in open(f, encoding='utf-8') if not l.startswith('##') for x in l.split()]
DISTINCT = len(set(ALL)); CODES_OPEN = sum(ALL.count(x) for x in ('olo', 'phi', 'B6'))
SF = json.load(open('../sforza1598/profile.json', encoding='utf-8'))


def measure(f):
    out = subprocess.run([sys.executable, '../../docs/_check_profile.py', '--measure', f], capture_output=True,
                         text=True, encoding='utf-8').stdout
    tok = dist = None
    for w in out.replace(',', ' ').split('\n'):
        if 'tokens' in w and tok is None:
            nums = [int(x) for x in w.split() if x.isdigit()]
            if nums: tok = nums[0]
        if 'distinct' in w and dist is None:
            nums = [int(x) for x in w.split() if x.isdigit()]
            if nums: dist = nums[0]
    return tok, dist, out


documents, texts = [], []
for rec, no, pages, date, summ in DOCS:
    tok, dist, raw = measure(f'transcription_{rec}.txt')
    c = C[rec]
    fr = c['strict'] / c['total']
    length = {'tokens': tok, 'unit': 'symbols', 'measured': True, 'file': f'transcription_{rec}.txt'}
    if dist: length['distinct'] = dist
    documents.append({
        'id': rec,
        'shelfmark': f'Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. {no} (DECODE {rec})',
        'date': date, 'year': 1453, 'country': 'Italy', 'route': 'Fosa (Fossa near the Mirandola?) -> Milan',
        'language': 'Italian', 'cleartext_in_document': 'interspersed',
        'plaintext': {'location': ['none'], 'source': 'Deciphered here.'},
        'length': length,
        'transcription': {'by': 'llm from images', 'source': 'by eye from line crops of the DECODE image (about 1,750 px wide)',
                          'image_quality': 'poor',
                          'notes': f'{pages} page(s); clear words left out of the tokens; three reading passes against the image '
                                   '(7-8 Dec 2026). Look-alike signs kept as one token where the scan does not separate them.'},
        'read': 'read in part'})
    texts.append({
        'doc': rec, 'label': f'{rec}, cart. 1598 no. {no}, {date}',
        'transcription': f'transcription_{rec}.txt', 'decryption': f'decryption_{rec}.txt',
        'reading': f'reading_{rec}.md', 'translation': f'translation_{rec}.md', 'language': 'it',
        'state': 'read in part',
        'reading_review': {'grade': 'B', 'by': 'Claude (model); no person has re-read it', 'date': '2026-12-08',
                           'note': f'Sentences form across most lines, with holes in many; {c["strict"]} of {c["total"]} '
                                   f'letters ({fr:.0%}) in read words under the key, {c["total"] - c["strict"] - c["open"]} more in conjectures or read by sense.'},
        'summary': summ})

A = C['all']
frac = round(A['strict'] / A['total'], 3)
famC = SF['solution'][3:31]
steps = list(famC) + [
    {'date': '2026-11-20', 'kind': 'verification', 'technique': ['statistical test'],
     'what': 'prabal-rje\'s independent family C key (pull request 825, R5504 p. 1 and R5505 p. 2, recovered from the '
             'ciphertext alone, by his own record without our work) compared with ours: 245 of 392 letters (62%) of our R5504 p. 1 ll. 1-16 '
             'decryption fall in blocks common with his decode, against at most 45% for 100 shuffles of his key values.',
     'result': 'worked'},
    {'date': '2026-12-07', 'kind': 'transcription',
     'what': 'Every page cut into line crops; each letter re-read line by line against the image (work/READ_BRIEF.md): '
             'tokens corrected; untranscribed lines and pages added (R5502 foot, R5503 signature, R5506 ll. 24-35 and '
             'p. 2, R5504 rest of p. 1 and p. 2, R5505 ll. 9-38 and p. 2, all of R5515). First-pass read share 31-61% per letter.',
     'result': 'partial'},
    {'date': '2026-12-07', 'kind': 'hypothesis', 'technique': ['key-structure hypothesis', 'contextual inference'],
     'what': 'Word signs and nulls identified from their places: SS/SB = che, lambda and A = con/com, < = como; P, ct, '
             'cup u, crossed m, k, BYG, od, Eb, the six-armed star, the barbell w, the "2 o" group and Xd are nulls; '
             'the clear word "quando" stands as a null inside cipher words. Writer identified from the cipher signature '
             '(R5506 "Servitor Tibertus Brandolinus"; R5504, R5503 and R5505 in part).',
     'result': 'worked'},
    {'date': '2026-12-08', 'kind': 'solver', 'technique': ['simulated annealing', 'language-model scoring'],
     'what': 'CTTS re-solve on the corrected tokens (7,266 signs, word signs and nulls removed, two seeds): the same '
             'letter key.', 'result': 'worked'},
    {'date': '2026-12-08', 'kind': 'solver', 'technique': ['beam/DP decoding', 'language-model scoring'],
     'what': 'Lattice decode (work/lattice2.py): each look-alike token takes one of its observed values (t = o/i/a, '
             '+ = a/o/i, p = l/u, E/e = f/t, q = e/i/m, o = a/u, L = r/h, 1 = c/h, r = b/a, 3 = g/m), chosen by the '
             'it-cinquecento 5-gram model; used as a guide for the readers, not as a reading.', 'result': 'partial'},
    {'date': '2026-12-08', 'kind': 'reading',
     'what': 'Second reading pass with the lattice decode beside each line (work/READ2_BRIEF.md); a word counts as read '
             'only from the tokens under the key and the look-alike sets, or with a token change the image supports: '
             '67.2% of letters in read words.', 'result': 'partial'},
    {'date': '2026-12-08', 'kind': 'reading',
     'what': f'Third pass: every line still holding an unread run checked on the image (work/READ3_BRIEF.md); new '
             f'values dotted d = f, looped Z = z; star typed X and barred o typed O found and fixed. The readers count: {A["read"]} '
             f'of {A["total"]} letters ({A["read"] / A["total"]:.1%}) in read words; the key replay (docs/_replay.py) gives {A["strict"]} ({frac:.1%}) of them '
             f'under the key and the declared look-alike sets, the rest read by sense without a mark; {(A["read"] + A["conj"]) / A["total"]:.1%} with '
             f'conjectures (counts.json).', 'result': 'partial'},
    {'date': '2026-12-08', 'kind': 'literature search',
     'what': 'Writer checked in the Dizionario Biografico (Tiberto Brandolini, P. Partner 1972): captain of Venice '
             'until 4 Nov 1452, went over to Sforza in mid-December 1452 and took refuge at the Mirandola; fits the '
             'letters\' "Fosa" and their dates. No edition or calendar of these letters found.', 'result': 'partial'},
]

prof = {
    'schema_version': 1, 'target': 'brandolini1453',
    'title': 'Tiberto Brandolini to Francesco Sforza, nine cipher letters from Fosa, January-February 1453 (ASMi cart. 1598)',
    'documents': documents,
    'system': {
        'types': ['homophonic'],
        'summary': 'Homophonic substitution of about 45 signs (letters, digits, crosses, barred and looped o, lambda shapes), '
                   'two to five signs for the vowels, three word signs (che, con/com, como) and about a dozen nulls; '
                   'cipher runs alternate with clear Italian words.',
        'symbol_kind': 'symbols', 'distinct_symbols': DISTINCT,
        'diacritics': {'used': True}, 'homophones': {'used': True},
        'nomenclator': {'present': True},
        'nulls': {'present': True}, 'key_order': 'unknown', 'word_division': 'none', 'doubled_letters': 'unknown',
        'sibling_key': 'none',
        'notes': 'Nomenclator: three word signs only (che, con/com, como); B6 may stand for a party noun. distinct_symbols counts every token type in the transcriptions, rare shapes and variants included. Dots distinguish sign variants that the 1,750-px scans do not always show; look-alikes read as value sets.'},
    'conditions': {
        'prior_solution': {'exists': 'no',
                           'where': 'No decipherment on the leaves or in DECODE (status N/A); no matching key among the 208 '
                                    'key sheets of cart. 1597/1598; no edition found. prabal-rje recovered a key '
                                    'independently (pull request 825, 19 Nov 2026) and decoded two pages without reading them.',
                           'found': 'not found', 'used': False},
        'inputs': ['images'], 'attack': 'ciphertext-only',
        'human_role': 'The user chose the target and asked to solve it; transcription, solving and reading by the model.',
        'tools': ['CTTS (Lasry) run headless', 'Python', 'lang/ n-gram models'],
        'models': ['claude-opus-5-5', 'claude-sonnet-5-5'], 'sessions': 3,
        'first_date': '2026-11-14', 'last_date': '2026-12-08'},
    'solution': steps,
    'outcome': {
        'class': 'read in part', 'key': 'recovered',
        'method': 'key recovered from ciphertext-only',
        'method_basis': 'CTTS found the first key from R5518 alone; fitted on R5518 and R5514 and corrected by hand, it decrypted the '
                        'other letters out of sample (40-47% of letters in dictionary words against 10-23% shuffled); an independent '
                        'decode by prabal-rje shares 62% of letters in common blocks with ours on R5504 p. 1 ll. 1-16.',
        'contribution': ['transcription', 'key recovered', 'sender or date identified'],
        'fraction_read': frac, 'fraction_read_method': 'measured',
        'fraction_read_source': 'letters inside read words over the read: lines of the last pass (work/assemble.py, counts.json), less the letters of words the key replay gives otherwise without a mark (replay.tsv, work/marked_letters.json); '
                                'conjectures and unread letters counted apart; clear text and nulls not counted',
        'verification': ['matched control', 'key confirms', 'historical consistency', 'statistical test'],
        'key_file': 'key.json',
        'texts': texts,
        'credits': [{'who': 'prabal', 'role': 'verification', 'date': '2026-11-19',
                     'note': 'an independent key for family C from the ciphertext alone (R5504 p. 1, R5505 p. 2) and its '
                             'decodes, made, by his own record, without our work; 62% of the letters of our R5504 p. 1 ll. 1-16 decryption fall in blocks common with his '
                             'decode (pull request 825)',
                     'source': 'https://github.com/dbourdeau/cyphersolver/pull/825', 'published': True}],
        'codes_open': {'open': 4, 'tokens_open': CODES_OPEN},
        'fraction_read_unit': 'tokens',
        'gaps': [],  # filled from NOTES below
        'notes': 'Split from catalogue 1311 / targets/sforza1598 family C (one key, one entry); catalogue 2630.'},
}
old = None
try:
    old = json.load(open('profile.json', encoding='utf-8'))
except FileNotFoundError:
    pass
if old and 'validation' in old.get('outcome', {}):
    prof['outcome']['validation'] = old['outcome']['validation']
    for s in old['solution']:
        if 'Statistical validation' in s.get('what', '') and s not in prof['solution']:
            prof['solution'].append(s)
GAPS = json.load(open('work/gaps.json', encoding='utf-8'))
prof['outcome']['gaps'] = GAPS
json.dump(prof, open('profile.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('written; fraction_read', frac, 'tokens', [d['length']['tokens'] for d in documents])
