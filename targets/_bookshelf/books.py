"""The shelf: which books, which images, captions and credits.

Every image credit follows the credit line of the same image (or the same source) on the target's write-up page
(docs/<slug>.html, data-credit attributes and Sources). Paths are relative to the repository root, except 'src/...'
paths, which are relative to this folder (downloaded scans, git-ignored; fetch.py fetches them again).

Page entries: (path, label, credit, opts). opts: 'half': 'L'|'R' cuts one page from a two-page opening at the
detected gutter; 'trim': False keeps dark borders.
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
T = 'targets/'
D = 'docs/'


def P(path, label, credit, **opts):
    return dict(path=path, label=label, credit=credit, opts=opts)


# ---------------------------------------------------------------- solved
segur_cr = 'Bibliothèque nationale de France, Cinq cents de Colbert 401 %s, via Gallica (btv1b10035574w, view %d)'
memo_cr = 'Bibliothèque nationale de France, fr. 3157 %s, via Gallica btv1b90598645 view %d'
lan_cr = 'Bibliothèque nationale de France, fr. 4735 %s, via Gallica btv1b9060724s canvas %d'
tol247 = 'Archivo General de Simancas, Estado leg. 1394 no. 247, image %d, via PARES'
tol249 = 'Archivo General de Simancas, Estado leg. 1394 no. 249, image %d, via PARES (record 3576586)'
bne = 'Biblioteca Nacional de España, Mss/994 %s, BNE viewer image %d (Biblioteca Digital Hispánica)'
rus = 'Riksarkivet, E 701, image %d of DECODE %s; decipherment overlay by George Lasry'
baz = ('Burgaud and Bazeries, Le Masque de fer (Paris, 1893), p. %d, Bibliothèque nationale de France, '
       'via Gallica (bpt6k1523532j)')
eug = 'Bibliothèque nationale de France, NAF 11355, via Gallica (btv1b52517729k, view %d)'
nara1 = ("National Archives, RG 59, Seized Correspondence of Rose O'Neal Greenhow, naId 1634036, image %d, "
         "via the National Archives Catalog")
kb = 'Det Kgl. Bibliotek, Dansk Folkemindesamling, DFS 1997/020, image %s, via KB Digitale samlinger'

SOLVED = [
 dict(id='segur', slug='segur', title='Henry of Navarre to Ségur', shortTitle='Navarre to Ségur',
      date='1585–86', place='Béarn and Guyenne', shelf='BnF, Cinq cents de Colbert 401, ff. 233, 239, 288v',
      outcome='Deciphered in part: key recovered from the ciphertext alone',
      cover=dict(style='leather', color='#5e1b1b', gilt=True), paper='paper', heightMm=330,
      credit='Bibliothèque nationale de France, Cinq cents de Colbert 401, via Gallica (btv1b10035574w)',
      pages=[P('src/segur/v257.jpg', 'f. 233r', segur_cr % ('f. 233r', 257), half='R'),
             P(D + 'segur_f233_lines.jpg', 'f. 233r, the cipher lines (detail)',
               'Bibliothèque nationale de France, Cinq cents de Colbert 401 f. 233, via Gallica'),
             P('src/segur/v263.jpg', 'f. 239', segur_cr % ('f. 239', 263), box=(0.47, 0.46, 0.95, 1.0)),
             P('src/segur/v325.jpg', 'f. 288v', segur_cr % ('f. 288v', 325), box=(0.06, 0.28, 0.49, 0.74)),
             P('src/segur/v406.jpg', 'f. 366 (three cipher lines at the foot, open)', segur_cr % ('f. 366', 406),
               half='R')]),
 dict(id='memoire1560', slug='memoire1560', title='Mémoire en chiffre from the Agenais',
      shortTitle='Mémoire en chiffre', date='12 December 1560', place='Agenais',
      shelf='BnF, français 3157, no. 67, ff. 152–156',
      outcome='Deciphered in part: key recovered from the ciphertext alone',
      cover=dict(style='leather', color='#4f3b26', gilt=True), paper='paper', heightMm=320,
      credit='Bibliothèque nationale de France, fr. 3157, via Gallica btv1b90598645',
      pages=[P('src/memoire1560/v153.jpg', 'f. 152r', memo_cr % ('f. 152r', 153), half='R'),
             P('src/memoire1560/v154.jpg', 'f. 152v', memo_cr % ('f. 152v', 154), half='L'),
             P('src/memoire1560/v154.jpg', 'f. 153r', memo_cr % ('f. 153r', 154), half='R'),
             P('src/memoire1560/v155.jpg', 'f. 153v', memo_cr % ('f. 153v', 155), half='L'),
             P('src/memoire1560/v155.jpg', 'f. 154r', memo_cr % ('f. 154r', 155), half='R'),
             P('src/memoire1560/v156.jpg', 'f. 154v', memo_cr % ('f. 154v', 156), half='L'),
             P('src/memoire1560/v156.jpg', 'f. 155r', memo_cr % ('f. 155r', 156), half='R'),
             P('src/memoire1560/v157.jpg', 'f. 155v', memo_cr % ('f. 155v', 157), half='L'),
             P('src/memoire1560/v157.jpg', 'f. 156r', memo_cr % ('f. 156r', 157), half='R'),
             P('src/memoire1560/v158.jpg', 'f. 156v', memo_cr % ('f. 156v', 158), half='L'),
             P('src/memoire1560/v159.jpg', 'Dorse', memo_cr % ('dorse', 159), half='L')]),
 dict(id='lanssac', slug='lanssac', title='Guy de Lanssac to Charles IX, Warsaw', shortTitle='Lanssac, Warsaw',
      date='April–May 1573', place='Warsaw and Płock', shelf='BnF, français 4735, ff. 124–174',
      outcome='Deciphered in part: key recovered from the adjacent plaintext (the marginal decipherments)',
      cover=dict(style='leather', color='#2c4630', gilt=True), paper='paper', heightMm=315,
      credit='Bibliothèque nationale de France, fr. 4735, via Gallica btv1b9060724s',
      pages=[P('src/lanssac/v242.jpg', 'f. 124, to Charles IX, 26 April', lan_cr % ('f. 124', 242)),
             P('src/lanssac/v294.jpg', 'f. 154, to Anjou, 24 April', lan_cr % ('f. 154', 294)),
             P('src/lanssac/v297.jpg', 'f. 154v', lan_cr % ('f. 154v', 297)),
             P('src/lanssac/v300.jpg', 'f. 156r, to Catherine, 24 April', lan_cr % ('f. 156r', 300)),
             P('src/lanssac/v301.jpg', 'f. 156v', lan_cr % ('f. 156v', 301)),
             P('src/lanssac/v302.jpg', 'f. 157r', lan_cr % ('f. 157r', 302)),
             P('src/lanssac/v303.jpg', 'f. 157v, address', lan_cr % ('f. 157v', 303)),
             P('src/lanssac/v307.jpg', 'f. 160, to the King, 1 May', lan_cr % ('f. 160', 307)),
             P('src/lanssac/v313.jpg', 'f. 164, to Anjou, 1 May', lan_cr % ('f. 164', 313)),
             P('src/lanssac/v329.jpg', 'f. 174, to the King, Płock, 9 May', lan_cr % ('f. 174', 329))]),
 dict(id='toledo1565', slug='toledo1565', title='García de Toledo to Philip II, Messina',
      shortTitle='Toledo, Messina', date='16 July 1565', place='Messina (Great Siege of Malta)',
      shelf='Archivo General de Simancas, Estado leg. 1394, nos. 247 and 249',
      outcome='Deciphered: key recovered from the adjacent plaintext',
      cover=dict(style='vellum', color='#e2d3ae', gilt=False), paper='paper', heightMm=310,
      credit='Archivo General de Simancas, Estado leg. 1394, via PARES',
      pages=[P(T + 'toledo1565/img/p%d.jpg' % i, 'No. 247, image %d' % i, tol247 % i) for i in range(1, 7)]
          + [P('../../../cypher/targets/toledo1565/img/249_p%d.jpg' % i, 'No. 249, image %d' % i, tol249 % i)
             for i in range(1, 5)]),
 dict(id='ottobon', slug='ottobon', title='The Senate of Venice to its ambassador in France',
      shortTitle='Venice to Mocenigo', date='27 April 1589', place='Venice', shelf='Biblioteca Nacional de España, Mss/994, ff. 34–38',
      outcome='Deciphered in part after matching with an external key (the Council of Ten’s cipher)',
      cover=dict(style='leather', color='#4a2c1a', gilt=True), paper='paper', heightMm=300,
      credit='Biblioteca Nacional de España, Mss/994 (via DECODE R2252 and the BNE viewer); key: Archivio di Stato di Venezia via DECODE R1789',
      pages=[P('../../../cypher/targets/ottobon/img/hi04.jpg', 'f. 34r', bne % ('f. 34r', 29), half='R'),
             P('../../../cypher/targets/ottobon/img/hi05.jpg', 'f. 34v', bne % ('f. 34v', 30), half='L'),
             P('../../../cypher/targets/ottobon/img/hi05.jpg', 'f. 35r', bne % ('f. 35r', 30), half='R'),
             P('../../../cypher/targets/ottobon/img/hi06.jpg', 'f. 35v', bne % ('f. 35v', 31), half='L'),
             P('../../../cypher/targets/ottobon/img/hi06.jpg', 'f. 36r', bne % ('f. 36r', 31), half='R'),
             P('../../../cypher/targets/ottobon/img/hi07.jpg', 'f. 36v', bne % ('f. 36v', 32), half='L'),
             P('../../../cypher/targets/ottobon/img/hi07.jpg', 'f. 37r', bne % ('f. 37r', 32), half='R'),
             P('../../../cypher/targets/ottobon/img/hi08.jpg', 'f. 37v', bne % ('f. 37v', 33), half='L'),
             P('../../../cypher/targets/ottobon/img/hi08.jpg', 'f. 38r', bne % ('f. 38r', 33), half='R'),
             P(D + 'ottobon_key.jpg', 'The key: Zifra prima per trazer',
               'Archivio di Stato di Venezia, Consiglio dei Dieci, Cifre, chiavi e scontri di cifra, b. 4 reg. 16 '
               'ff. 64–65 (Zifra prima per trazer), via DECODE R1789')]),
 dict(id='rusdorff1625', slug='rusdorff1625', title='Rusdorff to Oxenstierna, London', shortTitle='Rusdorff to Oxenstierna',
      date='February 1625', place='London', shelf='Riksarkivet, Oxenstierna af Södermöre, E 701 (DECODE R4336–R4337)',
      outcome='Deciphered: key recovered from the ciphertext alone by George Lasry',
      cover=dict(style='leather', color='#2f3f52', gilt=True), paper='paper', heightMm=300,
      credit='Riksarkivet, Stockholm, E 701, via DECODE R4336–R4337; decipherment overlays and key chart by George Lasry',
      pages=[P(D + 'rusdorff1625_lead.jpg', 'Letter of 15/25 Feb. 1625, image 1',
               'Riksarkivet, Stockholm, Oxenstierna af Södermöre Ser. B, E 701, Rusdorff to Oxenstierna '
               '15/25 Feb. 1625, image 1, via DECODE R4336')]
          + [P(T + 'rusdorff1625/lasry2026/cryptiana/images/rusdorff1625_%s_P%d_decryption.jpg' % (r, n),
               '%s image %d, deciphered' % (r, n), rus % (n, r))
             for r, n in [('R4336', 1), ('R4336', 2), ('R4337', 1), ('R4337', 2), ('R4337', 3)]]
          + [P(D + 'rusdorff1625_key.png', 'The key, as recovered',
               'George Lasry, key chart drawn from DECODE R4336–R4337 (Riksarkivet E 701)')]),
 dict(id='feuquieres', slug='feuquieres', title='Feuquières to Catinat, Pignerol', shortTitle='Feuquières to Catinat',
      date='25 January 1691', place='Pignerol', shelf='Printed in Catinat’s Mémoires (1819); key: Bazeries, Le Masque de fer (1893)',
      outcome='Deciphered in part: key recovered from external plaintext (Bazeries’ Grand Chiffre of 1691)',
      cover=dict(style='leather', color='#3b2a45', gilt=True), paper='print', heightMm=225,
      credit='Mémoires du maréchal de Catinat (1819), Bayerische Staatsbibliothek via the MDZ; Burgaud and Bazeries, Le Masque de fer (1893), BnF via Gallica',
      pages=[P(D + 'feuquieres_p283.jpg', 'Catinat, t. II, p. 283: the despatch in cipher',
               'Mémoires et correspondance du maréchal de Catinat, t. II (1819), p. 283, Bayerische '
               'Staatsbibliothek bsb10720287 scan 317, via the MDZ'),
             P(D + 'feuquieres_herleville_p141.jpg', 'Catinat, t. I, p. 141: the d’Herleville letter',
               'Mémoires et correspondance du maréchal de Catinat, t. I (1819), p. 141, Bayerische '
               'Staatsbibliothek bsb10720286, via the MDZ')]
          + [P(T + 'feuquieres/bazeries/f%d.jpg' % f, 'Bazeries 1893, p. %d' % (f - 25), baz % (f - 25))
             for f in range(297, 313)]),
 dict(id='eugenie1859', slug='eugenie1859', title='Napoleon III and the Empress Eugénie: the cipher of 1859',
      shortTitle='Napoleon III & Eugénie', date='June 1859', place='Italy and Paris (Solferino campaign)',
      shelf='BnF, nouvelles acquisitions françaises 11355',
      outcome='Deciphered in part: key recovered from the ciphertext alone by George Lasry',
      cover=dict(style='leather', color='#173a2a', gilt=True), paper='paper', heightMm=280,
      credit='Bibliothèque nationale de France, NAF 11355, via Gallica (btv1b52517729k)',
      pages=[P('src/eugenie1859/v%03d.jpg' % v, 'Gallica view %d' % v, eug % v) for v in (11, 23, 33, 39, 57, 61, 67)]),
 dict(id='greenhow1861', slug='greenhow1861', title='Rose Greenhow’s letter on mourning paper',
      shortTitle='Rose Greenhow', date='1861', place='Washington', shelf='National Archives (US), RG 59, Seized Correspondence of Rose O’Neal Greenhow',
      outcome='Side 1 deciphered in part after matching with an external key (the 1864 Greenhow key)',
      cover=dict(style='cloth', color='#1c1c22', gilt=True), paper='paper', heightMm=250,
      credit='National Archives (US), via the National Archives Catalog (naId 1634036, 62017285)',
      pages=[P(D + 'greenhow1861_side1.jpg', 'Side 1', nara1 % 1),
             P(D + 'greenhow1861_lead.jpg', 'Side 1, opening lines (detail)', nara1 % 1),
             P(D + 'greenhow1861_numerals.jpg', 'The numerals (image 3)', nara1 % 3),
             P(D + 'greenhow1861_key.jpg', 'The 1864 Greenhow key',
               'National Archives, RG 45, M1091 Subject File of the Confederate States Navy, naId 62017285, '
               'image 0484, via the National Archives Catalog')]),
 dict(id='klogesoren1858', slug='klogesoren1858', title='Kloge Søren’s Cyprianus', shortTitle='Kloge Søren',
      date='c. 1858', place='Funen, Denmark', shelf='Det Kgl. Bibliotek, Dansk Folkemindesamling, DFS 1997/020',
      outcome='Deciphered in part: key recovered from the ciphertext alone (Brice Dudout)',
      cover=dict(style='cloth', color='#24365e', gilt=False), paper='paper', heightMm=200,
      credit='Det Kgl. Bibliotek / Dansk Folkemindesamling, DFS 1997/020, via KB Digitale samlinger (out of copyright)',
      pages=[P('src/klogesoren1858/i003.jpg', 'Image 003, right', kb % '003, right', half='R')]
          + [P('src/klogesoren1858/i%s.jpg' % n, 'Image %s, %s' % (n, 'left' if s == 'L' else 'right'),
               kb % ('%s, %s' % (n, 'left' if s == 'L' else 'right')), half=s)
             for n in ('004', '010', '020', '030', '040', '050', '060', '070', '079') for s in 'LR']
          + [P('src/klogesoren1858/i091.jpg', 'Image 091, left: the cipher alphabet', kb % '091, left', half='L'),
             P('src/klogesoren1858/i098.jpg', 'Image 098: loose leaf, a charm', kb % '098')]),
]

# ---------------------------------------------------------------- unsolved
esp = 'Bibliothèque nationale de France, Espagnol 318 %s, via Gallica (btv1b52503046q)'
wel = 'Wellcome Collection, MS.309 (b19695561), %s (scan %04d), via the Wellcome IIIF service; Public Domain Mark'
dan = 'Bibliothèque nationale de France, français 20140, via Gallica (btv1b52521512h, view %d)'
ra = ('Riksarkivet, Kungliga arkiv, Drottning Lovisa Ulrika, Utgångna skrivelser, SE/RA/710003/02/008/b/K 259, '
      'image %s (A0073297)')
ar = 'Bibliothèque nationale de France, Arabe 2562 %s, via Gallica (btv1b100375395, view %d)'

UNSOLVED = [
 dict(id='cat9', catalogueId=9, title='Espagnol 318: Ferdinand’s secretariat ciphers', shortTitle='Espagnol 318',
      date='1500–1504', place='Italy and Spain', shelf='BnF, Espagnol 318, nos. 92–94 (ff. 116–121)',
      cover=dict(style='leather', color='#6e4f31', gilt=True), paper='paper', heightMm=300,
      credit='Bibliothèque nationale de France, Espagnol 318, via Gallica (btv1b52503046q)',
      pages=[P(T + 'esp318/full/f%s.jpg' % f, 'f. %s' % f, esp % ('f. ' + f))
             for f in ('116r', '116v', '118r', '118v', '120r', '120v', '121r', '121v')]),
 dict(id='cat2746', catalogueId=2746, title='Charles de Danzay, ambassador in Denmark', shortTitle='Danzay in Denmark',
      date='1557–1567', place='Copenhagen', shelf='BnF, français 20140 (Gaignières 679), from f. 16',
      cover=dict(style='leather', color='#7c2a1c', gilt=True), paper='paper', heightMm=300,
      credit='Bibliothèque nationale de France, français 20140, via Gallica (btv1b52521512h)',
      pages=[P('src/cat2746/v%03d.jpg' % v, 'Gallica view %d' % v, dan % v)
             for v in (35, 36, 37, 38, 51, 52, 53, 54, 61, 62, 63, 64, 65, 66)]),
 dict(id='cat450', catalogueId=450, title='Düben to Queen Lovisa Ulrika, Chiffer n:o 2', shortTitle='Düben to Lovisa Ulrika',
      date='October–December 1764', place='Stockholm', shelf='Riksarkivet, Kungliga arkiv, Drottning Lovisa Ulrika, K 259',
      cover=dict(style='leather', color='#24504f', gilt=True), paper='paper', heightMm=290,
      credit='Riksarkivet (National Archives of Sweden), SE/RA/710003/02/008/b/K 259, IIIF A0073297',
      pages=[P('src/cat450/i107.jpg', 'Image 107, left', ra % '107', half='L'),
             P('src/cat450/i107.jpg', 'Image 107, right', ra % '107', half='R'),
             P('src/cat450/i118.jpg', 'Image 118', ra % '118'),
             P('src/cat450/i119.jpg', 'Image 119, left', ra % '119', half='L'),
             P('src/cat450/i119.jpg', 'Image 119, right', ra % '119', half='R'),
             P('src/cat450/i120.jpg', 'Image 120', ra % '120'),
             P('src/cat450/i121.jpg', 'Image 121', ra % '121'),
             P('src/cat450/i122.jpg', 'Image 122, left', ra % '122', half='L'),
             P('src/cat450/i122.jpg', 'Image 122, right', ra % '122', half='R'),
             P('src/cat450/i123.jpg', 'Image 123, left', ra % '123', half='L'),
             P('src/cat450/i123.jpg', 'Image 123, right', ra % '123', half='R'),
             P('src/cat450/i124.jpg', 'Image 124, left', ra % '124', half='L'),
             P('src/cat450/i124.jpg', 'Image 124, right', ra % '124', half='R')]),
 dict(id='cat1252', catalogueId=1252, title='Johann Gerlach, Occulta scripta chymica', shortTitle='Gerlach, Occulta scripta',
      date='1572–1576', place='Gottersdorff and Naumburg', shelf='Wellcome Collection, MS.309',
      cover=dict(style='vellum', color='#dccaa0', gilt=False), paper='vellum', heightMm=200,
      credit='Wellcome Collection, MS.309 (b19695561), via the Wellcome IIIF service; Public Domain Mark',
      pages=[P('src/cat1252/s%04d.jpg' % s, lab, wel % (lab, s)) for s, lab in
             [(12, 'p. 7'), (13, 'p. 8'), (25, 'p. 22'), (26, 'p. 23'), (45, 'p. 42'), (46, 'p. 43'),
              (105, 'p. 112'), (106, 'p. 113'), (161, 'p. 158'), (162, 'p. 159'),
              (265, 'p. 260 (Kohn’s key, 1889)'), (266, 'p. 261 (Kohn’s key, 1889)')]]),
 dict(id='cat2891', catalogueId=2891, title='Cipher recipes in an Arabic miscellany', shortTitle='Arabe 2562',
      date='16th century', place='Egypt (likely)', shelf='BnF, Arabe 2562, ff. 54–55', direction='rtl',
      cover=dict(style='leather', color='#5a3524', gilt=True, medallion=True), paper='paper', heightMm=210,
      credit='Bibliothèque nationale de France, Arabe 2562, via Gallica (btv1b100375395)',
      pages=[P('src/cat2891/v056.jpg', 'f. 54r', ar % ('f. 54r', 56), half='L'),
             P('src/cat2891/v057.jpg', 'f. 54v', ar % ('f. 54v', 57), half='R'),
             P('src/cat2891/v057.jpg', 'f. 55r', ar % ('f. 55r', 57), half='L'),
             P('src/cat2891/v058.jpg', 'f. 55v', ar % ('f. 55v', 58), half='R')]),
]

# Special collection: the whole volume, not excerpts (build.py SPECIAL)
SOLVED.append(dict(id='naf11355', slug='eugenie1859',
      title='Ciphered dispatches between Napoleon III and the Empress Eugénie, 1859: the complete volume',
      shortTitle='NAF 11355, complete', date='1859', place='Italy and Paris',
      shelf='BnF, nouv. acq. fr. 11355 (the whole volume, Gallica views 1–78)',
      outcome=next(b['outcome'] for b in SOLVED if b['id'] == 'eugenie1859'),
      cover=dict(style='leather', color='#3a2a1e', gilt=True), paper='paper', heightMm=310,
      credit='Bibliothèque nationale de France, NAF 11355, via Gallica (btv1b52517729k)',
      pages=[P('src/naf11355/v%03d.jpg' % v, 'Binding (front)' if v == 1 else 'Gallica view %d' % v, eug % v)
             for v in range(1, 79)],
      # the whole volume is photographed, binding to binding: build it as itself (build.py volume_book), with the
      # real boards, endpapers and spine, each view a page edge to edge; nothing generated, no caption.
      # Gallica views: 1 front board, 2 its pastedown, 3-74 the 36 leaves recto/verso, 75 back pastedown,
      # 76 back board, 77 spine (78, the spine from the other side, is not used).
      volume=dict(front=1, front_inside=2, leaves=(3, 74), back_inside=75, back=76, spine=77)))

for b in SOLVED:
    b['kind'] = 'solved'
for b in UNSOLVED:
    b['kind'] = 'unsolved'
    b['outcome'] = 'Unsolved — in the Cyphersolver catalogue (id %d)' % b['catalogueId']
# More finished targets, chosen and described by auto.py from their write-ups (figures, captions and credits as
# published there); see auto_books.json.
AUTO = []
_auto = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'auto_books.json')
if os.path.exists(_auto):
    import json as _json
    AUTO = [dict(b, kind='solved') for b in _json.load(open(_auto, encoding='utf8'))]
BOOKS = SOLVED + AUTO + UNSOLVED
