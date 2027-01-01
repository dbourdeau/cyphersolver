"""Part C: four new folders for messages no target held: kodst1920c, slatercanada1900, code04455radio1921, skm1916.
The readings are the ww1ciphers.com ones, copied at George Lasry's request; states follow the README read bar."""
import collections, importlib.util, sys
from common import *
from measure import sect, running, groups, words
spec = importlib.util.spec_from_file_location('cp', ROOT / 'docs/_check_profile.py'); sys.path.insert(0, str(ROOT / 'docs')); cp = importlib.util.module_from_spec(spec); spec.loader.exec_module(cp)
R = {r['id']: r for r in json.loads((HERE / 'records.json').read_text(encoding='utf-8'))}
KN = {x['id']: x for x in json.loads((HERE / 'kod_new.json').read_text(encoding='utf-8'))}; SL = json.loads((HERE / 'slater_share.json').read_text(encoding='utf-8'))
# 60% of the words stand, but too broken to be followed as sentences:
BROKEN = set('R256 R261 R264 R284 R286 R293 R311 R315 R319 R325 R326 R334 R355 R379 R392 R404 R407 R408 R495'.split())
COPIES = {'R260': '6728', 'R347': '6742', 'R349': '6809', 'R353': '6505', 'R291': '6476 (in part)', 'R360': '6658', 'R093': '6498'}
flat = lambda s: ' '.join(s.split()); unlink = lambda s: re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
def field(r, name):
    m = re.search(r'^- ' + re.escape(name) + r': (.*)$', r['record'], re.M); return m[1].strip() if m else ''
def state(n, h, broken=False):
    if n and (h / n <= .05 or (n < 40 and h <= 2)) and not broken: return 'read', h / n > .05
    return ('read in part' if n and (n - h) / n >= .6 and not broken else 'decoded, not read'), False
