"""Outcome method: the one vocabulary for how a target's text was obtained, shared by the site build, the checkers
and the classifier. The categories are George Lasry's (email 21 Sept 2026) plus "read from existing decipherment";
the full definitions live in profile.schema.json (outcome.method) and on docs/glossary.html.

Extent is kept apart from method: how much of the text was obtained (profile outcome.class), shown as complete or
partial. The words "solved" and "read" are no longer used as outcome labels, because they mixed the two.
"""
import functools, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TARGETS = ROOT / 'targets'          # one folder per cipher target

CT = 'key recovered from ciphertext-only'
EXT_PT = 'key recovered based on plaintext from external sources'
ADJ_PT = 'key recovered based on adjacent plaintext'
EXT_KEY = 'read after matching with key from external sources'
KNOWN = 'read with known key'
DECIPH = 'read from existing decipherment'
NOT = 'not solved'
NA = 'not applicable'
METHODS = [CT, EXT_PT, ADJ_PT, EXT_KEY, KNOWN, DECIPH, NOT, NA]
KEY_RECOVERED = {CT, EXT_PT, ADJ_PT}            # the key was rebuilt here (cryptanalysis); the rest applied one
KEY_METHODS = {CT, EXT_PT, ADJ_PT, EXT_KEY, KNOWN}   # say how a key was obtained; valid with class "not read" too
# George Lasry (24 Oct 2026): "it is possible to have a key mostly recovered but the text not read". A target classed
# "not read" may carry one of KEY_METHODS: the method says how the key was obtained, outcome.class and the documents'
# states say how much reads. Its badge then reads e.g. "key recovered from ciphertext-only · text not read".
KEY_ONLY_LABEL = {
    CT: 'key recovered from ciphertext-only',
    EXT_PT: 'key recovered from external plaintext',
    ADJ_PT: 'key recovered from adjacent plaintext',
    EXT_KEY: 'external key matched',
    KNOWN: 'known key applied',
}

# method -> (filter/anchor key, badge label, seal word, dateline verb). The badge label is the one name a reader sees
# for an outcome (menu, lists, chart legend, a write-up's Method line); the seal word is that label cut to fit the wax.
INFO = {
    CT:      ('ct',      'ciphertext-only break',        'ciphertext-only', 'key recovered'),
    EXT_PT:  ('extpt',   'key from external plaintext',  'external plaintext', 'key recovered'),
    ADJ_PT:  ('adjpt',   'key from adjacent plaintext',  'adjacent plaintext', 'key recovered'),
    EXT_KEY: ('extkey',  'external key matched',         'key matched',     'deciphered'),
    KNOWN:   ('known',   'known key applied',            'known key',       'deciphered'),
    DECIPH:  ('deciph',  'existing decipherment',        'existing decipherment', 'transcribed'),
    NOT:     ('notsolved', 'not solved',                 'not solved',      'attempted'),
    NA:      ('na',      'not applicable',               'closed',          'resolved'),
}
KEY = {m: v[0] for m, v in INFO.items()}
LABEL = {m: v[1] for m, v in INFO.items()}

# the definitions shown on glossary.html and in README Conventions
DEFINE = {
    CT: 'The key was rebuilt from the ciphertext alone: frequencies, solvers, pattern words, the order of the key. '
        'No plaintext and no existing key was used. If someone had solved the same text earlier and it was found only '
        'afterwards, the write-up says so: an independent re-solution.',
    EXT_PT: 'The key was rebuilt by matching the ciphertext against a plaintext found elsewhere: a printed edition, a '
            'calendar of state papers, a copy of the same letter in another archive.',
    ADJ_PT: 'The key was rebuilt from plaintext next to the ciphertext: a partial decipherment written between the lines '
            'or in the margin, clear passages in the same letter, a deciphered copy in the same file.',
    EXT_KEY: 'An existing key that had not been connected with this document (a key for another correspondent or series, '
             'a key sheet filed elsewhere) was found to fit, and applied.',
    KNOWN: 'The key was already identified for this document or its correspondence (on its archive or DECODE record, '
           'published for it, filed with it) and was applied. The work is transcription and decipherment, which is '
           'not mechanical when the key is polyphonic or variable-length.',
    DECIPH: 'A complete decipherment already existed (between the lines, on a separate copy, or in print). The work was '
            'transcribing the cipher and checking the decipherment against it.',
    NOT: 'Attempted; neither the key nor the text was obtained. What was learned is recorded. A target whose key was '
         'obtained but whose text does not read keeps the method that obtained the key, with extent "none (text not read)".',
    NA: 'Not a cipher (clear text, shorthand, a key sheet, instructions), or the item could not be reached.',
}

