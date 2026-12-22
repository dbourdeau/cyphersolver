"""settle_clearM.py: settled clear text of M1-M4 from clearM/ (reader A = the stopped lead, reader H = blind). Abbreviation spacing (S. M./S.M.) and the
like take A's form; the places below were looked at on the frame (22 Dec 2026, Claude Opus 5.5); the rest stay {A|H}. Writes clearM_settled/."""
import re,os,glob,csv,unicodedata
D={('0026R','cofre','coffre'):'cofre',('0071L','sait','fait'):'sait',('0071R','les',''):'les',('0033R','souvent','souvant'):'souvant',
   ('0033R','de',''):'de',('0026R','ne','~[#]'):'ne',('0032R','qu\'il','que ~[#] #:'):'qu\'il',('0032R','','~[#]'):'',('0026R','',':'):'',
   ('0075R','a','ai'):'a',('0075R','lorsque','lorsqu\'il'):'lorsque',('0075R','que','qu\'il'):'que',('0033L','pourqu\'il','pour qu\'il'):'pourqu\'il',
   ('0073R',':/',''):':/',('0072R','Made.','Mad'):'Made.',('0030R','a-t-il','a-t il'):'a-t-il',('0031L','bonne','boñe'):'bonne',('0078R','Pour prevenir cet inconvenient, il faudroit que # #',''):'Pour prevenir cet inconvenient, il faudroit que # #'}
WHY={'0075R':'a later hand turned this copy into the first person (126 > je, a > ai, celuy cy > me); the clerk\'s first writing is given'}
FOOT={'0026R':'a varsovie le 8. de janv:','0070R':'varsau d 12 Jan:','0072R':'Warschau d. 12 Jan:','0075R':'Manteuffel. {12|13} Jan:','0077R':'[?] Manteuffel d. 15 Jan.'}
CATCH={'0028L':'le tour','0031L':'et qu\'il','0034L':'D\'ailleurs'}
def sq(s): return re.sub(r'[\s.:]','',s.lower())
os.makedirs('clearM_settled',exist_ok=True); L=[]
for f in sorted(glob.glob('clearM/0*.tsv')):
    p=os.path.basename(f)[:5]; out=['page\tline\ttext']
    for r in csv.DictReader(open(f),delimiter='\t',quoting=csv.QUOTE_NONE):
        def fix(m):
            a,h=m[1],m[2]
            if (p,a,h) in D: v=D[(p,a,h)]; L.append((p,r['line'],a,h,v,'looked at on the frame' if p!='0075R' else WHY['0075R'])); return v
            if sq(a)==sq(h) or (a and not h and a in (':',)) : return a
            if not a and re.search(r'#',h) and p in FOOT: return ''
            if not a and p in CATCH and h==CATCH[p]: return ''
            if not a and h.startswith('[marg.'): return ''
            if a.startswith('serviteur') or a in ('C de','hble','CDM.','V.') or h in ('E. M:','E.','servit:','M.'): return a
            L.append((p,r['line'],a,h,'{'+a+'|'+h+'}','not decided')); return '{'+a+'|'+h+'}'
        t=re.sub(r'\{([^|{}]*)\|([^{}]*)\}',fix,r['text']); t=re.sub(r'\s+',' ',t).strip()
        out.append(f"{p}\t{r['line']}\t{t}")
    if p in FOOT: out.append(f'{p}\t99\t(at the foot, another hand: {FOOT[p]})')
    open(f'clearM_settled/{p}.tsv','w').write('\n'.join(out)+'\n')
with open('clearM_settled/PLACES.tsv','w') as g:
    g.write('page\tline\treader_A\treader_H\tsettled\thow\n'); [g.write('\t'.join(x)+'\n') for x in L]
print(len(L)); [print(x) for x in L if x[5]=='not decided']
