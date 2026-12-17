"""Vetting blocks for the Schmeh Encrypted Book List leads (15 Dec 2026), written into research/leads.json.

    python research/schmeh_ebl/vet.py

Then: python docs/_check_catalogue.py --promote 10779 10780 10781 10782, and --close for 10783-10786.
The checks behind each block are in research/schmeh_ebl/README.md.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
LEADS = ROOT / 'research' / 'leads.json'
DATE, BY = '2026-12-15', 'Claude session 15 Dec 2026 (Claude Opus 5.5), Schmeh EBL import'

DECODE = ('DECODE keyword search (de-crypt.org RecordsList, 15 Dec 2026) for "{t}": no record. known.py on the title, '
          'owner and shelfmark: no catalogue entry or lead.')
TOMO = 'Tomokiyo, cryptiana unsolved.htm (fetched 15 Dec 2026) grepped for "{t}": no hit.'
LASRY = 'Lasry GL.htm list (cryptiana.web.fc2.com/code/GL.htm, fetched 15 Dec 2026) grepped for "{t}": no hit.'

V = {
 10779: dict(
  t='Hampton',
  seen=dict(kind='scan',
   where='https://www.cs.sjsu.edu/faculty/stamp/Hampton/jpegFiles/p70.jpg (one of the 104 scans listed at '
         'https://www.cs.sjsu.edu/faculty/stamp/Hampton/pages.html, from the Archives of American Art microfilm), viewed 15 Dec 2026',
   extent='p70 viewed in full: a ruled page headed ST JAMES 10 with 25 lines of Hampton\'s script ending REVELATION; '
          'the notebook has about 100 distinct pages, about 29,000 tokens in Stamp and Le\'s transcription.',
   cipher='Rows of invented signs (looped and hooked forms, repeated signs such as ^^ and ||||, a recurring S-shape followed '
          'by ooo), with English only in the heading and the last word. No decipherment written on or with the page.'),
  edition='No edition. Stamp and Le published a transcription key and full transcription (SJSU), with no reading.',
  literature='Stamp and Le, "Hamptonese and Hidden Markov Models" (2005): HMM analysis, simple substitution ruled out, '
             'no reading. Schmeh 2013 and 2019 (Cipherbrain): unsolved. Pause 2021 and Woolfe 2025: possibly spirit '
             'writing or asemic. Web search 15 Dec 2026: no decipherment.',
  key_check='No key known. Stamp and Le\'s symbol key is a transcription alphabet, not a decipherment key.',
  duplicates='known.py "James Hampton", "Hamptonese", "Throne of the Third Heaven": only a mention in research/us_wars '
             '(left out there as post-1950); no catalogue entry or lead. Two holding records (SAAM 2013.90.3, AAA writings '
             'reel) may describe one notebook; entered once.'),
 10780: dict(
  t='Blitz',
  seen=dict(kind='scan',
   where='https://ciphermysteries.com/wp-content/uploads/sites/6/2013/12/15308037860_0940462628_o-725x1024.jpg (one of eight '
         'photographs on https://www.ciphermysteries.com/blitz-ciphers), viewed 15 Dec 2026',
   extent='One stained leaf viewed in full: two lines of script at the head, a figure of two circles, a triangle and a '
          'branching octagon tree with sign labels, a star in a circle, and faint blocks of script in both margins and '
          'at the foot. Eight leaves online; full extent unknown.',
   cipher='About 50 invented glyphs, some with colons and doubled strokes, used as labels and running lines. No '
          'decipherment on or with the leaf.'),
  edition='No edition. Pelling\'s transcription key and partial transcription of pages 7-8 (Cipher Mysteries) give no reading.',
  literature='Pelling, Cipher Mysteries (2011 onward): possibly homophonic with a nomenclator and nulls, unread. Schmeh, '
             'Top 50 no. 41 (14 Mar 2017): unsolved; comment-thread readings unsupported; several commenters call it a '
             'modern fake (EXIF dates 2008-2010). Web search 15 Dec 2026: no decipherment.',
  key_check='No key known.',
  duplicates='known.py "Blitz cipher": only the HCPortal index record "The Blitz Ciphers" (Not solved); no catalogue entry '
             'or lead. The catalogue\'s "KR Blitz Enigma" entry (#6206) is unrelated.'),
 10781: dict(
  t='Rinzi',
  seen=dict(kind='scan',
   where='https://scienceblogs.de/klausis-krypto-kolumne/files/2017/09/Rinzi-Cryptogram-01-290x446.jpg (Schmeh, 21 Sep 2017, '
         'from the Illinois RBML scans), viewed 15 Dec 2026; more pages on https://illinoisrbml.tumblr.com/post/167454156024/',
   extent='One ruled page viewed in full: a heading and about 20 lines of very small sign script at the top, a column of '
          'sign groups down the left margin, the RINZI stamp in the middle and short sign lines below. About 175 pages '
          'in all; roughly a dozen online.',
   cipher='Rinzi\'s own signs (Greek- and Hebrew-like letters, astrological and other symbols) in running text and in '
          'columns. No decipherment written on or with the page.'),
  edition='No edition. The library (RBML blog, 12 Mar 2020) says a majority of the journal is still unknown.',
  literature='Schmeh, Cipherbrain 21 Sep and 10 Oct 2017; Gaffney and Schmeh, "Cryptanalysis of an Early 20th Century '
             'Encrypted Journal", HistoCrypt 2019 (ECP 158): key recovered, Italian, about seven lines of one page read, '
             'some readings disputed. Web search 15 Dec 2026: no reading of the rest.',
  key_check='Gaffney\'s substitution key (2017) is in print; not tested here. It reads a few lines, not the journal.',
  key_held='Gaffney\'s key, Cipherbrain 10 Oct 2017 and HistoCrypt 2019 (ECP 158/011); in print, not tested here. Its reading '
           'is on record only for about seven lines of one page; the numeral signs are tentative.',
  duplicates='known.py "Rinzi": research/dpla_smithsonian/README.md left it out in Nov 2026 as broken by Gaffney; under the '
             '3 Nov 2026 rule a key in print does not block the unread bulk. No catalogue entry or lead.'),
 10782: dict(
  t='Cointet',
  seen=dict(kind='facsimile',
   where='https://scienceblogs.de/klausis-krypto-kolumne/files/2022/01/Cointet-Few-Drawings-2.png (still from the Air de Paris '
         'video https://vimeo.com/310600001, reproduced in Schmeh 2022), viewed 15 Dec 2026',
   extent='The 13x13 letter grid page viewed in full (169 letters, then the printed line I WONDER WHERE I HAVE SEEN A '
          'PHOTOGRAPH LIKE THAT BEFORE). The book has 56 pages, all shown in the video.',
   cipher='A square of capital letters with no word breaks (first row S A M O L H U X B E G Q R). No decipherment on or '
          'with the page.'),
  edition='Printed edition of 1,000 (Sure Company, Venice CA, 1975); facsimile reissue Cneai, Paris 2005. No published '
          'solution.',
  literature='Schmeh, Cipherbrain 18 Jan 2022 (German and English posts): readers identified quotations on some pages '
             '(Mishima, Sacher-Masoch, Durrell-Miller letters); the grid, other letter blocks and number groups unread; '
             'one reader suspects pseudo-ciphertext (IC 0.045). Web search 15 Dec 2026: no full solution.',
  key_check='No key known. The keys found for de Cointet\'s A Captain from Portugal? (1972) are different systems; not tested here.',
  duplicates='known.py "Cointet", "A Few Drawings": no catalogue entry or lead. MoMA holds it as 1642.2012; the sibling '
             'A Captain from Portugal? (1639.2012) is lead 10784, closed as read.'),
}

CLOSED = {
 10783: ('Erich Pieper', 'https://scienceblogs.de/klausis-krypto-kolumne/2020/01/04/unsolved-an-encrypted-diary-from-the-interwar-period/',
         'Five excerpts (Cipherbrain, 4 Jan 2020); not viewed here, the key and plaintexts are published.', 'A symbol substitution with stacked letters inside a Sütterlin diary.'),
 10784: ('Captain from Portugal', 'https://scienceblogs.de/klausis-krypto-kolumne/encryption-of-the-artist-guy-de-cointet-solved/',
         'Sample pages (Cipherbrain, 29 Apr 2021); not viewed here, the readings are published.', 'A polygon-sign letter substitution, a pigpen page, music notes and a 12x12 square.'),
 10785: ('Rosseel', 'https://scienceblogs.de/klausis-krypto-kolumne/files/2013/12/00055-Rosseel-Diary.jpg',
         'One photocopied two-page opening.', 'Dated entries in cursive shorthand with some plain words.'),
 10786: ('Rebus Book', 'https://scienceblogs.de/klausis-krypto-kolumne/2016/08/29/who-can-solve-this-freemasonic-rebus-book/',
         'Cover and four pages.', 'An English picture rebus in boxes mixed with words.'),
}

d = json.loads(LEADS.read_text(encoding='utf-8'))
by = {e['id']: e for e in d['leads']}
for n, v in V.items():
    e = by[n]
    e['access'] = 'online'
    e['vetting'] = {
        'date': DATE, 'by': BY, 'verdict': 'open', 'seen': v['seen'],
        'prior_art': {'decode': DECODE.format(t=v['t']), 'tomokiyo': TOMO.format(t=v['t']), 'lasry': LASRY.format(t=v['t']),
                      'edition': v['edition'], 'literature': v['literature']},
        'key_check': v['key_check'], 'duplicates': v['duplicates']}
    if 'key_held' in v:
        e['vetting']['key_held'] = v['key_held']
for n, (t, where, extent, cipher) in CLOSED.items():
    e = by[n]
    e['access'] = 'online'
    e['vetting'] = {'date': DATE, 'by': BY,
                    'seen': {'kind': 'scan', 'where': where, 'extent': extent, 'cipher': cipher},
                    'prior_art': {'decode': DECODE.format(t=t), 'tomokiyo': TOMO.format(t=t), 'lasry': LASRY.format(t=t),
                                  'edition': e['prior_art'], 'literature': e['status']},
                    'key_check': 'Not needed: see the closing reason.',
                    'duplicates': f'known.py "{t}": no catalogue entry or lead.'}
LEADS.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('vetting written for', sorted(V), 'and', sorted(CLOSED))
