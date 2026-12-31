"""Rebuild the 30 December supplement from the 27 December supplement, which is not changed, and count it.

python3 -IB check.py             verify every generated file and print the counts
python3 -IB check.py --write     write them again
"""
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
D = HERE.parent
BASE = D / 'supplement_2026-12-27'
CIPHER = D / 'supplement_2026-12-24/cipher.txt'
sys.path[:0] = [str(D)]
import replay

S = 'inferred-sure: '
J, V, M = 'June 1775 ', 'Valliere 1767 ', '15 May 1758 '
NEW = {
    '44': ('cri', S + J + 'f. 138v.5 "sa-cri-fier"; ' + V + '"re-cri-e", "pres-cri-vant"'),
    '88': ('méditerranée', S + J + 'f. 138r.5 "dans la mediterranee"; ' + V + 'three places'),
    '152': ('désire', S + J + 'f. 138r.9, uncut; the cut 152_/ was sure already ("desiroit"); ' + V + '"desirer", "desister"'),
    '177': ('ceux', S + J + 'f. 138v.3 and f. 146r.17 "ceux qui"; ' + V + 'six places'),
    '317': ('vo', S + J + 'f. 146r.13 and f. 146v.5 "de-vo-ns"; ' + V + '"des-a-vo-u-er"; was probable'),
    '345': ('pendant', S + J + 'f. 145r.7 "pendant le tems"; pen is the cut of four letters (345_4, 1762 and 1758)'),
    '345_4': ('pen', 'witnessed-1762; 4-letter cut of 345 = pendant ("pen-soit" 1762, "pen-se" 1758)'),
    '350': ('ja', S + J + 'f. 140v.6 "j\'a-jou-te-ray"; ' + V + '"ja-mais", "Ja-maique"'),
    '359': ('irs', S + J + '"compto-irs" twice; ' + V + '"recour-ir" (one letter off); was probable'),
    '377': ('navigation', S + 'period decipherment of 1765 "navig-uer" = 377/5 122; ' + J + 'f. 138r.4; ' + V + 'four places'),
    '392': ('amie', S + J + 'f. 147v.7 "nation amie"; ' + V + '"ami-ca-l" (one letter off)'),
    '422': ('long', S + J + 'f. 143v.9 "seroit long"; ' + V + '"l\'on" (one letter off)'),
    '422_/': ('lon', '1-letter cut of 422 = long; June f. 145r.1 "se-lon"'),
    '442': ('jo', S + J + '"cy-jo-in-te", "Caste-jo-n"; ' + V + '"j\'ose" = 442 503; was probable'),
    '542': ('nos', S + J + 'f. 146r.1 "nos capitaines"; ' + M + '"dans nos ports"; ' + V + 'three places before a plural'),
    '565': ('sçavoir', S + 'Massiac 12 June 1758 f. 91r "sçavoir l\'impression"; ' + V + '565/3 "sçav-roit"; not in June 1775'),
    '568': ('at', S + J + '"at-taqué", "at-taqueront"; ' + V + '"change-at" three times'),
    '572': ('fo', S + J + 'f. 141r.17 "fo-y"; ' + V + '"fo-urnissent"'),
    '663': ('droit', S + J + '"vou-droit", "enten-droit"; ' + M + '"revien-droit"'),
}


def read(path):
    return Path(path).read_text(encoding='utf-8')


def emit(name, text):
    f = HERE / name
    if '--write' in sys.argv:
        f.write_text(text, encoding='utf-8', newline='\n')
    if read(f) != text:
        raise SystemExit(f'{name} differs from its inputs')


def alter(text, changes):
    for old, new in changes:
        if text.count(old) != 1:
            raise SystemExit(f'not found exactly once ({text.count(old)}): {old}')
        text = text.replace(old, new)
    return text


def base(t):
    return re.split(r'[_{]', t, maxsplit=1)[0]


old = {r.split('\t')[0]: r.split('\t')[1:] for r in read(BASE / 'key.tsv').splitlines() if r[:1].isdigit()}
for g in set(NEW) & set(old):
    if g != '345' and old[g][0] != NEW[g][0]:
        raise SystemExit(f'{g} changes a value: {old[g][0]}')
key = {**old, **{g: list(v) for g, v in NEW.items()}}
emit('key.tsv', '# group\tvalue\tsource\n' + ''.join(
    '\t'.join([g] + key[g]) + '\n' for g in sorted(key, key=lambda x: (int(base(x)), x))))

stream, dots, open_groups = [], [], []
for line in read(CIPHER).splitlines():
    if not re.match(r'^f\d+[rv]\.\d+\s', line):
        continue
    label, *tokens = line.partition('  #')[0].split()
    row = []
    for t in tokens:
        if '{struck}' in t:
            continue
        v = replay.SHORTENED.get(t) or (key.get(t) or key.get(base(t)) or [None])[0]
        if v is None:
            open_groups.append(base(t))
        shown = '?' if v is None else '-' if v == '0' else f'[{v}]' if t in replay.SHORTENED else v
        row.append('[' + base(t) + ']' if v is None else '·' if v == '0' else v)
        stream.append([base(t), shown])
        for seq, (i, alt) in replay.COMBINATIONS.items():
            if tuple(x[0] for x in stream[-len(seq):]) == seq:
                stream[i - len(seq)][1] = alt
    dots.append(label + ' ' + '.'.join(row))
