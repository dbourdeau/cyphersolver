"""Write profile.json. Usage: python3 -I -B profil.py TARGETDIR"""
import csv, glob, json, os, sys
T = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from copies import bare
from seq import pages, null
key = {r[0]: r[2] for r in list(csv.reader(open(f'{T}/key.tsv', encoding='utf-8'), delimiter='\t'))[1:]}
G = [('wien215', 'Gesandtschaft Wien 215, images 067-068, 154-160', 'August-October 1733', 1733, 'nouvelles', '215', 'drafts', 469, 211,
      'Talk that the Emperor will attack the Elector; a man called 1512 on a division of the States of the Emperor after his death, on the agent Hart, dangerous and paid by others, and on an alliance between France and another power.'),
     ('wien226', 'Gesandtschaft Wien 226, images 004, 006-011, 024-026, 029, 031, 034', 'January-February 1734', 1734, 'nouvelles', '226', 'drafts', 496, 270,
      'The Princess of Brunswick repeats the talk that Törring draws a French pension that came as a dowry; the Elector is said to do himself wrong by his mistresses; Hart cannot always be trusted.'),
     ('wien227', 'Gesandtschaft Wien 227, images 009-011, 013, 033, 050, 062, 070, 085, 086, 094, 095', 'May-July 1734', 1734, 'nouvelles', '227', 'drafts', 381, 231,
      'An interview Törring is thought to have had, its day and place known in Vienna; letters of the Emperor and other papers procured through Hart.'),
     ('wien227-control', 'Gesandtschaft Wien 227, images 096-099, 107, 116, 118, 123, 124', 'July 1734', 1734, 'inedites-A', '227', 'control-pages', 291, 135,
      'A letter to the Emperor of which a copy is hoped for; whether ministers should be told; an affair to be kept secret. Pages that never served the key.')]
docs, texts, alln = [], [], set()
for i, sm, date, y, d, v, rd, w, sure, s in G:
    pg = {p: l for p, l in pages(f'{T}/copies/{d}').items() if p.startswith(v)}
    n = [bare(x) for l in pg.values() for a, x in l if a == 'C']
    alln |= set(n)
    with open(f'{T}/transcription/numbers-{i}.txt', 'w', encoding='utf-8') as f:
        f.write('# The numbers of all pages of this group in order, without strokes and clear text\n' + ''.join(f'# {p}\n' + ' '.join(bare(x) for a, x in l if a == 'C') + '\n' for p, l in pg.items() if any(a == 'C' for a, _ in l)))
    ids = sorted({p[:7] for p, l in pg.items() if any(a == 'C' and not null(bare(x)) for a, x in l)})
    docs.append({'id': i, 'read': 'read in part', 'shelfmark': 'BayHStA, ' + sm, 'date': date, 'year': y, 'country': 'Bavaria',
                 'route': 'Franz Hannibal von Mörmann, Vienna -> Count Törring, Munich', 'places': {'from': 'Vienna', 'to': 'Munich'}, 'language': 'French',
                 'cleartext_in_document': 'interspersed', 'plaintext': {'location': ['interlinear' if v != '227' else 'none'], 'partial': True},
                 'length': {'tokens': len(n), 'distinct': len(set(n)), 'unit': 'code groups', 'measured': True, 'file': f'transcription/numbers-{i}.txt'},
                 'transcription': {'by': 'llm from images', 'source': 'BayHStA images, CC0, 2000 pixels wide; not in this repository', 'image_quality': 'good',
                                   'notes': 'Two copies by agents without the key; same figures everywhere.' if 'control' in i else 'Copied again by agents without the key; the copies of October and November 2026 misread the open 8.'}})
    texts.append({'doc': i, 'transcription': [f'transcription/wien{x}.txt' for x in ids], 'decryption': [f'decryption/wien{x}.txt' for x in ids], 'language': 'fr', 'state': 'read in part',
                  'reading': f'reading/{rd}.md', 'translation': 'reading/drafts_en.md', 'summary': s, 'cipher_markup': '**', 'cipher_words': w, 'holes': w - sure, 'read_share': int(sure / w * 1000) / 1000,
                  'note': 'Every word that needs a value found from the sense, is weak or is open counts as a hole. The English version is condensed. reading_review is left to the reviewer.'})
    print(i, len(n), len(set(n)), len(ids))
