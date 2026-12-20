import json
BY = 'claude, Riksarkivet deep paging 20 Dec 2026'
W_SHELF = 'Riksarkivet, Diplomatica Maroccana, SE/RA/2112/II/I (Konsuln Peter Christian Wulff i Salé, 1764-1775), series R0003632'
C_SHELF = 'Riksarkivet, Diplomatica Hollandica, SE/RA/2109/I/5/7 (Ludwig Camerarius, Brev till Kungl. Maj:t 1626-1628, 1630), series R0003234'
def links(man, imgs):
    return [{'href': f'https://sok.riksarkivet.se/bildvisning/{man}_{i:05d}', 'label': f'image {i}'} for i in imgs] + \
           [{'href': f'https://lbiiif.riksarkivet.se/arkis!{man}/manifest', 'label': 'IIIF manifest'}]
w_searches = [
 {'query': 'Peter Christian Wulff Swedish consul Salé 1764 cipher despatches Morocco',
  'result': 'The web search returned only general studies of Danish and Swedish consuls in Morocco and no page naming Wulff, a cipher or a decipherment of his despatches.'},
 {'query': 'Riksarkivet Diplomatica Maroccana Wulff chiffer dechiffrering konsul Salé',
  'result': 'Only a Lund conference record on the Riksarkivet consular archives for Algiers and an article on the later consul Wyk at Tangier came back; nothing on Wulff or on ciphers in the Salé letters.'},
 {'query': 'Tomokiyo Lasry Swedish consular cipher 18th century Morocco Salé digit string',
  'result': 'The search found Lasry\'s papers on other ciphers (d\'Avaux 1684) and background on Swedish Moroccan relations, but no Tomokiyo or Lasry page on a Swedish consular cipher from Morocco.'}]
c_searches = [
 {'query': 'Ludwig Camerarius January 1627 letter cipher Riksarkivet Hollandica Skytte Camerarius code numbers decipher',
  'result': 'No record of the January 1627 letter was found online; the hits were biographies of Camerarius and a Tartu paper on a 1637 Swedish cipher that names the Camerarius key (Staalhane 1934) only as a comparable key.'},
 {'query': 'DECODE cryptiana Camerarius 1627 Gustav Adolf Hague nomenclator Waldispuehl Camerarius key',
  'result': 'The search confirmed that the Camerarius key is cited as a Swedish Thirty Years War key and that DECODE has key records, but found no decipherment of the 1627-28 letters from The Hague.'},
 {'query': 'known.py R0003234 Camerarius Skytte (repository ledgers)',
  'result': 'The ledgers return catalogue 2313 for this volume and targets/camerarius1630 and camerarius1621, whose notes record the glossed originals and the casimir1629-key test of the 6/16 January 1627 letter.'}]
def block(kind_where, extent, cipher, searches, prior, keyc, keyvol, keyheld, dup, verdict):
    return {'date': '2026-12-20', 'by': BY,
            'seen': {'kind': 'scan', 'where': kind_where, 'extent': extent, 'cipher': cipher},
            'prior_art': prior, 'searches': searches, 'key_check': keyc, 'key_in_volume': keyvol, 'key_held': keyheld,
            'duplicates': dup, 'verdict': verdict}
w_prior = lambda what: {
 'decode': 'known.py on R0003632, Wulff and Maroccana finds only leads 2314 and 2366 and the notes of targets/wulf1765; the harvested DECODE dump holds no Wulff, Salé or Morocco record. ' + what,
 'tomokiyo': 'The Tomokiyo cryptiana index (fetched 6 Nov 2026 and reread via the search of 20 Dec 2026) has no Swedish or Moroccan consular page.',
 'lasry': 'No Lasry paper on Swedish consular codes of the 1760s was found; the 20 Dec 2026 search returned only his d\'Avaux and other papers.',
 'edition': 'No edition of Wulff\'s despatches is known; the Swedish studies of the Barbary consuls (Kaukonen, Frykseen) stop before or beside him.',
 'literature': 'The 20 Dec 2026 searches found nothing on a Wulff cipher; the only study of the code is the contributor report by Viktor Kvant (issue 1559, 9 Dec 2026) recorded in targets/wulf1765/NOTES.md.'}
