import sys,csv
K={r['label']:r['value'] for r in csv.DictReader(open(sys.argv[1]),delimiter='\t',quoting=csv.QUOTE_NONE)}
for l in open(sys.argv[2]):
    if l[0]=='#' or not l.strip(): continue
    p=l.split(); print(p[0],' '.join({'-':'|'}.get(K.get(t,'<'+t+'>'),K.get(t,'<'+t+'>')) for t in p[1:]))
