import sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import babbi_lib as B
R=B.ROOT
table,votes=B.build_table(os.path.join(R,'babbi/align_445_368.txt'))
json.dump({'table':table,'votes':votes},open(os.path.join(R,'babbi/table_frozen.json'),'w'),indent=1,sort_keys=True)
inv={}
for k,v in table.items(): inv.setdefault(v,[]).append(k)
for v in sorted(inv): print(v, ' '.join(sorted(inv[v])))
# self-check: decode the build page
lines=B.decode_page(os.path.join(R,'transcripts/S_445_368.txt'),table)
for l in lines: print('  ',l)
s=B.page_score(lines); print('self (build page) word share %.3f (%d/%d)'%s[:3])
