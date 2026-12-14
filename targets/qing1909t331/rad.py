import csv,os
H=os.path.dirname(os.path.abspath(__file__))
RS={}
for line in open(os.path.join(H,'unihan','Unihan_IRGSources.txt'),encoding='utf8'):
    if '\tkRSUnicode\t' in line:
        cp,_,v=line.rstrip('\n').split('\t'); c=chr(int(cp[2:],16))
        r,s=v.split()[0].split('.'); RS[c]=(int(r.rstrip("'").rstrip("'")),int(s))
tw={r['code']:r['character'] for r in csv.DictReader(open(os.path.join(H,'..','sunyatsen','tw.csv'),encoding='utf-8'))}
def key(c): r=RS.get(c); return r[0]*100+r[1] if r else None
