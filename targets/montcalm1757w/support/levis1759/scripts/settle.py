"""Settled figures = reader A's transcription with the settlements made on the image (3 Dec 2026).
Usage: python3 -I settle.py figures_reader_A.tsv OUT.tsv"""
import sys
fix={('309',3,3):'?23',('309',3,9):'607',('309',12,8):'486',('311',5,1):'?85',('312',15,3):'697',('313',5,1):'?49',('313',7,9):'326',('313',16,1):'502',('314',4,9):'5?0',('315',8,7):'408',('315',8,8):'825',('316',3,6):'10?',('316',7,7):'42?',('317',1,4):'556',('307',10,4):'1?9',
     # added 3 Dec 2026 after the held-out run (cold check): A 757, B 737, middle digit ambiguous on the image
     ('309',3,6):'7?7'}
out=open(sys.argv[2],'w',newline='')
out.write('# page\tline\tgroups (settled 3 Dec 2026 from blind readers A and B on the image; looped glyph = 5, anchored by "15 Octobre" p318 and "500 hommes" p312; ? = unsettled)\n')
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    p,k,g=l.rstrip('\n').split('\t'); k=int(k); gs=g.split()
    for i in range(len(gs)):
        if (p,k,i+1) in fix: gs[i]=fix[(p,k,i+1)]
    out.write(f"{p}\t{k}\t{' '.join(gs)}\n")
