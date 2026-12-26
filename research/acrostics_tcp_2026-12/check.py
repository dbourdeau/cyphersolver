"""Rebuild the three acrostics from the TCP files. Usage: python check.py <folder with A19156.xml A19848.xml A00663.xml>
Files: https://github.com/textcreationpartnership/<id>. I/J and U/V are one letter. Nothing is left out or changed."""
import pathlib, re, sys
def lines(p):
    out = []
    for m in re.finditer(r'<l\b[^>]*>(.*?)</l>', p.read_text(encoding='utf-8'), re.S):
        t = re.sub(r'<note.*?</note>', '', m[1], flags=re.S)
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip()
        if t: out.append(t)
    return out
WANT = {'A19156': 'IANEWESTANDIOHNCVRWINARCANDIDAANDCORAVIN',
        'A19848': 'MIBRINGINGVPHATHBININCOVRTWHERENAVGHTISAWEBVTVAINDISPORT',
        'A00663': 'HENRIETHOMASEDWARDIANEERSVSANNIOHANNESFORDESALLL'}
for a, w in WANT.items():
    L = lines(pathlib.Path(sys.argv[1]) / f'{a}.xml')
    s = ''.join((re.search(r'[A-Za-z]', t) or ['?'])[0].upper() for t in L).replace('J', 'I').replace('U', 'V')
    print(a, len(L), 'lines;', len(w), 'letters; found', s.count(w), 'time(s)')
