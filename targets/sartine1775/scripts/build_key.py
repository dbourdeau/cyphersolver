"""Build the training key from the aligned training paragraphs (14 Aug 1775 P1-P7): majority value per group,
then the lead agent's corrections of alignment-boundary errors (each read from the alignment context; listed here).
Groups with an uncertain digit (? or x) are left out. Usage: python3 -I build_key.py table.tsv out.tsv"""
import sys
OVR = {'10': 'appris', '26': 'royaume', '16': 'parceque', '115': 'articles', '93': 'entre', '225': 'roy', '295': 'celui',
 '24': 'autres', '66': 'quil', '338': 'pretend', '329': 'iss', '348': 'instru', '469': 'etre', '571': 'majeste',
 '662': 'toujours', '445': 'beaucoup', '651': 'espagnol', '676': 'francois', '607': 'des', '12': 'et', '9': 'e',
 '17': 'a', '22': 'ne', '108': 'l', '165': 'pre', '227': 'eux', '275': 'du', '272': 'capne', '281': 'les', '294': 're',
 '361': 'le', '503': 'se', '545': 'te', '548': 'd', '578': 'il', '598': 'oient', '600': 'sans', '283': 'roi', '609': 't',
 '594': 'avoi', '670': 'si', '539': 'leur', '616': 'zele', '494': 'cour', '674': 'age', '31': 'z', '21': 'i', '144': 'gne',
 '113': 'ment', '147': 'ent', '459': 'ier', '122': 'er', '551': 'fi', '154': 'tir', '168': 'arm', '178': 'ou', '360': 'avec',
 '269': 'ches', '80': 'princip', '143': 'es', '148': 'celle', '351': 'dans', '198': 'cha', '470': 'ge', '340': 'da',
 '123': 'ta', '61': 'na', '465': 'n', '395': 'nt', '331': 'ex', '393': 'fait', '55': 'circonstance', '102': 'if',
 '142': 'interes', '398': 'in', '413': 'ent', '109': 'qui', '197': 'tout', '169': 'une', '599': None}
DROP = {'39', '50?2', '12x', '35x', '1x', '3x6', '449?', '421?', '6?27', '539?'}
key = {}
for line in open(sys.argv[1]):
    g, v = line.rstrip('\n').split('\t'); key[g] = v.split()[0].rsplit(':', 1)[0]
for g, v in OVR.items():
    if v is None: key.pop(g, None)
    elif g in key: key[g] = v
for g in list(key):
    if g in DROP or '?' in g or 'x' in g: key.pop(g)
with open(sys.argv[2], 'w') as fo:
    fo.write('# Training key, Sartine-La Vallee code 1774-75, built ONLY from 14 Aug 1775 paragraphs 1-7 (settled transcription)\n')
    fo.write('# against the period decipherment (22PO/A/6 ff.158r-159r). group<TAB>value. Frozen before the held-out test.\n')
    for g in sorted(key, key=int): fo.write(f'{g}\t{key[g]}\n')
print(len(key), 'groups')
