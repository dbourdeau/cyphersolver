"""Apply key.tsv to the four transcriptions, write the decryptions, check the word lists against them and count. Run in this folder."""
import csv,pathlib
H=pathlib.Path(__file__).resolve().parent
rd=lambda n:list(csv.DictReader(open(H/n,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
K=rd('key.tsv')
for d,col in (('f151','value_f151'),('f24','value_f24'),('f54','value_f54'),('f85','value_f85')):
    k={r['sign']:r[col] for r in K if r.get(col)}; k['[BLOT]']='[BLOT]'
    lines=[]
    for r in rd(f'transcription_{d}.tsv'):
        lines.append((r['folio'],r['line'],''.join('' if k[s]=='[NULL]' else k[s].replace(' ','') for s in r['signs'].split())))
    (H/f'decryption_{d}.txt').write_text(''.join(f'{a} {b}\t{c}\n' for a,b,c in lines),encoding='utf8',newline='\n')
    w=rd(f'words_{d}.tsv'); a=''.join(x[2] for x in lines); b=''.join(x['word'] for x in w)
    n=sum(x['hole'] in ('','clear_text') for x in w)
    print(d,'signs',sum(len(r['signs'].split()) for r in rd(f'transcription_{d}.tsv')),'word list = decryption:',a==b,'read',n,'of',len(w),round(100*n/len(w),1))
