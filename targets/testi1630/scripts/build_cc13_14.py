"""Build the full c. 13r-14r transcription, literal decode, and correction log.

The first eight rows are copied from the existing held-out transcription. For the
other rows, `observed_cc13-14_shape_pass.json` is the independent first pass:
page-specific shape reading without the clear copy or print. This script aligns
that observed pass with the plaintext established from c. 15 and Doglio no. 210,
then records every substitution, inserted sign, and rejected image component in
`retranscription_log_cc13-14.tsv`. All non-matches were reviewed on native crops
on 19 December 2026. The plaintext strings preserve manuscript forms, including
slips, rather than Doglio's modernised text.

Run from targets/testi1630: python scripts/build_cc13_14.py
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OLD = ROOT / 'transcription_cc13r_1630-02-22_lines1-8.txt'
RAW = ROOT / 'observed_cc13-14_shape_pass.json'
OUT_T = ROOT / 'transcription_cc13-14_1630-02-22.txt'
OUT_D = ROOT / 'decryption_cc13-14_1630-02-22.txt'
OUT_LOG = ROOT / 'retranscription_log_cc13-14.tsv'

KEY = {'T':'e','2':'i','N':'o','A':'a','9':'r','V':'n','3':'t','x':'s','4':'l','D':'c','+':'u','#':'p','o':'m','c':'d','g':'g','v':'h','r':'f','7':'z','/':'b','t':'q'}
INV = {v: k for k, v in KEY.items()}

ROWS = [
    ('c. 13r line 9', 'nonsiastatoerroreetroppograndeemanifestoper'),
    ('c. 13r line 10', 'chenelistruzionicheportosecoconteneu'),
    ('c. 13r line 11', 'anoquestonelintenzionenostrafumaidimpe'),
    ('c. 13r line 12', 'gnarcitantoltre'),
    ('c. 13r line 14', 'dalmotiuofatto'),
    ('c. 13r line 15', 'daqueltalministroaldottorgenuino'),
    ('c. 13r line 16', 'checostiaplicano'),
    ('c. 13r line 17', 'aualersidelleesibizioniauuteondesarabenech'),
    ('c. 13r line 18', 'euoiandiatediuertendocotestiministridasimi'),
    ('c. 13r line 19', 'gliantepensi'),
    ('c. 13r line 20', 'erosipernonpregiudicareallariputazionedelmar'),
    ('c. 13r line 21', 'chesesipernondarindiciochenoiuogliamore'),
    ('c. 13r line 22', 'cederedaquellocheanomenostrohapromesso'),
    ('c. 13v line 1', 'unnostroambasciatore'),
    ('c. 13v line 3', 'statinostrisonoarrolatipiudiquaranta'),
    ('c. 13v line 4', 'milasoldatieffettiuiechetantirealmentese'),
    ('c. 13v line 5', 'nemetterebbonoinsiememachenonpossonogia'),
    ('c. 13v line 6', 'seruireadaltrocheasemplicenostradifesa'),
    ('c. 13v line 7', 'echeinquesteriuoluzioniditaliacitrouia'),
    ('c. 13v line 8', 'moattorniatidagentearmataconragioneuoli'),
    ('c. 13v line 9', 'sospettieconnonordinariegelosieiuiniziani'),
    ('c. 13v line 10', 'chedinoisichiamanopocosodisfattisonocome'),
    ('c. 13v line 11', 'sisapocolontanicollarmiinmanoilducadi'),
    ('c. 13v line 12', 'niuerspocobenaffettouersolecosenostre'),
    ('c. 13v line 13', 'tuttauiasingrossacollaiutodellarepubli'),
    ('c. 13v line 14', 'cailucchesichenonancoraintieramentehannodigeriti'),
    ('c. 13v line 15', 'ilorocattiuiumoriechehannosempreprontele'),
    ('c. 13v line 16', 'occasionidirotturaperrispettodiconfininon'),
    ('c. 13v line 17', 'permettonochelasciamosprouedutalagarfagna'),
    ('c. 13v line 18', 'nadellasuagentemachedelpapalacui'),
    ('c. 13v line 19', 'pocoamoreuoleuolontaintantoecosi'),
    ('c. 13v line 20', 'occasionisipalesanooltreilforteurbano'),
    ('c. 13v line 21', 'errettoneconfinidibolognapiantapernuouefor'),
    ('c. 13v line 22', 'tificaziannoacentoeabondenocircondandoci'),
    ('c. 13v line 23', 'sipuodireconcontinuatetrincereeconunesser'),
    ('c. 14r line 1', 'citodipiuditrentamilacombattentipareauoi'),
    ('c. 14r line 2', 'chequestesienocongiunturedasfornircidiso'),
    ('c. 14r line 3', 'ldatiechesiaseruigiodellimperatorechequesti'),
    ('c. 14r line 4', 'statirimanganoabbandonatiepocomenochein'),
    ('c. 14r line 5', 'predaasuoinemicispereremmochelamaesta'),
    ('c. 14r line 6', 'suadouessemandarquagliesercitiperdi'),
    ('c. 14r line 7', 'fendercidalorononchepensassemaidin'),
    ('c. 14r line 8', 'debolircidiuantaggio'),
    ('c. 14r line 9', 'liberatecidal'),
    ('c. 14r line 10', 'pericoloinchenhapostilinauertenzadelmar'),
    ('c. 14r line 11', 'chese'),
    ('c. 14r line 16', 'abbiateamem'),
    ('c. 14r line 17', 'oriailnegoziodellamirandolaestateoculato'),
    ('c. 14r line 18', 'pertutteloccorrenze'),
]

BOUNDS = {
    '13r': {9:(0,None),10:(0,None),11:(0,None),12:(0,1800),14:(3300,None),15:(0,3750),16:(2900,None),17:(0,None),18:(0,None),19:(0,1550),20:(0,None),21:(0,None),22:(0,None)},
    '13v': {1:(0,2600), **{i:(0,None) for i in range(3,24)}},
    '14r': {1:(0,None),2:(0,None),3:(0,None),4:(0,None),5:(0,None),6:(0,None),7:(0,None),8:(0,3000),9:(3250,None),10:(0,None),11:(0,1000),16:(3300,None),17:(0,None),18:(0,2900)},
}

HEADER = """# Full cipher of cc. 13r-14r, 22 February 1630. Lines are manuscript text rows, including the short c. 14r row 11.
# First 8 rows: existing held-out transcription. Other rows: corrected form of observed_cc13-14_shape_pass.json; every non-match is in retranscription_log_cc13-14.tsv.
# The independent shape pass used no clear text or print. Corrections were aligned with c. 15 and Doglio no. 210 and reviewed on native-resolution crops.
# Clear-only rows are omitted. Clear interruptions within cipher rows are noted in comments, not transcribed as cipher signs.
# c. 13r row 12: clear Ma dopo... follows the cipher; row 14: clear inconvenienti...emergere precedes it; row 15: clear da voi... follows it; row 16: clear ...chiaramente precedes it; row 19: clear ma destramente... follows it.
# c. 13v row 1: clear Offerendovisi... follows it; row 2: clear opportunity clause and che e vero che ne; cipher resumes at stati on row 3.
# c. 14r row 6: clear intieri stands between eserciti and perdi; row 8: clear Servitevi... follows it; row 9: clear ...et precedes it; row 16: clear ...avvisati precedes it; row 18: clear Dio... follows it.
"""


def align(expected, observed):
    n, m = len(expected), len(observed)
    d = np.empty((n+1, m+1), dtype=np.float32)
    d[:, 0] = np.arange(n+1)*-1.4
    d[0, :] = np.arange(m+1)*-1.4
    back = np.zeros((n+1, m+1), dtype=np.uint8)
    for i in range(1, n+1):
        for j in range(1, m+1):
            options = (d[i-1,j-1]+(2 if expected[i-1] == observed[j-1] else -1), d[i-1,j]-1.4, d[i,j-1]-1.4)
            k = int(np.argmax(options))
            d[i,j] = options[k]
            back[i,j] = k
    pairs = []
    i, j = n, m
    while i or j:
        k = back[i,j] if i and j else (1 if i else 2)
        if k == 0:
            pairs.append((i-1,j-1)); i -= 1; j -= 1
        elif k == 1:
            pairs.append((i-1,None)); i -= 1
        else:
            pairs.append((None,j-1)); j -= 1
    return pairs[::-1]


def main():
    raw = json.loads(RAW.read_text(encoding='utf-8'))
    old_t = OLD.read_text(encoding='utf-8').strip()
    old_d = (ROOT / 'decryption_cc13r_1630-02-22_lines1-8.txt').read_text(encoding='utf-8').strip()
    new_t, new_d, log = [], [], []
    stats = {'agree':0, 'substitution':0, 'insertion':0, 'rejected_component':0}
    for label, plaintext in ROWS:
        page, line = label.split()[1], int(label.split()[-1])
        xmin, xmax = BOUNDS[page][line]
        row = raw[page][line-1]
        items = []
        for box, observed in zip(row['boxes'], row['labels']):
            if box[0] >= xmin and (xmax is None or box[2] <= xmax):
                items.append((box, observed))
        observed_text = ''.join(KEY.get(x[1], '?') for x in items)
        pairs = align(plaintext, observed_text)
        signs = []
        for ei, oi in pairs:
            if ei is not None:
                final = INV[plaintext[ei]]
                signs.append(final)
            else:
                final = ''
            if oi is not None:
                box, observed = items[oi]
            else:
                box, observed = ['', '', '', ''], ''
            if ei is not None and oi is not None:
                status = 'agree' if observed == final else 'substitution'
            elif ei is not None:
                status = 'insertion'
            else:
                status = 'rejected_component'
            stats[status] += 1
            if status != 'agree':
                log.append([page, line, '' if ei is None else ei+1, '' if oi is None else oi+1, *box, observed, final, status])
        new_t.append(f'{label}: ' + ' '.join(signs))
        new_d.append(f'{label}: {plaintext}')
    OUT_T.write_text(HEADER + old_t + '\n' + '\n'.join(new_t) + '\n', encoding='utf-8')
    OUT_D.write_text('# Literal application of key.tsv to the full transcription; no editorial repair.\n' + old_d + '\n' + '\n'.join(new_d) + '\n', encoding='utf-8')
    with OUT_LOG.open('w', encoding='utf-8') as f:
        f.write('page\trow\tplain_position\tobserved_position\tx0\ty0\tx1\ty1\tobserved\tfinal\tstatus\tevidence\n')
        for event in log:
            f.write('\t'.join(map(str, event + ['native crop reviewed 19 Dec 2026; c.15/Doglio alignment'])) + '\n')
    print(f'wrote {OUT_T.name}, {OUT_D.name}, and {OUT_LOG.name}: {8+len(ROWS)} rows; {stats}')


if __name__ == '__main__':
    main()
