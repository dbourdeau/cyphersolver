import sys,re,urllib.parse,json
sys.path.insert(0,'raw')
import harv
q=sys.argv[1]; extra=sys.argv[2] if len(sys.argv)>2 else ''
t=harv.fetch('https://searcharchives.bl.uk/?search_field=all_fields&per_page=100&q='+urllib.parse.quote(q)+extra)
m=re.search(r'of <strong>([\d,]+)',t); print('##',q,extra,m.group(1) if m else '?')
for r in harv.parse(t): print(r.get('reference_ssi'),'|',r.get('date_range_tsi'),'|',(r.get('title_tsi') or '')[:100],'|',(r.get('scope_and_content_tsi') or '')[:260])
