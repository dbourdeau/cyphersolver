import re,sys
key={l.split('\t')[0]:l.split('\t')[1] for l in open(sys.argv[1]).read().splitlines()[1:]}
END={'1':'-o','6':'?','10':'?','15':'-ó','27':'-rá','85':'?','86':'-ndo'}
for l in open(sys.argv[2]):
    if l.startswith('#'): continue
    l=l.replace('?','').replace('_','')
    l=re.sub(r'(\d+)\.? ?cs',lambda m:'<'+END.get(m[1],'?')+'>',l)
    print(re.sub(r'\d+',lambda m:key.get(m[0],'['+m[0]+']'),l.rstrip()).replace('. ',' '))
