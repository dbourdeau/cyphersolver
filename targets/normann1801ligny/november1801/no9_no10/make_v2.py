"""Applies corrections.tsv to the prepared frozen copies, and puts the mark of the words in clear into English ({clair: becomes {clear:). usage, from this folder: python3 make_v2.py"""
import csv
R=list(csv.DictReader(open('corrections.tsv',encoding='utf8'),delimiter='\t'))
for t in ('no9','piece40','no10'):
    s=open(f'frozen/prepared_{t}.txt',encoding='utf8').read()
    for r in R:
        if r['text']==t:
            assert s.count(r['first_copy'])==1 or r['first_copy'].startswith('arp'),r
            s=s.replace(r['first_copy'],r['version_2'])
    open(f'cipher_{t}_v2.txt','w',encoding='utf8').write(s.replace('{clair:','{clear:'))
print(len(R),'corrections')
