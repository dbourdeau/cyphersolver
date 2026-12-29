"""Apply key.tsv to tokens.tsv and count. A code word counts as read when the key gives it, or (a clerk's slip) when the translation of the time gives it."""
import csv,pathlib
H=pathlib.Path(__file__).resolve().parent
rd=lambda n:list(csv.DictReader(open(H/n,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
K={k['canonical_ct']:k for k in rd('key.tsv')}
cb=sorted((k for k in K.values() if k['layer']=='codebook_a'),key=lambda k:k['canonical_ct'])
pt=[k['canonical_pt'] for k in cb]
print(len(cb),'dictionary words; meanings in the same alphabetical order:',pt==sorted(pt))
tot=[0,0,0]
for m in ('msg1_may12','msg2_may28','msg3_may29'):
    c=[x for x in rd('tokens.tsv') if x['message_id']==m and not x['status'].startswith('clear')]
    ex=sum(x['status']=='exact' and 'unidentified' not in K[x['key_ct']]['canonical_pt'] for x in c)
    sl=sum(x['status']!='exact' for x in c)
    print(m,'cipher words',len(c),'exact',ex,'slips read by the translation',sl,'open',len(c)-ex-sl)
    tot=[a+b for a,b in zip(tot,(len(c),ex,sl))]
print('total',tot[0],'read',tot[1]+tot[2])
