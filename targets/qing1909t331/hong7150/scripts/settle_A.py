"""Settlement of B/D disagreements by agent A on the image (third look). Rows given as (cat, part, page, B_row, B_col, value, reason)."""
import csv
S=[('7150','04','46','9','2','8091','image: 6726|8091, the bar is a separator that reader D took for 1'),
   ('7150','04','46','9','8','5511','image: 5511'),
   ('7150','04','46','10','2','0231','image: 0231, separator bars'),
   ('7150','04','46','10','3','6756','image: 6756, separator bars'),
   ('7150','05','1','4','2','4656','image: 3883|4656|5645, separator bars'),
   ('7150','05','1','4','3','5645','image: as above'),
   ('7150','05','1','4','6','3288','image: 3288')]
by={}
for c,pa,pg,r,co,v,why in S: by.setdefault(c,[]).append((pa,pg,r,co,v,why))
for c,lst in by.items():
    p=f'data/settled_{c}.tsv'
    rows=list(csv.DictReader(open(p,encoding='utf8'),delimiter='\t'))
    for r in rows:
        for pa,pg,ro,co,v,why in lst:
            if r['part']==pa and r['page'].lstrip('0')==pg and r['B_row']==ro and r['B_col']==co and r['status']=='DIFF':
                r['status']='settled_A'; r['settled']=v
    w=csv.DictWriter(open(p,'w',encoding='utf8'),fieldnames=list(rows[0].keys()),delimiter='\t'); w.writeheader(); [w.writerow(r) for r in rows]
    print(c,sum(1 for r in rows if r['status']=='settled_A'))