def extent(prof):
    """'complete', 'partial', 'none' or 'n/a' from outcome.class."""
    cls = (prof.get('outcome') or {}).get('class')
    m = (prof.get('outcome') or {}).get('method')
    if m == NOT: return 'none'              # e.g. "already solved" by someone else, not obtained here
    if m == NA: return 'n/a'
    parts = (prof.get('outcome') or {}).get('parts') or []
    if cls != 'not read' and parts and all(x.get('extent') == 'partial' for x in parts): return 'partial'   # Complete needs every part complete
    return {'read': 'complete', 'already solved': 'complete', 'read in part': 'partial',
            'not read': 'none'}.get(cls, 'n/a')

def key_only(method, ext):
    """True for a key obtained (by a key method) whose text does not read (George Lasry, 24 Oct 2026)."""
    return ext == 'none' and method in KEY_METHODS

def status_class(method, ext):
    """The badge colour class the site already styles: solved (green), partial, stuck, found."""
    if method == NOT or key_only(method, ext): return 'stuck'
    if method == NA: return 'found'
    return 'solved' if ext == 'complete' else 'partial'

def badge(method, ext, cls=None):
    if method == NA: return 'offline only' if cls == 'offline only' else 'not a cipher' if cls == 'not a cipher' else LABEL[NA]
    if key_only(method, ext): return KEY_ONLY_LABEL[method] + ' &middot; text not read'
    return LABEL[method] + (' &middot; partial' if ext == 'partial' else '')

@functools.lru_cache(maxsize=None)
def profile_paths():
    """{folder name (lower case): profile.json path}, nested sweep folders included."""
    out = {}
    for p in sorted((ROOT / 'research').glob('*/*/profile.json')) + sorted(TARGETS.glob('*/profile.json')):
        out[p.parent.name.lower()] = p          # top-level folders win over nested ones of the same name
    return out

def load(path):
    try: return json.loads(pathlib.Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError): return None

