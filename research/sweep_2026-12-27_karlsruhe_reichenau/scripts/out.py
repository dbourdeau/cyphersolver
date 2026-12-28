"""out.py last_sheet_viewed : books_seen.tsv from get.log, sheets/done.txt and notes.tsv"""
import re,sys,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); O=sys.argv[2]
v=open('sheets/done.txt').read().split()[:4*(int(sys.argv[1])+1)]
rid={}
for l in open('get.log',encoding='utf8',errors='replace'):
    m=re.match(r'(\d+) (\d+) (\S+) \d+ ',l)
    if m: rid[m.group(3)]=(m.group(2),m.group(1))
notes=dict(l.rstrip('\n').split('\t') for l in open('notes.tsv',encoding='utf8') if '\t' in l)
B={}
for f in v:
    m=re.match(r'(\d+)_(.+)__(\d+)_(.+)\.jpg',f); B.setdefault(m.group(2),(m.group(1),[]))[1].append(m.group(4))
with open(O+'/books_seen.tsv','w',encoding='utf8',newline='\n') as h:
    h.write('shelfmark\trecord id\tsite year\tpages seen\tnote\n')
    for b,(y,p) in B.items(): h.write('\t'.join([b.replace('_',' ').replace('Aug perg','Aug. perg.'),rid.get(b,('?',))[0],y,', '.join(sorted(set(p),key=p.index)),notes.get(b,'nothing')])+'\n')
print(len(B),'books',len(v),'pages')