W, S = sum(g[7] for g in G), sum(g[8] for g in G)
unread = sum(1 for x in alln if not null(x) and x not in key)
p = {'schema_version': 1, 'target': 'moermann1733',
     'title': 'Bavarian drafts from Vienna, August 1733 to July 1734 (BayHStA Gesandtschaft Wien 215, 226, 227): the large French code of the envoy Mörmann, copied again and read in part',
     'documents': docs,
     'system': {'types': ['code', 'nomenclator'], 'summary': 'A one-part French code with numbers up to about 4,300: letters, syllables and words in alphabetical blocks, names with a letter before the number; strokes under a figure drop letters at the start or the end of the word.',
                'symbol_kind': 'digits and letters', 'digit_groups': {'width': 'variable', 'separation': 'dots'}, 'distinct_symbols': len(alln), 'diacritics': {'used': True}, 'homophones': {'used': True},
                'nomenclator': {'present': True, 'entries': len(key), 'kinds': ['syllables', 'common words', 'names'], 'unread_groups': unread},
                'nulls': {'present': True}, 'key_order': 'partly alphabetical', 'word_division': 'none',
                'notes': 'entries counts the lines of key.tsv, among them the forms with strokes and numbers seen only in Wien 245 to 253. Numbers of the second code are counted among the numbers without a value.'},
     'conditions': {'prior_solution': {'exists': 'partial', 'where': 'Some words are written above the numbers at the time on Wien 215 and 226. The letters as received in Munich were not seen.', 'found': 'before attempt', 'used': True},
                    'inputs': ['images', 'sibling key', 'known plaintext'], 'attack': 'sibling key',
                    'human_role': 'Brice Dudout chose the archive and set the rules. No person has checked the copies against the images.',
                    'tools': ['tools/compter.py', 'tools/compter_new.py', 'tools/epreuve4.py'],
                    'models': ['claude-opus-5-6'], 'sessions': 1, 'first_date': '2026-12-26', 'last_date': '2026-12-26'},
     'solution': [
         {'date': '2026-12-26', 'kind': 'transcription', 'what': 'All pages copied again without the key. The older copies gave the open form of the figure 8 as 00, 0 or 01; words written above the numbers at the time settle it. Of 2,027 numbers 315 differ only by that.', 'result': 'worked'},
         {'date': '2026-12-26', 'kind': 'sibling key', 'technique': ['key matching'], 'what': 'The key of moermann1735 (285 entries) on the new copies: 709 of 1,346 words sure, against 568 with the old copies and the key of 3 December. These drafts built that key, so this is no independent control.', 'result': 'worked'},
         {'date': '2026-12-26', 'kind': 'reading', 'technique': ['contextual inference', 'key-structure hypothesis'], 'what': '187 numbers added from the sense and the alphabetical order; 712 words sure, 405 probable, 45 weak, 184 open.', 'result': 'partial'},
         {'date': '2026-12-26', 'kind': 'control', 'technique': ['language-model scoring', 'statistical test'], 'what': 'Key frozen, then tried once on nine openings that never served it (Wien 227, images 096 to 124): rank 1 of 2,001 for the whole key of moermann1735 (z 9.2), for its added values alone (z 7.0) and for the values added here alone (35 places, z 6.4).', 'result': 'worked'}],
     'outcome': {'class': 'read in part', 'fraction_read': int(S / W * 1000) / 1000, 'fraction_read_unit': 'words', 'fraction_read_method': 'measured',
                 'fraction_read_source': f'outcome.texts, cipher words, strict: {S}/{W}; probable, weak and open words are holes. With the probable ones 1316/1637 = 0.803.',
                 'key': 'partial', 'method': 'read with known key', 'method_basis': 'Key built by the same contributor on these drafts and extended on Wien 245, 246 and 253; corrected and extended here.', 'first_break': False,
                 'key_evidence': 'On nine openings that never served the key: -1.876 per letter, best of 2,000 shuffled keys -2.244.',
                 'contribution': ['transcription', 'key extended or corrected'], 'verification': ['contemporary decipherment', 'matched control'], 'provenance': 'contributed',
                 'credits': [{'who': 'dudout', 'role': 'new cipher with solution', 'date': '2026-12-26', 'note': 'volumes found and brought in; copies, tests and reading by Claude agents run by Brice Dudout; the earlier key began with an independent reading by Fable (Anthropic API)'}],
                 'gaps': [{'item': 'persons and powers', 'blocker': 'workable', 'detail': 'most names with a letter before the number, and 372, 1512, 1536, 3026; pages with words above the numbers may name them'},
                          {'item': 'disagreements between the old and the new copies', 'blocker': 'workable', 'detail': '46 numbers differ by a figure other than the 8; only some were seen again on the image'},
                          {'item': 'other pages of the three volumes', 'blocker': 'workable', 'detail': 'not read here'},
                          {'item': 'letters as received in Munich', 'blocker': 'needs-physical-access', 'detail': 'not seen; may carry a decipherment'}],
                 'texts': texts, 'key_file': 'key.tsv'}}
with open(f'{T}/profile.json', 'w', encoding='utf-8') as f:
    f.write(json.dumps(p, ensure_ascii=False, indent=1) + '\n')
print(S, W, 'unread', unread)