def build(t, title, rows, lang, country, system, credits, basis, notes_body, prior, inputs, gaps, sib):
    d = ROOT / 'targets' / t; (d / 'texts').mkdir(parents=True, exist_ok=False); docs = []; tx = []; tab = []; N = S = 0
    for i, text, n, h, broken, note in rows:
        r = R[i]; m = 'm' + r['ww1'][0]; g = groups(r['record']); st, fl = state(n, h, broken); N += n; S += n - h; url = W + r['ww1'][0]
        cr = flat(unlink(r['credit']))
        wr(f'targets/{t}/texts/{m}_transcription.txt', sect(r['record'], 'Transcription').strip().strip('`').strip('\n') + '\n')
        code = [x['group'] for x in g if x.get('note') != 'en clair' and x['group'].strip()]
        if t == 'slatercanada1900': code = [x['group'] for x in g if re.search('[A-Za-z]{3}', x['group']) and re.sub(r'\W', '', x['group']).lower() != re.sub(r'\W', '', x['reading']).lower()]
        wr(f'targets/{t}/texts/{m}_cipher.txt', '\n'.join(' '.join(code[k:k + 10]) for k in range(0, len(code), 10)) + '\n')
        cols = list(g[0]) if g else ['group']
        wr(f'targets/{t}/texts/{m}_groups.tsv', '\t'.join(cols) + '\n' + ''.join('\t'.join(x.get(c, '') for c in cols) + '\n' for x in g))
        wr(f'targets/{t}/texts/{m}_reading.md', f'# {r["title"]}\n\n{text}\n\n## Source\n\n{url}. {cr}. [ ] = open, supplied, or not confirmed by the check described in NOTES.md. {note}\n')
        en = sect(r['record'], 'English')
        if en and lang != 'English': wr(f'targets/{t}/texts/{m}_translation.md', f'# {r["title"]}: English\n\n{en}\n\n## Source\n\n{url}. The translation is of the full text there; it also renders words that stand in square brackets in our copy of the reading.\n')
        ms = cp.measure(d / 'texts' / f'{m}_cipher.txt'); y = re.search(r'(18|19)\d\d', r['date'] or r['title']); ft = [x.strip() for x in re.split('→', field(r, 'From → to'))]
        mat = {'id': m, 'read': st if st != 'decoded, not read' else 'not read', 'shelfmark': unlink(r['archive'] or field(r, 'Archive reference')).replace(' (archive image)', ''), 'date': r['date'] or field(r, 'Date'), 'year': int(y[0]) if y else 1920,
               'country': country, 'route': field(r, 'From → to').replace('→', '->'), 'language': lang, 'cleartext_in_document': 'interspersed' if t == 'slatercanada1900' else 'separate passages', 'plaintext': {'location': ['separate collection' if t == 'skm1916' else 'none']},
               'length': {'tokens': ms['tokens'], 'distinct': ms['distinct'], 'unit': 'code groups', 'measured': True, 'file': f'texts/{m}_cipher.txt'}, 'transcription': {'by': 'published', 'source': url, 'notes': 'Copied from ww1ciphers.com; not compared with the archive image here.'}}
        if len(ft) == 2: mat['places'] = {'from': ft[0], 'to': ft[1]}
        docs.append(mat); e = {'doc': m, 'label': r['title'], 'state': st, 'transcription': [f'texts/{m}_transcription.txt', f'texts/{m}_cipher.txt'], 'decryption': f'texts/{m}_groups.tsv', 'reading': f'texts/{m}_reading.md', 'language': 'en' if lang == 'English' else lang, 'read_share': round((n - h) / n, 3) if n else 0, 'cipher_words': n, 'holes': h}
        if en and lang != 'English': e['translation'] = f'texts/{m}_translation.md'
        if fl: e['floor_used'] = True
        if st != 'decoded, not read': e['reading_review'] = {'grade': 'A' if st == 'read' else 'B', 'by': 'Claude Opus 5.6 (claude-opus-5-6), 31 December 2026; not a person', 'reader_kind': 'model', 'independent': False, 'date': TODAY, 'note': f'Read through as {lang} with its holes: connected sentences' + ('.' if st == 'read' else ', broken at the bracketed words, which are holes, not readings.')}
        tx.append(e); tab.append(f'| [{m}]({url}) | {r["title"]} | {n - h} of {n} | {st} | {note or ""} |')
    c = collections.Counter(e['state'] for e in tx); system['distinct_symbols'] = len({x for e in docs for x in (d / e['length']['file']).read_text(encoding='utf-8').split()})
    cls = 'read' if set(c) == {'read'} else 'read in part'
    p = {'schema_version': 1, 'target': t, 'title': title, 'documents': docs, 'system': system,
         'conditions': {'prior_solution': {'exists': 'online', 'found': 'before attempt', 'used': True, 'where': prior}, 'inputs': inputs, 'attack': 'none', 'human_role': 'Daniel Bourdeau forwarded the list of George Lasry; no person has checked this copy.', 'tools': ['research/ww1ciphers_lasry_2026-12-31 (Python scripts)'], 'models': ['Claude Opus 5.6 (claude-opus-5-6)'], 'sessions': 1, 'first_date': TODAY, 'last_date': TODAY},
         'solution': [{'date': TODAY, 'kind': 'literature search', 'what': f'{LIST}: {len(docs)} message(s) copied from the ww1ciphers.com records in the list, with transcription, groups, reading, translation and credit line.', 'result': 'worked'},
                      {'date': TODAY, 'kind': 'verification', 'what': sib, 'result': 'partial'}],
         'outcome': {'class': cls, 'key': 'partial', 'method': 'read from existing decipherment', 'method_basis': basis, 'first_break': False, 'contribution': ['none'], 'provenance': 'contributed', 'verification': ['independent clear copy'] if t == 'skm1916' else ['key confirms'] if t != 'code04455radio1921' else ['none'],
                     'fraction_read': round(S / N, 4), 'fraction_read_unit': 'words', 'fraction_read_method': 'measured', 'fraction_read_source': f'{S:,} of {N:,} words stand without brackets (outcome.texts, research/ww1ciphers_lasry_2026-12-31/new_targets.py).', 'credits': credits, 'gaps': gaps, 'texts': tx}}
    if cls == 'read': p['outcome']['gaps'] = []
    wr(f'targets/{t}/profile.json', json.dumps(p, ensure_ascii=False, indent=1) + '\n')
    wr(f'targets/{t}/NOTES.md', f'# {title}\n\nStatus: no write-up\n\n{notes_body.strip()}\n\n## Messages\n\n{len(docs)} message(s): ' + ', '.join(f'{v} {k}' for k, v in c.items()) + f'. {S:,} of {N:,} words stand ({100 * S / N:.1f}%).\n\n| Record | Message | Words | State | Remark |\n|---|---|---|---|---|\n' + '\n'.join(tab) + '\n\n## Remaining gaps\n\n' + '\n'.join(f"- {g['item']} ({g['blocker']}): {g['detail']}" for g in p['outcome']['gaps']) + ('' if p['outcome']['gaps'] else 'None in the text.') + '\n')
    print(t, len(docs), dict(c), S, N, round(S / N, 3))
