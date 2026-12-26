"""Apply key.tsv to transcription.txt. {x} = value inferred from these letters or probable; . = no value."""
import csv, os, re
H=os.path.dirname(os.path.abspath(__file__))
K={r['group']:r for r in csv.DictReader(open(os.path.join(H,'key.tsv'),encoding='utf-8'),delimiter='\t')}
def one(m):
    out=''
    for n in m.group(0).split():
        r=K.get(n)
        if int(n)>=100: out+=f" [{n} {r['value']}] " if r else f' [{n}] '
        elif not r: out+='.'
        else: out+=r['value'] if r['tier'].startswith('gloss') else '{'+r['value']+'}'
    return '<<'+re.sub(' +',' ',out).strip()+'>>'
with open(os.path.join(H,'decryption.txt'),'w',encoding='utf-8') as f:
    for l in open(os.path.join(H,'transcription.txt'),encoding='utf-8'):
        if l.startswith('=='): f.write(l)
        elif not l.startswith('#'): f.write(re.sub(r'\d+(?: \d+)*',one,l))