# the cryptologic terms the write-ups use, in the sense they carry there (glossary.html)
TERMS = [
    ('cipher', 'Cipher and code', 'A cipher replaces letters or syllables with symbols. A code replaces whole words or names with '
     'groups taken from a list (a codebook). Most early-modern diplomatic keys mix the two.'),
    ('nomenclator', 'Nomenclator', 'The usual early-modern key: a cipher alphabet, often homophonic, plus a list of code groups for '
     'names, titles and common words, and sometimes nulls.'),
    ('substitution', 'Simple substitution', 'Each plaintext letter always becomes the same one symbol.'),
    ('homophonic', 'Homophonic', 'A plaintext letter can be written with any of several symbols (its homophones), to flatten the '
     'letter frequencies. Decryption is still unambiguous.'),
    ('polyphonic', 'Polyphonic', 'One symbol stands for more than one plaintext letter. Decryption is ambiguous: the reader chooses '
     'the value that makes sense, so applying even a known key takes judgement.'),
    ('variable-length', 'Variable-length', 'Cipher units of different lengths (for example one- and two-digit numbers) are written '
     'without separators, so the text has to be divided into units before it can be decrypted, and several divisions may be possible.'),
    ('null', 'Null', 'A symbol that means nothing, added to disturb frequency analysis.'),
    ('key', 'Key', 'The table that gives the plaintext value of every cipher symbol and code group.'),
    ('plaintext', 'Plaintext, ciphertext, cleartext', 'Plaintext is the message the cipher hides; ciphertext is the enciphered form. '
     'Cleartext is the part of a document that was written openly, not enciphered, often around the ciphered passages.'),
    ('decipherment', 'Decipherment', 'Plaintext obtained from ciphertext. A contemporary decipherment was made at the time, by the '
     'recipient\'s clerk, and is often written between the lines (interlinear) or on a separate sheet.'),
    ('cryptanalysis', 'Cryptanalysis (a break)', 'Recovering an unknown key from the material. The three routes used here are '
     'ciphertext-only, from adjacent plaintext and from external plaintext (see the methods above).'),
    ('crib', 'Crib', 'A guessed or known piece of plaintext placed against the ciphertext to recover part of the key.'),
    ('transcription', 'Transcription', 'Copying the cipher symbols from the image into text a program can read. Symbols that are not '
     'letters or digits have to be given labels first; misreadings here look like errors in the key.'),
    ('extent', 'Extent: complete or partial', 'Complete means the text builds coherent sentences, at least 75% of the cipher symbols give sense, and every '
     'document is covered. Partial means coherent sentences with at least 40%. Under that, or without sentences, a text is decoded, not read.'),
    ('prior', 'Prior solution', 'Whether a decipherment or key existed anywhere before this project worked on the item, and when it '
     'was found. It is recorded for every target because a model may have seen it.'),
    ('decode', 'DECODE', 'The online database of historical cipher documents and keys (Megyesi et al.); record numbers are cited as R1234.'),
]

# README Results: one table per method, in this order (headings are matched by prefix)
SECTION = {
    CT: '### Key recovered from ciphertext-only',
    EXT_PT: '### Key recovered based on plaintext from external sources',
    ADJ_PT: '### Key recovered based on adjacent plaintext',
    EXT_KEY: '### Read after matching with key from external sources',
    KNOWN: '### Read with known key',
    DECIPH: '### Read from existing decipherment',
    NOT: '### Not solved',
    NA: '### Not applicable',
}
SECTION_NOTE = {
    CT: 'Key rebuilt here from the ciphertext alone. Independent re-solutions of items solved elsewhere are marked. Rows with extent "none" have the key but a text that does not read.',
    EXT_PT: 'Key rebuilt by matching the ciphertext against a plaintext found elsewhere (an edition, a calendar, a copy in another archive). Rows with extent "none" have the key but a text that does not read.',
    ADJ_PT: 'Key rebuilt from plaintext beside the ciphertext: a partial interlinear or marginal decipherment, clear passages, a deciphered copy in the same file. Rows with extent "none" have the key but a text that does not read.',
    EXT_KEY: 'An existing key not previously tied to the document was found to fit and applied. Rows with extent "none" have the key but a text that does not read.',
    KNOWN: 'The key was already identified for the document or its correspondence and was applied. Rows with extent "none" have the key but a text that does not read.',
    DECIPH: 'A complete decipherment already existed; the work was transcription and checking.',
    NOT: 'Attempted, neither key nor text obtained; the notes say why the work stops.',
    NA: 'Not a cipher, or the item could not be reached.',
}
def section_of(heading):
    """The method whose README section a '### ' heading opens, or None."""
    return next((m for m, h in SECTION.items() if heading.startswith(h)), None)

