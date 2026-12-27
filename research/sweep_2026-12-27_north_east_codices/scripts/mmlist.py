import sys,site,re,json,collections; sys.path.append(site.getusersitepackages())
import openpyxl,urllib.parse
w=openpyxl.load_workbook('dl/mmmonk.xlsx',read_only=True); s=w.worksheets[1]; R=list(s.iter_rows(values_only=True)); H=[str(x) for x in R[0]]
iC=H.index('Century'); iM=H.index('IIIF manifest'); out=[]; hosts=collections.Counter()
for r in R[1:]:
    c=str(r[iC] or ''); cs=[int(x) for x in re.findall(r'\d+',c)]
    if not cs or min(cs)>12: continue
    m=str(r[iM] or ''); ok=m.startswith('http'); 
    out.append(dict(inst=str(r[1]),sh=str(r[2]),ti=str(r[3])[:120],c=c,dt=str(r[6]),m=m if ok else ''))
    hosts[(min(cs)<12, urllib.parse.urlparse(m).netloc if ok else 'none')]+=1
json.dump(out,open('mm.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(out),hosts)
for o in out:
    cs=[int(x) for x in re.findall(r'\d+',o['c'])]
    if min(cs)<12: print(o['inst'][:18],'|',o['sh'],'|',o['ti'][:55],'|',o['c'],'|',o['m'][:90])
