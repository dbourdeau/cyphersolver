import csv,collections,hashlib,sys
D=sys.argv[1]
out=open(D+'/key.tsv','x');out.write('key\tgroup\tvalue\tcount\tstatus\n')
for v in('v017','v027'):
  c=collections.defaultdict(collections.Counter);n=0
  for r in csv.DictReader(open(f'{D}/pairs-{v}.tsv'),delimiter='\t'):
    g=r['groupes'].split();assert len(g)==len(r['clair']),r
    for a,b in zip(g,r['clair']):
      n+=1
      if a!='?':c[a.rstrip('?')][b]+=1
  bad=[g for g in c if len(c[g])>1]
  rep=[g for g in c if sum(c[g].values())>1]
  print(v,'groupes',n,'lisibles',sum(sum(x.values()) for x in c.values()),'cles',len(c),'repetees',len(rep),rep,'contradictoires',[(g,dict(c[g])) for g in bad])
  inv=collections.defaultdict(set)
  for g in c:inv[c[g].most_common(1)[0][0]].add(g)
  print('  homophones',{k:sorted(s) for k,s in inv.items() if len(s)>1})
  for g in sorted(c,key=lambda s:tuple(map(int,s.split('/')))):
    a,k=c[g].most_common(1)[0]
    s='contradiction: '+','.join(f'{x}x{y}' for x,y in c[g].items()) if len(c[g])>1 else ('doubtful figure' if (v,g)==('v017','3/1') else '')
    out.write(f'{v}\t{g}\t{a}\t{k}\t{s}\n')