w_key = 'targets/wulf1765 holds Viktor Kvant\'s 3-digit code (320 values rebuilt from the glossed Wenstrom pages and Wulff 14, scored 0.78 against Wenstrom 19). It has not been tested on this letter as far as the notes show; the notes mark the target in progress.'
rows = []
def wrow(date, title, imgs, note, extent, cipher):
    return {'year': 1765, 'date': date, 'title': title,
     'correspondents': 'Peter Christian Wulff (Swedish consul at Salé) -> the Kanslipresident and Kanslikollegium, Stockholm',
     'place': 'Salé, Morocco', 'language': 'Swedish (3-digit code written as unbroken digit strings)', 'region': 'Other',
     'shelfmark': W_SHELF, 'folio_note': note, 'cls': 'C', 'importance': 3, 'solvability': 4, 'difficulty': 3,
     'status': 'Paged in full 20 Dec 2026 (all 167 images at 450 px): cipher occurs only on images 11-24. Lead 2314 covers 11-24 as one lead; this row is the single letter.',
     'why': 'One dated consular despatch with a long digit string and its own clear surroundings, in a code another contributor has rebuilt for the same consul.',
     'verify': 'Apply the wulf1765 code to the digit strings and score the result against the clear text round them.',
     'links': links('R0003632', imgs), 'source': 'Riksarkivet deep paging 20 Dec 2026',
     'vetting': block('Riksarkivet IIIF series R0003632, Referer route, 20 Dec 2026: all 167 images at 450 px; ' + str(imgs) + ' at 1800 px',
        extent, cipher, w_searches, w_prior(''), w_key, 'No key or decipherment is filed in the volume; the clear copy of the 1764 letter sits on images 7-10 but not for this letter.', w_key,
        'known.py on the shelfmark, R0003632, Wulff; lead 2314 covers images 11-24 as one lead (closed partly read) and targets/wulf1765 works on them; this row is one letter of that set, the images listed here.', 'open')}
rows.append(wrow('15 June 1765 (received 28 Aug)', 'Consul Wulff, Salé, letter of 15 June 1765: unbroken digit strings', [13, 14, 15],
  'Letter from 13R (received `ank. d. 28 aug`) to 15L, signed Salé 15 June 1765; digit rows at the foot of 13R and on 14.',
  'Images 13R-15L: digit rows at the foot of 13R and a digit block on 14 (lines not counted).',
  'Swedish prose with runs of digits and no separators; nothing written above, below or beside them at the size viewed (450 px sheets; image 14 looked at 700 px in the Nov sweep).'))
rows.append(wrow('20 July 1765', 'Consul Wulff, Salé, letter of 20 July 1765: digit strings for sums of money and names', [17, 18, 19, 20],
  'Letter on images 17-20, signed Salé 20 July 1765; two long digit lines on 17 left (`447116237426...`, `456656320...`) inside a sentence on the Spanish piastre payments; more on 18.',
  'Images 17-18: two long digit lines on 17L at 1800 px (not counted), further digit lines on 18 (seen at 450 px only).',
  'Swedish prose with digit strings run together (no dots or commas); on 17 nothing is written above or between the digits at 1800 px.'))
rows.append(wrow('23 August 1765', 'Consul Wulff, Salé, letter of 23 Aug 1765: three digit lines on the first page', [22, 23, 24],
  'Letter on images 21-24, signed Salé 23 Aug 1765; three digit lines at the top of 22 (`16258069815732865666033343...`) and more on 24.',
  'Images 22 (three long digit lines, not counted) and 24 (digit lines mid-page).',
  'Swedish prose with run-together digits; on 22 at 1800 px no decipherment above, below or beside the lines.'))
