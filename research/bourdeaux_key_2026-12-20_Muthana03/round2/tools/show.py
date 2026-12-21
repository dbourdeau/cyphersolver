import sys,csv
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
out=[];cur=None
for r in rows:
    if r['piece']=='<null>': out.append('[%s∅%s]'%(r['group'],('='+r['prior'].split('/')[0]) if r['prior'] else ''))
    elif r['piece']=='<skip>': out.append('{-%s}'%r['word'])
    else:
        fl={'Y':'✓','N':'✗('+r['prior'].split('/')[0]+')','':''}[r['agree']]
        out.append('%s=%s%s'%(r['group'],r['piece'],fl))
s=' '.join(out)
import textwrap
print('\n'.join(textwrap.wrap(s,200)))
