"""Apply key.tsv word by word to both letters, write decryption.txt and count.
plain = grade A; word* = grade B (chosen by sense); <word> = not read; [Name] = left as written."""
import csv,pathlib,re,unicodedata
H=pathlib.Path(__file__).parent
rd=lambda n:list(csv.reader(open(H/n,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))[1:]
K={r[0]:(r[1],r[2]) for r in rd('key.tsv')}; C={r[0]:(r[1],'-') for r in rd('clear_words.tsv')}
flat=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
F={}
for k,v in list(K.items())+list(C.items()): F.setdefault(flat(k),v)
look=lambda s:K.get(s) or C.get(s) or F.get(flat(s),('?','C'))
out=[]
for y in ('1635','1636'):
    n=dict.fromkeys('ABCN-',0); out.append('== '+y)
    for l in (H/f'transcription_{y}.txt').read_text(encoding='utf8').splitlines():
        if l.startswith('#'): continue
        r=[]
        for s in re.sub(r'\{[^}]*\}','',l).replace('?','').split():
            if s==',': r.append(s); continue
            v,g=look(s); n[g]+=1; r.append(f'<{s}>' if g=='C' else v+'*' if g=='B' else v)
        out.append(' '.join(r))
    print(y,'code words',sum(n.values())-n['-'],'grade A',n['A'],'grade B',n['B'],'names',n['N'],'unread',n['C'],'clear',n['-'])
(H/'decryption.txt').write_text('\n'.join(out)+'\n',encoding='utf8',newline='\n')