emit('decode.txt', '# Decoded line-by-line values applying key.tsv and replay.py shortenings to ../supplement_2026-12-24/cipher.txt.\n'
     + '\n'.join(dots) + '\n')
emit('values.tsv', '# model: fr-1750-nospace\n# key.tsv applied to ../supplement_2026-12-24/cipher.txt\n'
     + ''.join(f'{g}\t{v}\n' for g, v in stream))

fr = read(BASE / 'reading_fr_diplomatic.md')
for p in ('de Castejon', 'cy-jointe', 'devons', 'comptoirs'):
    fr = fr.replace(p + ' (p)', p)
emit('reading_fr_diplomatic.md', alter(fr, [
    ('with the 27 December key', 'with the 30 December key'),
    ("l'étendue de notre [377]", "l'étendue de notre navigation"),
    ('dans la [88].', 'dans la Méditerranée.'),
    ("je l'auroi [152];", "je l'auroi désire;"),
    ('officier et [177] qui', 'officier et ceux qui'),
    ('sa[44]fier', 'sacrifier'),
    ('vou[663] encore', 'voudroit encore'),
    ('[350] jouteray (?)', "j'ajouteray"),
    ('[568]taqué Melille', 'attaqué Melille'),
    ('la [572] y des', 'la foy des'),
    ("n'enten[663] à", "n'entendroit à"),
    ('seroit [422],', 'seroit long,'),
    ('se[422] les', 'selon les'),
    ('employée pen le', 'employée pendant le'),
    ('et [542]\ncapne', 'et nos\ncapne'),
    ('il [568]taqueront', 'il attaqueront'),
    ('que [177] qui', 'que ceux qui'),
    ('nation [392],', 'nation amie,'),
]))
en = read(BASE / 'reading_en_diplomatic.md').replace('counters (p)', 'counters').replace('we must (p)', 'we must')
en = en.replace('Castejón (p)', 'Castejón').replace('enclosed (p) copy', 'enclosed copy')
emit('reading_en_diplomatic.md', alter(en, [
    ('The December 27 supplement updates\nthe December 24 and 20 supplements',
     'The December 30 supplement updates\nthe December 27, 24 and 20 supplements'),
    ('extent of our [377] and of\nour [623] in the [88].', 'extent of our navigation and of\nour [623] in the Mediterranean.'),
    ('*Note: probably "our trade" and "our navigation" in "the Mediterranean"; unread.*', '*Note: 623 is probably "our trade"; unread.*'),
    ('as I would have [152];', 'as I would have wished;'),
    ('\n[177] who have', '\nthose who have'),
    ('had to sa[44]fice (?) some', 'had to sacrifice some'),
    ('are guesses for\nthe unread ending of princip- and the unread group 44.', 'is a guess for\nthe unread ending of princip-.'),
    ('without s) and "sacrifice"', 'without s)'),
    ('this prince vou[663] further to require', 'this prince would further require'),
    ('[350] [I shall even add] (?) that', 'I shall even add that'),
    ('the cipher has jouteray, with a first-person ending; ', ''),
    ('against the [572] y of the [437]le', 'against the faith of the [437]le'),
    ('"against the faith of the treaties (?)"', '"of the treaties (?)"'),
    ('will listen to no proposal', 'would listen to no proposal'),
    (', whose name still depends on 442 = jo.*', '.*'),
    ('their armament would be [422], and', 'their armament would take long, and'),
    ('"to secure the French"; "would be useless"; ', '"to secure the French"; '),
    ('[according to] circumstances', 'according to circumstances'),
    ('employed pen[ding] the time', 'employed during the time'),
    ('"the particular orders"; "during all the\ntime"; ', '"the particular orders"; '),
    ('and [542] captains', 'and our captains'),
    ('"the measures"; "on their account"; "these captains";', '"the measures"; "on their account";'),
    ('rather than [177] which', 'rather than those which'),
    ('to any [392] nation', 'to any friendly nation'),
    ('"munitions (?)"; "any friendly (?) nation"; ', '"munitions (?)"; '),
]))

print('groups without a value:', len(set(open_groups)), 'distinct,', len(open_groups), 'places')
probable = ','.join(g for g, v in key.items() if v[1].startswith('inferred-probable'))
print(subprocess.run([sys.executable, '-IB', '-X', 'utf8', str(D / 'scripts/count_words.py'), str(HERE / 'reading_fr_diplomatic.md'),
                      str(HERE / 'values.tsv'), '--holes', probable] + (['--list'] if '--list' in sys.argv else []),
                     check=True, text=True, encoding='utf-8', capture_output=True).stdout.strip())