WHYNO = 'Why no write-up: these messages were read first on The WWI Cipher Repository (ww1ciphers.com), and this folder holds a copy made at George Lasry\'s request of 31 December 2026 (`research/ww1ciphers_lasry_2026-12-31`). By the Perwich 1670 precedent there is no page. The outcome method is "read from existing decipherment". The authority for each text is its ww1ciphers.com page.'
def slater_text(i):
    t = running(R[i]['record']).replace('*', '')
    for x in SL[i]['holes']:            # one bracket per failed code word, at the first place not yet bracketed
        p = x.split(' = ')[1]
        if re.search('[A-Za-z]{2}', p): t = re.sub(r"(?<![\w\[])(" + re.escape(p) + r")(?![\w\]])", r'[\1]', t, count=1, flags=re.I)
    return t
if __name__ == '__main__':
    k = load('kodst1920'); h = load('hill1893'); L = lambda role, note, src, cov=None: {'who': 'lasry', 'role': role, 'date': '2026-12', 'source': src, 'note': note, **({'covers': cov} if cov else {})}
    sysk = {x: y for x, y in k['system'].items() if x not in ('notes', 'nomenclator')}; sysk['nomenclator'] = {'present': True, 'kinds': ['syllables', 'word parts', 'common words', 'titles']}; sysk['sibling_key'] = 'The partial table of targets/kodst1920 (key.tsv).'
    build('kodst1920c', 'Kod St I telegrams of the Polish General Staff, 1920: the messages read on ww1ciphers.com that kodst1920 and kodst1920b do not hold',
          [(i, x['text'], x['words'], x['holes'], i in BROKEN, f'Another copy or version of catalogue {COPIES[i]}.' if i in COPIES else '') for i, x in KN.items()], 'Polish', 'Poland', sysk,
          [L('solution', 'Read these telegrams on The WWI Cipher Repository; each record carries its credit line.', W + R['R262']['ww1'][0]),
           {'who': 'vandergalien', 'role': 'key or decipherment used', 'source': 'targets/kodst1920, targets/kodst1920b', 'note': 'Code table of Kod St I, as the credit lines state.'}, {'who': 'agp1p7', 'role': 'key or decipherment used', 'source': 'targets/kodst1920b', 'note': 'Code table of Kod St I (Feng-Yi Wang), as the credit lines state.'},
           {'who': 'bourdeau', 'role': 'key or decipherment used', 'source': 'targets/kodst1920', 'note': 'Digit keys published in the codebook audit of 13 December 2026, as the credit lines state.'}],
          'George Lasry read these telegrams on ww1ciphers.com with the published Kod St I table and digit keys. The words here are his; a word stands without brackets only when our own key table, or the same value at the same code number in two or more telegrams, gives every unit of it.',
          WHYNO + '\n\n## Check\n\nGeorge Lasry\'s group tables give the code number of each group. Each value was compared with `targets/kodst1920/key.tsv` (`research/ww1ciphers_lasry_2026-12-31/kod_match.py`): a unit is confirmed when our table has the same value, or when the same value stands at the same code number in two or more different telegrams of the list. A word with an unconfirmed unit is in square brackets and counts as a hole. So the shares below are lower than his own counts. The transcriptions were not compared with the scans.\n\nThese messages are not counted in `kodst1920` or `kodst1920b`.',
          'ww1ciphers.com, December 2026 (links in documents[].transcription.source)', ['published reading', 'sibling key'],
          [{'item': 'bracketed words', 'blocker': 'no-key-material', 'detail': 'Values that occur once, or that our table does not hold; no copy of Kod St I is known.'}, {'item': 'transcriptions', 'blocker': 'workable', 'detail': 'Not compared with the CAW-WBH scans.'}],
          'Unit by unit comparison of his values with targets/kodst1920/key.tsv and with each other (kod_match.py, kod_new.py); unconfirmed words bracketed.')
    syss = {x: y for x, y in h['system'].items() if x not in ('notes',)}; syss['summary'] = "Robert Slater's Telegraphic Code: a numbered vocabulary of 25 000 English words (00001-25000), used word for word with a private key number added to (once deducted from) the number of each word, modulo 25000; key numbers 200, 275, 105, 310, 99, 441, 1110, 150, 110, 401, 65, 223 and 61 in these cables, and several numbers used in turn in three cables of 1920-1921. Clear words mixed with code words."
    syss['sibling_key'] = 'The index of targets/hill1893 (slater1890_index.json, slater1890_patch.json).'
    build('slatercanada1900', "Canadian government cables in Slater's Telegraphic Code, 1900-1921 (Laurier, Sifton, Borden, Meighen and King papers)",
          [(i, slater_text(i), x['words'], x['words'] - x['sure'], False, 'Key number ' + ', '.join(map(str, x['keys'])) + (' deducted.' if x['deducted'] else ' added.')) for i, x in SL.items()], 'English', 'Canada', syss,
          [L('solution', 'Read these cables on The WWI Cipher Repository; found the key number of each.', W + R['R229']['ww1'][0]),
           {'who': 'bourdeau', 'role': 'key or decipherment used', 'source': 'targets/hill1893', 'note': 'Index of Slater\'s code, as the credit lines state.'}, {'who': 'dudout', 'role': 'key or decipherment used', 'source': 'targets/hill1893', 'note': 'Corrections to the index (Brice Dudout), as the credit lines state.'}, {'who': 'vandergalien', 'role': 'key or decipherment used', 'source': 'targets/hill1893', 'note': 'Corrections to the index (Craig Vander Galien), as the credit lines state.'}],
          'George Lasry read these cables on ww1ciphers.com with the Slater index of targets/hill1893 and a key number he found for each. The texts are his; the index and his key numbers were applied again here to every code word.',
          WHYNO + "\n\nHis list asks for these cables as documents of `targets/hill1893`. They are kept apart here because hill1893 is a finished reading of the Hill cables with its own page and counts; it points to this folder.\n\n## Check\n\n`research/ww1ciphers_lasry_2026-12-31/slater_share.py` takes the number of each code word in the hill1893 index, removes George Lasry's key number, and looks for his plain word at that number (one place either way). An inflected form takes the number of its entry. A code word that fails, is not in the index, or has no plain word counts as a hole. Clear words are not counted. In every cable with one key number the commonest difference between code and plain numbers is exactly his key number (`slater_check.py`). Most holes are gaps of our index, not doubtful readings. The transcriptions were not compared with the scans.",
          'ww1ciphers.com, December 2026 (links in documents[].transcription.source)', ['published reading', 'published key'],
          [{'item': 'code words not confirmed', 'blocker': 'workable', 'detail': 'Words the hill1893 index lacks or numbers differently; a complete copy of the code would settle them.'}, {'item': 'private words (Zandrack, Zornwhig and others)', 'blocker': 'no-key-material', 'detail': 'Code words with no entry in Slater; probably private additions for names.'}, {'item': 'transcriptions', 'blocker': 'workable', 'detail': 'Not compared with the scans.'}],
          'His key numbers applied to every code word with the hill1893 index (slater_check.py, slater_share.py).')
    def ws(i): x = words(running(R[i]['record'])); return len(x), sum(not s for _, s in x)
    g = lambda i, b=False, note='': (i, running(R[i]['record']).replace('*', ''), *ws(i), b, note)
    build('code04455radio1921', 'German Foreign Office radiograms in Code 04455 between Berlin and Moscow, May and July 1921', [g('R516'), g('R517', True)], 'German', 'Germany',
          {'types': ['code', 'superencipherment'], 'summary': 'Five-figure groups after the indicator 04455. The records give a second number for each group, its place in the code (https://www.ww1ciphers.com/code/04455), and a value for most of them. The heading is in the numbering and dating code of the Fünfbuchstabenheft.', 'symbol_kind': 'digits', 'digit_groups': {'width': '5', 'separation': 'spaces'}, 'diacritics': {'used': False}, 'homophones': {'used': 'unknown'} if False else {'used': False}, 'nomenclator': {'present': True, 'kinds': ['syllables', 'common words', 'names']}, 'nulls': {'present': False}, 'key_order': 'random', 'word_division': 'none'},
          [L('solution', 'Read both radiograms on The WWI Cipher Repository.', W + R['R516']['ww1'][0])],
          'George Lasry read both radiograms on ww1ciphers.com. We hold no copy of Code 04455, so nothing was recomputed; the brackets are his.',
          WHYNO + '\n\nThese are two of the German radiograms of catalogue entry 669. The rest of that entry is not covered here.\n\n## Check\n\nNone. We hold no copy of Code 04455. The share counts the words he gives without brackets.',
          'ww1ciphers.com, December 2026 (m/9527, m/9711)', ['published reading'], [{'item': 'bracketed places', 'blocker': 'no-key-material', 'detail': 'Groups without a value in the published code table.'}], 'No check possible: no copy of the code held here.')
    build('skm1916', 'Wireless message of a German torpedo boat in the Signalbuch der Kaiserlichen Marine, 5 November 1916', [('R370', running(R['R370']['record']).replace('*', ''), 18, 0, False, 'The words are those of the war diary.')], 'German', 'Germany',
          {'types': ['code'], 'summary': 'Three-letter groups (Latin and Greek letters) of the Signalbuch der Kaiserlichen Marine under the key γα; the meanings stand for whole signal phrases, numbers and compass courses.', 'symbol_kind': 'letters', 'diacritics': {'used': False}, 'homophones': {'used': False}, 'nomenclator': {'present': True, 'kinds': ['phrases', 'common words']}, 'nulls': {'present': False}, 'key_order': 'random', 'word_division': 'none'},
          [{'who': 'contemporary', 'role': 'prior solution', 'date': '1916', 'source': 'NARA, RG 242, T1022, roll 411, frame 0673', 'note': 'Clear text in the war diary of the II. Führer der Torpedobootsstreitkräfte.'}, {'who': 'bourdeau', 'role': 'identification', 'date': '2026-12-22', 'source': W + '8264', 'note': 'Paired the message with the diary entry, as the ww1ciphers credit line states.'}, L('solution', 'Groups set against the clear text on The WWI Cipher Repository.', W + '8264')],
          'The clear text stands in the war diary of the time; the groups were set against it on ww1ciphers.com. The signal book was not used here.',
          WHYNO + '\n\n## Check\n\nThe text is the clear entry in the war diary, as the record prints it. We did not open the two images. The pairing rests on the two addressees and on groups that recur in other position reports of the log (notes of the record); the log gives the message number 1832, the diary 1845. The last group, a signature, has no value.',
          'War diary of 1916 and ww1ciphers.com m/8264', ['published reading'], [], 'Not replayed: the signal book is not held here.')
