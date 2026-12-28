"""python -I lists.py <scratch> <out> : write the lists of books seen, from the done files; print counts"""
import sys,json,glob,os
W,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); tot=[0,0]
for d,name in (('t','trinity_cambridge'),('k','cologne'),('ki','cologne_inside_covers_and_supplement'),('pk','corpus_christi_cambridge'),('pf','corpus_christi_flyleaves')):
    rows=[]; n=0
    for f in glob.glob(f'{W}/{d}/*/done'):
        j=json.load(open(f,encoding='utf-8')); g=j['got']; g=list(g.values()) if isinstance(g,dict) else g
        n+=len(g); rows.append(j['sm'].replace('_',' ')+'\t'+', '.join(map(str,g))+'\t'+', '.join(map(str,j.get('blank',[]))))
    open(f'{out}/{name}.tsv','w',encoding='utf-8',newline='\n').write('shelfmark\tleaves looked at\tfetched, found blank by the ink test and not opened\n'+'\n'.join(sorted(rows))+'\n')
    print(name,len(rows),'books',n,'images'); tot[1]+=n
print(tot)
