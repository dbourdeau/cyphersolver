"""settle_clearG.py: clear text of the G pages from H/words (reader H, blind, stamped 22 Dec 00:35:34 GMT) and K (blind, stamped 00:45:23 GMT),
collated in clearG/. Spacing of abbreviations takes H's form; the places below were looked at on the frame (22 Dec 2026, Claude Opus 5.5); the rest
stay «H|K». Writes clearG_settled/ and clearG_settled/PLACES.tsv."""
import re,os,glob,csv
D={('0052R','ves','vez'):'ves',('0052R','gross','gros'):'gross',('0052R','promettes','promettez'):'promettes',('0052R','nous','vous'):'nous',
   ('0052R',"n'omettres","n'omettrez"):"n'omettres",('0050R','se','le'):'«se|le»',('0050R','est un,','celui,'):'celuy,',('0051R','[?des]','de'):'de',
   ('0064L','conviens;','couriers;'):'«conviens;|couriers;»',('0063R','asser','assez'):'«asser|assez»',('0051L','','la'):'la',('0047L','[del: [?]] #',''):'[del: [?]] #',
   ('0052R','NB',''):'NB',('0063R','4.) NB.','N3.'):'NB.',('0051R','','[del:'):''}
LOOK={('0051R','','[del:'),('0050R','est un,','celui,'),('0052R','ves','vez'),('0052R','gross','gros'),('0052R','promettes','promettez'),('0052R','nous','vous'),("0052R","n'omettres","n'omettrez"),
      ('0050R','se','le'),('0051R','[?des]','de'),('0064L','conviens;','couriers;'),('0063R','asser','assez')}
def sq(s): return re.sub(r'[\s.:]','',s.lower())
os.makedirs('clearG_settled',exist_ok=True); L=[]
for f in sorted(glob.glob('clearG/0*.tsv')):
    p=os.path.basename(f)[:5]; pg=os.path.basename(f)[:-4]; out=['page\tline\ttext']
    for r in csv.DictReader(open(f),delimiter='\t',quoting=csv.QUOTE_NONE):
        def fix(m):
            a,h=m[1],m[2]
            if (p,a,h) in D: v=D[(p,a,h)]; L.append((pg,r['line'],a,h,v,'looked at on the frame' if (p,a,h) in LOOK else 'both readers have it (superscript or margin)')); return v
            if sq(a)==sq(h) or sq(a.replace("'",''))==sq(h.replace("'",'')): return a
            L.append((pg,r['line'],a,h,'«'+a+'|'+h+'»','not decided')); return '«'+a+'|'+h+'»'
        t=re.sub(r'\{([^|{}]*)\|([^{}]*)\}',fix,r['text']); t=re.sub(r'\s+',' ',t).strip()
        out.append(f"{pg}\t{r['line']}\t{t}")
    open(f'clearG_settled/{pg}.tsv','w').write('\n'.join(out)+'\n')
with open('clearG_settled/PLACES.tsv','w') as g:
    g.write('page\tline\treader_H\treader_K\tsettled\thow\n'); [g.write('\t'.join(x)+'\n') for x in L]
print(len(L)); [print(x[:5]) for x in L if x[5]=='not decided']