# pages whose target keeps no profile of its own (famous targets, sub-results filed inside another folder):
# slug -> (method, extent, one sentence of evidence)
PAGE_METHOD = {
    'ljs51-tree-script': (DECIPH, 'complete', 'The manuscript gives the Arabic letter values in red. '
                         'The existing reading was checked against the branch counts.'),
    'sunintercepts': (CT, 'partial', 'The condenser keys of the Swatow family (consonants rotated, vowel order changed) were '
                      'recovered from the telegrams themselves; there is no decode in the file. The July-November 1916 telegrams, in two other systems, were decoded by Brice Dudout (Oct 2026); the June 1917 ones are open.'),
    'reserva12': (DECIPH, 'complete', 'Xavier de Salas printed a full decipherment in 1931 (Estudis Universitaris Catalans 16); '
                  'it was found and checked against the image.'),
    'beale': (NA, 'n/a', 'Beale Paper no. 1 is judged a fabrication; a book-cipher scan over Project Gutenberg found no key text.'),
    'goldbar': (NA, 'n/a', 'The letters are almost exactly ten of each kind, a sign of a design, not a message.'),
    'voynich': (NOT, 'none', 'Plain or simply enciphered European languages were tested and excluded; no reading.'),
}
# pages that report several targets, each with its own profile (the badge takes the first method in METHODS order)
PAGE_PROFILES = {'karolyi1705': ['karolyi1705', 'bercsenyi1704', 'karolyislip1704', 'bercsenyi1710'], 'monluc1573': ['monluc1573', 'monluc1573b'], 'filipinas1897': ['filipinas1897', 'filipinas1897civil', 'filipinas1897civil/nuevaecija1888', 'filipinas1897civil/clave17'], 'koreatelegrams1892': ['dun1892', 'allen1896', 'bostwick1897', 'meserve1900'], 'colombia1824': ['colombia1824', 'revenga1822'], 'ahsedena1914': ['ahsedena1914', 'arrieta1917', 'chihuahua1911', 'escudero1911', 'llorente1912', 'seguin1917'], 'desturler1797b': ['desturler1797b', 'desturler1797'], 'curiel1578': ['curiel1578', 'mendoza1578', 'mendoza1579'], 'sforza1597letters': ['r5419', 'r5438', 'r5454'], 'romerovargas1876': ['romerovargas1876', 'altamirano1876', 'queretaro1876', 'revueltas1876feb', 'lopeznava1876', 'benites1876', 'escobedo1876apr'], 'printedciphers': ['westrope1655', 'talbot1655', 'wake1619', 'antraigues1797', 'mazzini1844lamberti'], 'piccolo1909': ['piccolo1909', 'piccolo1907'], 'pagni1543': ['pagni1543', 'dovizi1513'], 'karlshamn1881': ['karlshamn1881', 'kristianstad1887'], 'delegat1920': ['delegat1920', 'svoboda1920'], 'calles1923': ['vazquez1923no937', 'garrido1923'], 'walker1865': ['walker1865', 'buckner1863kentucky'], 'rome1455': ['rome1455', 'angelussimonetta'], 'nyherald1875': ['nyherald1875', 'nyherald1873alixe', 'nyherald1879', 'grenada1898', 'clarksburg1911', 'nyherald1869', 'chicagotribune1871', 'ageherald1919'], 'neri1872': ['neri1872', 'cristo1875', 'ortizmonasterio1879', 'carbo1883', 'gomezportugal1870', 'herrera1871'], 'morningpost1892redlight': ['morningpost1892redlight', 'northstar1892cloisters'], 'limantour1894': ['limantour1894', 'limantour1893'], 'kosa1920': ['kosa1920', 'kuzniec1920', 'koncessija1920', 'kursk1920', 'kniga1920', 'groza1920', 'krym1920', 'krym1920no876'], 'koelnische1887': ['koelnische1887', 'dusseldorf1877', 'aachen1870', 'bonn1885', 'eveline1872', 'koelnische1887par'], 'koelnische1861marie': ['koelnische1861marie', 'koelnische1857abc', 'koelnische1873', 'koelnische1875'], 'koelnische1856': ['koelnische1856', 'koelnische1857dec', 'koelnische1858', 'koelnische1858pwm', 'koelnische1860', 'koelnische1866herzima', 'koelnische1870', 'koelnische1889', 'koelnische1902'], 'elliberal1908': ['elliberal1908', 'elliberal1910fb', 'elliberal1909', 'alreves1908', 'micape1913', 'pepillo1913', 'elliberal1910maria', 'elliberal1910currita'], 'cotta1453': ['cotta1453', 'cotta1453d'], 'ceballos1876nov': ['ceballos1876nov', 'jalisco1876', 'ramos1876', 'ceballos1876feb', 'regules1876', 'carbo1876', 'acosta1876', 'pina1876', 'ceballos1875'], 'carrillo1876mar': ['carrillo1876mar', 'carrillo1876dur', 'martinez1876b'], 'brederode1605': ['brederode1605', 'brederode1621', 'brederode1620'], 'bergh1572': ['bergh1572', 'tassis1568', 'orangehesse1568', 'cambrai1563', 'nassauionas1583'], 'sovcode1920': ['sovcode-jun1920', 'sovcode-aug1920', 'station10ath1920'], 'klub1920': ['klub1920', 'kommunist1920no15'], 'saale1891': ['saale1891', 'merkur1864', 'hallesches1868', 'duesseldorf1871', 'aachener1888', 'muenster1891'], 'roselwien1877': ['roselwien1877', 'sympathiewien1878'], 'romano1880': ['romano1880', 'gonzalez1880b'], 'montesinos1879': ['montesinos1879', 'santibanez1880'], 'lencastre1553': ['lencastre1553', 'silva1552'], 'koelnische1846': ['koelnische1846', 'koelnische1855', 'koelnische1857', 'koelnische1861', 'koelnische1866', 'koelnische1868r'], 'gayon1878': ['gayon1878', 'guzman1879'], 'wardept1872': ['wardept1872', 'schofield1863'], 'reynolds1877': ['reynolds1877', 'nfish1875', 'carleton1862'], 'miramont1890a': ['miramont1890a', 'miramont1890b', 'antigoneprag1887'], 'koelnische1859': ['koelnische1859', 'koelnische1865', 'koelnische1868', 'saale1878'], 'dwwien1913': ['dwwien1913', 'clara1876', 'wintermaerchen1885', 'sh11wien1906', 'pariswien1913'], 'cgm399': ['cgm399', 'germqu8', 'vatlat3102', 'pallat1329'], 'bongars1594': ['bongars1594', 'sancy1595', 'beaumont1603', 'villeroy1604'], 'boercolumns1901': ['carnarvon1901', 'edenburg1900'], 'beauregard1862': ['beauregard1862', 'manigault1863'], 'standard1878': ['bristoltimes1864', 'dailytelegraph1877flora', 'dailytelegraph1877zz', 'standard1878cyril', 'standard1885noel', 'manchester1885schofield', 'standard1887dauntless', 'standard1889fourteen', 'standard1889hindostan', 'standard1890sdof', 'standard1890una', 'standard1890zit', 'standard1891feb23', 'standard1891una', 'standard1892nov1', 'standard1892dec19', 'standard1893july6', 'morningpost1896pig', 'standard1899string', 'standard1899internos', 'standard1900junior', 'standard1900oct', 'standard1900may', 'standard1900rmy', 'standard1889aggie', 'standard1891bara', 'eveningstandard1902einna', 'standard1880observer', 'standard1887amy', 'standard1899tt'], 'sobol1921': ['sobol1921', 'zemla1921', 'berzin1921', 'kharkov1921', 'spartak1921', 'odessa1921', 'proletarij1921', 'sevastopol1922no173'], 'sinaigr123': ['sinaigr123', 'sinaigr1106', 'sinaigr151', 'sinaigr712', 'sinaigr817', 'matenadaran9758', 'methodius1647', 'praed175', 'clm28642', 'basel1365', 'egloff1519', 'mainz1330', 'zwiefalten1160', 'balasan1833', 'ghunkianos1786', 'mineja1650'], 'sfchronicle1892': ['sfchronicle1892', 'nyherald1874dc'], 'prager1910': ['prager1910', 'prager1909b', 'prager1911', 'siebengebirge1877'], 'nieuws1893': ['nieuws1893', 'rotterdam1891', 'rotterdam1896', 'winschoten1878', 'winschoten1878red'], 'musty1864': ['musty1864', 'mcintosh1864'], 'escobedo1869div3': ['escobedo1869div3', 'escobedo1869div3b'], 'aragon1676': ['aragon1676', 'aragon1675swap', 'aragon1677b558'], 'dodieu1528': ['dodieu1528', 'haslang1742', 'sforza1496_r5490', 'valcke1601', 'montholon1589', 'calkoen1752'], 'cameron1876': ['cameron1876sc', 'cameron1876la'], 'lizaso1937': ['lizaso1937', 'bayonne1937'], 'aznar1910': ['aznar1910', 'ahumada1910', 'bravo1910', 'castello1910', 'dehesa1910', 'delvalle1910', 'luque1910', 'martinez1910', 'mier1910', 'pimentel1910', 'ruiz1910', 'trevino1910', 'escandon1910', 'sardaneta1910'], 'maderotelegrams1911': ['ernestorafael1911', 'villarreal1911', 'salvadormadero1911', 'rafaelhernandez1911', 'aguilar1911', 'patoni1911'], 'galvan1880': ['galvan1880', 'tolentino1879', 'gonzalez1880'], 'cuellar1879': ['cuellar1879', 'espana1879'], 'cravioto1879': ['cravioto1879', 'orellana1880', 'caamano1880'], 'gaxiola1921': ['gaxiola1921', 'gaxiola1921b'], 'villarreal1914': ['villarreal1914', 'valdes1916'], 'martinez1918': ['martinez1918', 'martinez1918b', 'martinez1918c'], 'guerra1932': ['escobar1929no225', 'escobar1929no287', 'martinezruiz1932', 'vilchis1932', 'quiroga1932'], 'vatican': ['vatican5'], 'rocha1871': ['rocha1871apr', 'rocha1871jun'], 'larranaga1869': ['larranaga1869', 'monroy1869'], 'hernandez1876': ['hernandez1876', 'ortega1876'], 'cuellar1877': ['cuellar1877', 'pena1879', 'trias1879', 'aguirre1880', 'valle1880', 'sotomayor1879', 'almaraz1880', 'valdes1882'], 'reyes1901': ['reyes1901', 'neri1879'], 'garcia1873': ['garcia1873', 'rocha1873', 'corona1873', 'ceballos1873', 'garciaguerra1871', 'corona1873aug', 'altamirano1873'], 'delahuerta1924no477': ['delahuerta1924no477', 'delahuerta1924no407'], 'vicario1813': ['vicario1813', 'vicario1813b'], 'upa1945': ['kuk_fedun_1950', 'sambir_prop_1948', 'stanislaviv1945_154', 'halaida1945', 'monomakh1948', 'koniukhy1951'], 'condestable1675': ['condestable1675', 'monterrey1674', 'monterrey1675', 'falces1678'], 'tolentino1875b': ['tolentino1875b', 'tolentino1875'], 'mierteran1878': ['mierteran1878', 'mierteran1879', 'tolentino1878'], 'hill1894': ['hill1894', 'hill1893b'], 'escudero1878': ['escudero1878', 'marquez1879'], 'solnze1921c3': ['solnze1921c3', 'berzin1921no515'], 'blackseal1874': ['blackseal1874aug', 'blackseal1874sep'], 'morelia1878': ['morelia1878', 'bonilla1879', 'tamaulipas1882'], 'guerrero1920': ['noriega1920', 'rubio1920', 'perez1920'], 'ernst1534': ['ernst1534', 'kassel1534', 'ernst1539'], 'gonzalez1919_states': ['gonzalez1919_sonora', 'gonzalez1919_veracruz', 'gonzalez1919_durango', 'gonzalez1919_tabasco']}
