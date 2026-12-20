"""Rows of the 19 Dec 2026 Riksarkivet 'Skrivelser till konungen' sweep -> candidates.json (python build_candidates.py)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
REC = {'32': 'https://sok.riksarkivet.se/arkiv/VypQHaJDweZJW8018W43t3', '29': 'https://sok.riksarkivet.se/arkiv/VDcqZ8cRrH6d0G02H087k3'}
def view(man, i): return {'label': f'{man} image {i}', 'href': f'https://sok.riksarkivet.se/bildvisning/{man}_{i:05d}'}
SPENS_PRIOR = ('No published reading found (checked 19 Dec 2026): known.py "Spens", "Jakob Spens", "James Spens", "1133.07" (no row for this volume); '
               'DECODE keyword search "Spens" (0 records, weak); Cryptiana snapshot unsolved.htm (no Spens entry); web searches on Spens + cipher + '
               'Gustavus Adolphus 1626 (Lasry/HistoCrypt: only the Heusner 1637 paper of Waldispuhl and Kopal, unrelated). '
               'NOT opened: A. Jonsson (ed.), Letters from Sir James Spens and Jan Rutgers (AOSB II:13, Stockholm 2007: Spens to Oxenstierna, '
               'may print or describe the same cipher); A. Duncan, The Diplomatic Correspondence of Sir James Spens of Wormiston '
               '(typescript, Uppsala UB E 379 d:1: English translations of his correspondence, may include these letters). '
               'The Oxenstierna letter database on sok.riksarkivet.se answered with a "verify you are human" page and was left alone.')
SIB = ('Sibling with a full decipherment: 1133.07/~/29 (R0002224) images 85-88, the French "Resolution donnee en Gallia a Mr Bellin" (1625), written out once '
       'as cipher (images 87 right-88) and once as plain text with the cipher numbers over every word (images 85 right-87 left). It is the same system: '
       'there 20,32,33,57,25,66 = Bellin, 22,36,60,34,32,38 = offres, 61,25,33,33,73,22,18 = million, 730 = Resolution, 738 = Roy de France, 745 = Roy de Suede; '
       'with those values Spens\'s "In 17,22,34,28,46,18,25,49 gratiam literas commendatorias" (20 Sep 1626) gives g,o,r,d,?,n,i,? (Gordonii), and Rusdorf\'s '
       '37,16,34,25,40,17,32 gives mariage, 36,25,16,19 fiat (the marquis d\'Effiat). Only these words were tried; nothing was deciphered in this sweep.')
SPENS_STATUS = ('Seen at 2000 px: Latin letter in Spens\'s secretary hand with the secret words replaced by comma-separated numbers: two-digit '
                'numbers 16-89 in runs (letters, homophonic by the look of it) and single three-digit numbers 114-940 (names and words: 193, 293, 840, '
                '772, 442, 520 recur, some with Latin case endings written above, e.g. 840um, 305aus). No decipherment between the lines, in the margin '
                'or on the neighbouring leaves. A later archival note in the margin says the original is also in the collection Anglica '
                '("Finnes i orig. afven i saml. Anglica"); that Anglica volume is not among the digitised ones. Not on DECODE by keyword search. ' + SIB)
SPENS_VERIFY = ('Build the table from the Bellin resolution (R0002224 images 85-88: every word of the plain copy has its numbers over it) and run it over this letter; the three-digit codes not in the resolution (193, 293, 840, 772, 442, 520 ...) have to come from context or from a printed key. '
                'Open AOSB II:13 (Jonsson 2007) for Spens\'s letters to Oxenstierna of Aug-Oct 1626 and its introduction (cipher, key); open Duncan\'s '
                'typescript (Uppsala UB E 379 d:1) at these dates; check the Anglica original for an interlinear decipherment; look for a Spens key '
                'among the Riksarkivet Chifferklaver on DECODE.')
def spens(date, year_day, folio, imgs, extent, extra=''):
    return {
        'year': 1626, 'date': date,
        'title': f'James (Jakob) Spens → Gustav II Adolf, London, {year_day}: Latin despatch with number-cipher passages',
        'correspondents': 'Sir James Spens (Jacobus Spensius), Swedish ambassador in London → Gustav II Adolf of Sweden',
        'place': 'London', 'language': 'Latin', 'region': 'Scandinavia', 'period': '1611-1650',
        'shelfmark': f'Riksarkivet (Stockholm), Skrivelser till konungen, Gustav II Adolfs tid, SE/RA/1133/1133.07/~/32 (So-Sy), image series R0002227, {folio}',
        'folio_note': extent,
        'cls': 'A',
        'status': SPENS_STATUS + extra,
        'why': 'Spens reports from the court of Charles I in autumn 1626 on English money and troops for the common cause, Denmark after Lutter, the French embassy and Bethlen Gabor\'s envoy; the enciphered words are the names and the judgements.',
        'importance': 4, 'solvability': 5, 'difficulty': 2,
        'score_note': 'Scored from the page images during the 19 Dec 2026 Riksarkivet Skrivelser till konungen sweep (research/sweep_2026-12-19_riksarkivet_skrivelser/); viewed at 2000 px',
        'verify': SPENS_VERIFY,
        'links': [view('R0002227', i) for i in imgs] + [{'label': 'NAD record 1133.07/32', 'href': REC['32']}],
        'seen': 'image', 'source': 'Riksarkivet Skrivelser till konungen sweep',
        'prior_art': SPENS_PRIOR,
        'needs_archive_scan': 'no',
        'access_note': 'Images free on sok.riksarkivet.se (bildvisning) and lbiiif.riksarkivet.se (IIIF, Referer https://sok.riksarkivet.se/), no login',
    }
rows = [
    spens('10 Sep 1626 (O.S.)', '10 September 1626', 'images 54 (right page, fol. 2) and 55 (left page)', [54, 55],
          'Two pages, about 47 lines in all, roughly half of every line in cipher (about 450 numbers); signed Jacobus Spensius, "Lond: 10 Sept A° 1626".'),
    spens('20 Sep 1626 (O.S.)', '20 September 1626', 'images 56 (right page, fol. 4) to 58; second copy on image 57 (right page, fol. 5)', [56, 57],
          'One page of 34 lines with about 12 cipher runs (about 130 numbers), then a clear page; a second copy of the same letter in the same hand follows (fol. 5), also bare, which gives a check on the numbers.',
          ' Two witnesses of the same letter, both bare.'),
    spens('2 Oct 1626 (O.S.)', '2 October 1626', 'images 59 (right page, fol. 7) and 60 (left page)', [59, 60],
          'One page of 41 lines with cipher in about 30 of them (about 330 numbers, several groups split by a slash), then a clear page dated "Lond. 2 Octo: 1626".'),
]
rows.append({
    'year': 1625, 'date': '9/19 Apr 1625 (headed "9 April 625"; closes "Londres le 9/19 Avril", reading of the day uncertain)',
    'title': 'Johann Joachim von Rusdorf → Elizabeth of Bohemia ("Madame"), London, April 1625: French newsletter on the accession of Charles I with number-cipher passages',
    'correspondents': 'Johann Joachim von Rusdorf, Palatine councillor in London → Elizabeth Stuart, Queen of Bohemia (addressed "Madame ... V.A."); the copy filed among the letters to Gustav II Adolf',
    'place': 'London', 'language': 'French', 'region': 'Scandinavia', 'period': '1611-1650',
    'shelfmark': 'Riksarkivet (Stockholm), Skrivelser till konungen, Gustav II Adolfs tid, SE/RA/1133/1133.07/~/29 (Rostein-Ryning), image series R0002224, images 89 (right page) to 91 (left page)',
    'folio_note': 'Four pages; cipher in the last third: about 8 lines at the foot of image 90 (right page) and 12 lines at the head of image 91 (left page), some 150 numbers (two-digit runs and three-digit codes 114, 263, 316, 418, 455, 487, 517, 542, 626, 677, 825), no decipherment on the leaves.',
    'cls': 'A',
    'status': 'Seen at 2000 px: bare cipher passages in a clear French letter ("Quand au 37,16,34,25,40,17,32 le 34,22,35 pour prevenir ..."), nothing between the lines. The file (images 75-93) is a Rusdorf dossier of 1625: the cover note says the first letter (Rusdorf to Frederick of Bohemia, March 1625, images 76-84, clear) is printed in the Lettres, Memoires et Negociations de Rusdorf; whether this letter is printed there, and with the cipher resolved, was not checked. ' + SIB,
    'why': 'Rusdorf\'s view of the first weeks of Charles I: the French marriage, Effiat, the fleet and Mansfeld; the enciphered words are the names and the criticism.',
    'importance': 3, 'solvability': 5, 'difficulty': 2,
    'score_note': 'Scored from the page images during the 19 Dec 2026 Riksarkivet Skrivelser till konungen sweep (research/sweep_2026-12-19_riksarkivet_skrivelser/); viewed at 2000 px',
    'verify': 'Open E. W. Cuhn (ed.), Memoires et negociations secretes de Mr. de Rusdorf, vol. 1 (Leipzig 1789; digitised by ThULB Jena) at April 1625: if the letter is printed with the cipher words in clear it is read and the row goes. Otherwise read it with the table from the Bellin resolution in the same file (images 85-88). Compare DECODE R4333-R4337 (Rusdorff to Oxenstierna 1628, catalogue 207) and leads 3980/3991 (Rusdorf and "comma-separated" cipher in the Camerarius volumes): the resolution may be the key to those too.',
    'links': [view('R0002224', i) for i in (89, 90, 91)] + [{'label': 'NAD record 1133.07/29', 'href': REC['29']}],
    'seen': 'image', 'source': 'Riksarkivet Skrivelser till konungen sweep',
    'prior_art': 'No published reading found (checked 19 Dec 2026): known.py "Rusdor", "Bellin" (other Rusdorf items only: catalogue 207, 858; leads 2119, 3980, 3990, 3991; none in this volume); DECODE keyword "Rusdorf"/"Rusdorff" (R4333-R4337, the 1628 Oxenstierna letters, Non-decrypted; not this letter), "Bellin" (0); Cryptiana snapshot unsolved.htm (no Rusdorf entry); one web search for the Cuhn edition (catalogue records only, text not opened). NOT opened: Cuhn 1789 vol. 1; Rusdorf, Consilia et negotia politica (1725).',
    'needs_archive_scan': 'no',
    'access_note': 'Images free on sok.riksarkivet.se (bildvisning) and lbiiif.riksarkivet.se (IIIF, Referer https://sok.riksarkivet.se/), no login',
})
keys = [{
    'title': 'Worked decipherment (cipher and plain text with the numbers over each word) of the French "Resolution donnee en Gallia a Mr Bellin", 1625',
    'shelfmark': 'Riksarkivet (Stockholm), Skrivelser till konungen, SE/RA/1133/1133.07/~/29, image series R0002224, images 85 (right) to 88; cipher copy 87 (right)-88 and the head of 89 (left), plain copy with numbers 85 (right)-87 (left)',
    'what': 'Not a key table: one text of about 110 lines in both forms, which yields the table (two-digit homophones 16-86 for letters, three-digit codes 2xx-7xx for names and words, comma-separated). Not a lead itself (deciphered at the time).',
    'reads': 'The three Spens letters of Sep-Oct 1626 and the Rusdorf letter of April 1625 in candidates.json (test words fit); to be tried on DECODE R4333-R4337 (Rusdorff to Oxenstierna 1628, catalogue 207) and on the comma-separated cipher of leads 3980 and 3991 (Camerarius volumes, Munich).',
    'links': [view('R0002224', i) for i in (85, 86, 87, 88)],
    'seen': 'image (2000 px)',
}]
json.dump(keys, open(HERE + '/key_leads.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(rows, open(HERE + '/candidates.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(rows), 'rows')
