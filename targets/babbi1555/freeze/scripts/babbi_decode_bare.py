"""Decode a page with the frozen table; print figures-as-tokens beside letters (for the reading)."""
import sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import babbi_lib as B
R=B.ROOT; table=json.load(open(os.path.join(R,'babbi/table_frozen.json')))['table']
p=os.path.join(R,'transcripts',sys.argv[1]+'.txt')
for i,l in enumerate(B.page_lines(p),1):
    txt,keys=B.decode_items(B.parse_line(l),table)
    print(f'L{i:02d} {txt}')
    if len(sys.argv)>2: print('     '+' '.join(f'{k}={table.get(k,"?")}' for k in keys))
lines=B.decode_page(p,table); W,cov,n,words=B.page_score(lines)
print('W=%.3f unknown=%d'%(W,''.join(lines).count('?')))
