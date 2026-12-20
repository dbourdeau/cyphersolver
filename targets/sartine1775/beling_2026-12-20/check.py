"""Reconstruct the December 20 supplement from the filed edition without writing to the original.
Run with python3 -IB check.py. --write rebuilds just the supplement outputs.
"""
import csv
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
D = HERE.parent
sys.path[:0] = [str(D), str(D.parents[1]/'docs')]
import replay
import _replay


def read(filename):
    return (D/filename).read_text(encoding='utf-8')


def emit(filename, text):
    f = HERE/filename
    if '--write' in sys.argv:
        f.write_text(text, encoding='utf-8')
    if f.read_text(encoding='utf-8') != text:
        raise ValueError(f'{f.name} differs from inputs')


def rows(path):
    for line in read(path).splitlines():
        if line[:1].isdigit():
            yield line.split('\t')


def alter(text, changes):
    for old, new in changes:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text


base = {g: (v,n) for g,v,n in rows('key/key_v3.tsv')}
blind = {r['code']: r['blind'] for r in csv.DictReader(read(HERE/'blind.tsv').splitlines(),delimiter='\t')}
assert len(blind)==76
print('Independent masked proposals matching v3:', sum(base[g][0]==v for g,v in blind.items()),'of',len(blind))
k = dict(base)
k['170'] = ('mon', '1762 f.139v.15 and decipherment f.141r.18, montrer. Also 1775 f.144r.10.')
k['183'] = ('tr','inferred-probable: detrvire and montrient. Spelling and slash unresolved.')
k['442'] = ('jo','inferred-probable: cy-jointe and Castejon. No clerk pair.')
kt = '# group\tvalue\tsource\n'+''.join(f'{g}\t{k[g][0]}\t{k[g][1]}\n' for g in sorted(k,key=int))
emit('key.tsv',kt)
fixes={('f143r.9',8):('361','341'),('f147r.14',5):('2x7','237')}
orig = read('transcriptions/1775-06-26_cipher_settled.txt')
ct, values, dots, by_code, missed = [], [], [], [], Counter()
def group(t):
    return re.split(r'[_{]', t, maxsplit=1)[0]


def transcribe(line):
    if not re.match(r'^f\d+[rv]\.\d+\s',line):
        return line
    left, sep, right=line.partition('  #')
    lab,*tokens=left.split()
    dec=[]
    for j,t in enumerate(tokens,1):
        if '{struck}' in t:
            continue
        if (lab,j) in fixes:
            before,after=fixes[lab,j]
            assert t==before
            t=tokens[j-1]=after
        g=group(t)
        val=k.get(g,('?',))[0]
        dec.append(('['+g+']') if val=='?' else '·' if val=='0' else val)
        if val=='?':
            missed[g]+=1
        v='['+replay.SHORTENED[t]+']' if t in replay.SHORTENED else '-' if val=='0' else val
        values.append(g+'\t'+v)
        by_code.append((lab,j,t,g,v))
    dots.append(lab+' '+'.'.join(dec))
    return ' '.join([lab]+tokens)+sep+right


ct=[transcribe(l) for l in orig.splitlines()]
emit('cipher.txt','# December 20 copy. Only f143r.9.8 and f147r.14.5 change. Earlier comments retained.\n'+'\n'.join(ct)+'\n')
emit('decode.txt','# Full key values before applying the five shortened tokens. See values.tsv for the reading.\n'+'\n'.join(dots)+'\n')
emit('values.tsv','# model: fr-1750-nospace\n# key.tsv and cipher.txt, with the three shortenings in replay.py\n'+'\n'.join(values)+'\n')
assert len(values)==3078
print('Groups lacking values:',len(missed),'distinct,',sum(missed.values()),'occurrences')
fr=alter(read('reading_fr_diplomatic.md'),[
 ('with key v3','with the 20 December key'),
 ('](june1775_collation.tsv)','](../june1775_collation.tsv)'),
 ('](june1775_reading_notes.md)','](../june1775_reading_notes.md)'),
 ('dé[183]vire (?)','détrvire (p)'),
 ('Calete[442]n (?)','Castejon (p)'),
 ('cy-[442]inte','cy-jointe (p)'),
 ('êtrer (p)','montrer'),
 ('Espagnols ee[183]ient (p)','Espagnol se montrient (p)'),
 ('pas [le] suposer','pas le suposer'),
 ('apport[2x7]sies','apportassies')])
en=alter(read('reading_en_diplomatic.md'),[
 ('de[183]vire (?)','destroying (p)'),
 ('Ca[le]te[442]n (?)','Castejón (p)'),
 ('which the cipher does not spell (see NOTES)','whose name still depends on 442 = jo'),
 ('be (p) an untimely fear','show misplaced fear'),
 ('from the enclosed copy','from the enclosed (p) copy'),
 ('if the Spaniards established\n(p) themselves','if the Spaniards showed\n(p) themselves')])
en=en.replace('](june1775_','](../june1775_').replace('](reading_fr_','](reading_fr_')
# Attached punctuation would make the strict counter count the doubt marker as a word.
fr = fr.replace(' (?),', ', (?)')
emit('reading_fr_diplomatic.md',fr)
en=en[:en.index('Translation by an AI agent')] + """The December 20 supplement updates
the December 10 translation and December 12 diplomatic edition. See the parent folder for credits.
The notes here supersede the earlier proposals for paragraphs 1, 6, 8, 9, 10 and 11.

""" + en[en.index('## First cipher run'):]
en=en.replace('183, 626\nand 434 are unread.', '183 is tentative. 626\nand 434 remain unread.')
emit('reading_en_diplomatic.md',en)
probable=','.join(g for g,(_,source) in k.items() if source.startswith('inferred-probable'))
run=subprocess.run([sys.executable,'-IB',str(D/'scripts/count_words.py'),str(HERE/'reading_fr_diplomatic.md'),
                    str(HERE/'values.tsv'),'--holes',probable],check=True,text=True,capture_output=True)
print(run.stdout.strip())
# Use the same comparison engine as the parent without changing the filed adapter.
replay.SOURCES.update(key=str(HERE/'key.tsv'),transcription=str(HERE/'cipher.txt'),reading=str(HERE/'reading_fr_diplomatic.md'))
target=replay.reading(replay.SOURCES['reading'])
tot=Counter()
for lab,units in replay.mechanical():
    diffs,counts,_,_=_replay.compare(lab,units,target[lab],{},False)
    tot.update(counts)
    for row in diffs:
        if row[-1] in ('silent','dropped') or (row[-1]=='added' and not row[-2].startswith('[')):
            raise ValueError(row)
print('Supplement replay:',dict(tot))
assert run.stdout.split()[1:6:2] == ['1842','153','1689']
# Index all exceptions, including plain occurrences of codes with a subscript.
wanted={group(t) for _,_,t,_,_ in by_code if re.search(r'_\d',t)}
wanted.update('125 507 509 264 385 345 567 591 183 442 355 188 170 349'.split())
lines=['place\tgroup\toutput\tcontext (three tokens either side)']
for i,(lab,j,t,g,v) in enumerate(by_code):
    if g in wanted or g in missed:
        around=' '.join(r[-1] if z!=i else '<'+r[-1]+'>' for z,r in enumerate(by_code[max(0,i-3):i+4],max(0,i-3)))
        lines.append(f'{lab}.{j}\t{t}\t{v}\t{around}')
emit('contexts.tsv','\n'.join(lines)+'\n')