# Camerarius
def crow(date, title, imgs, note, extent, cipher, verdict, dup, keyc, closed):
    return {'year': 1627 if '1627' in date else 1628, 'date': date, 'title': title,
     'correspondents': 'Ludwig Camerarius (Swedish resident at The Hague) -> a Swedish correspondent addressed as amice singularis (Johan Skytte or the Chancellor)',
     'place': 'The Hague', 'language': 'Latin with two-digit letter code and 3-4 digit nomenclator groups', 'region': 'Low Countries',
     'shelfmark': C_SHELF, 'folio_note': note, 'cls': 'A', 'importance': 3, 'solvability': 3, 'difficulty': 3,
     'status': closed, 'why': 'A dated letter of the volume that has a bare copy and a glossed original in it.', 'verify': 'See targets/camerarius1630/NOTES.md.',
     'links': links('R0003234', imgs), 'source': 'Riksarkivet deep paging 20 Dec 2026',
     'vetting': block('Riksarkivet IIIF series R0003234, Referer route, 20 Dec 2026: images 1-192 at 450 px; ' + str(imgs) + ' at 1500-2400 px',
        extent, cipher, c_searches,
        {'decode': 'known.py on R0003234, Camerarius and Skytte returns catalogue 2313 and targets/camerarius1630 and camerarius1621; no separate DECODE record.',
         'tomokiyo': 'The Tomokiyo cryptiana index has no page on Camerarius or on Gustav Adolf\'s agents (checked 6 Nov 2026).',
         'lasry': 'The Tartu paper on Heusner 1637 cites the Camerarius key (Staalhane 1934) as a comparable key only; no Lasry reading of these letters.',
         'edition': 'No edition of Camerarius\'s 1626-30 letters to Stockholm is known; AOSB and Arkiv till upplysning print none.',
         'literature': 'Schubert, Ludwig Camerarius (1955) is a biography; Dudout\'s report of 2 Dec 2026 (pull request 549) tests the casimir1629 table on the 6/16 January 1627 letter.'},
        keyc, 'The volume holds the glossed original of each letter listed here; the 1627 pages also carry short summaries of the letters (images 157-158).', keyc, dup, verdict)}
rows.append(crow('6/16 January 1627', 'Camerarius, The Hague, 6/16 Jan 1627: bare copy (60-64) and glossed original (65-71)', [60, 64, 66, 71],
  'Images 60-64 a bare copy; 65-71 the glossed original, signed 6/16 January 1627, with about ten interlinear glosses visible on 71 (nullus, Wallensteinius, per literas, nihil ...).',
  'Twelve images of dot-separated two-digit groups (values 6-103) mixed with clear Latin and clear names (Sicilia, Albertus, Achillis, Hilaris, Seianus).',
  'Bare on 60-64 at 2000 px; glossed originals on 65-71 (71 seen at 1500 px, 60 and 64 at 2000-2400 px).', 'read',
  'Catalogue 2313 is the same volume (the 1630 letters); the 6/16 January 1627 letter is recorded in targets/camerarius1630/NOTES.md (Dudout, casimir1629 table, 0.900 of 271 gloss letters).',
  'The casimir1629 two-digit table (Dudout, per targets/camerarius1630/NOTES.md); not rerun here.',
  'Read, not open: the glossed original is in the volume and an outside key reads the bare copy (contributor report, not checked here).'))
rows.append(crow('March-April 1628 (date not read)', 'Camerarius, The Hague, 1628 letter on images 175-179: bare copy against glossed original', [175, 178, 187],
  'A bare two-digit/nomenclator text on 175 whose groups recur in the glossed text of 178 (line 3335.1424.683.48.30... and 3990.26.38.51.18.53.82.60.32.11 seen on both at 2400 px); 187 also bare, not matched.',
  'Images 175 and 187: several full lines of code groups each.',
  'Bare on 175 and 187 at 2400 px; interlinear glosses of single words on 178 and 179 only.', 'partly_read',
  'Not in catalogue 2313 (images 426-460 of 1630); no row for 175-187 found in leads.json or catalogue.json.',
  'Camerarius code of the glossed 1627-28 letters: the glosses on 178-179 give some values; no table built here.',
  'Partly read: duplicate text of a glossed letter (one line matched on 175 and 178; the rest of the letter not compared). Image 187 is bare and has no match found.'))
json.dump(rows, open('candidates.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(rows), [r['vetting']['verdict'] for r in rows])
