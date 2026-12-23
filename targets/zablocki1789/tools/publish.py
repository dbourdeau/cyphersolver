"""publish.py: reading of record per despatch = the file of the reader with the LOWER share (verification/READ_SHARE.tsv), text unchanged;
only the pack line numbers are put back to the manuscript lines (packs/MAP_*.tsv), clear passages stay as comments. Writes readings/No<N>.fr.md and .en.md."""
import re,glob
M={}
for f in glob.glob('packs/MAP_*.tsv'):
    for l in open(f):
        L,no,a,b=l.rstrip('\n').split('\t')
        if no!='decoy': M[L,a]=b
DATE={'50':'24 October 1789 (no number on the sheet; No 50 by the King\'s reply)','51':'31 October 1789','52':'3 November 1789','53':'7 November 1789','54':'14 November 1789','55':'17 November 1789','56':'21 November 1789','57':'24 November 1789','58':'1 December 1789','59':'5 December 1789','60':'8 December 1789','61':'12 December 1789','62':'15 December 1789','63':'19 December 1789','64':'22 December 1789','50x':'end of a despatch, scan 377 (No 48 of 17 October 1789 by the King\'s reply; its beginning, scan 376, not transcribed)'}
DC={'54':[('4th Dec.','4th inst.'),('7 Dec.','7 inst.')],'56':[('[?Dec.]','[?inst.]')],'63':[('Dec.','inst.')]}
for l in open('verification/READ_SHARE.tsv'):
    t=l.rstrip('\n').split('\t')
    if t[0] in ('despatch','decoy'): continue
    no,L,s1,s2=t[0],t[1],float(t[4]),float(t[7]); r=('E','F') if L[1]=='2' else ('G','H'); r=r[0] if s1<=s2 else r[1]
    x=open(f'readings/raw_{r}/READING_{L}.md',encoding='utf-8').read()
    miss=[]
    def lab(m):
        k=f'p{int(m[1])}.{m[2]}'
        for c in (k,f'p{int(m[1])}.{int(m[2]):d}',f'p{int(m[1])}.{int(m[2]):02d}'):
            if (L,c) in M: return M[L,c]
        miss.append(k); return m[0]
    x=re.sub(r'p(\d+)\.(\d+)',lab,x)
    i=x.index('## Reading'); j=re.search(r'^## English.*$',x,re.M)
    head=f'# Zabłocki to King Stanisław August, Berlin, {"No "+no+", " if no not in ("50","50x") else ""}{DATE[no]}'
    note=f'\nAI work (Claude Opus 5.6, for Brice Dudout), not checked by a person. Label {L}, reader {r} (the lower of two blind readings; the other is in raw_{dict(E="F",F="E",G="H",H="G")[r]}/).\nConvention: strict; every supplied letter is bracketed and a hole; codes in brackets have no value; `[?word]` is a guess or a value that does not fit.\n\n'
    fr=x[i:j.start()].rstrip()+'\n'; en=re.sub(r'^\s*## English.*\n','',x[j.end():],flags=re.M).strip()+'\n'
    dcn=''
    if no in DC:
        n=0
        for a,b in DC[no]: n+=en.count(a); en=en.replace(a,b)
        dcn=f' {n} date(s) corrected in this translation: the French `dc` is "d. c.", du courant ("instant"), not "Dec."; the reader\'s own file keeps "Dec.".'
    open(f'readings/No{no}.fr.md','w',encoding='utf-8').write(head+'\n'+note+fr)
    open(f'readings/No{no}.en.md','w',encoding='utf-8').write(head+': English translation\n'+note.rstrip()+dcn+'\n\n'+'## English translation\n\n'+en)
    print(no,L,r,'unmapped',miss[:4])
