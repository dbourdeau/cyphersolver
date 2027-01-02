"""Lambeth Palace Library CalmView: run an "Any Text" search, switch the pager to "All" and keep every record row.

    ALLV=0 python research/sweep_2027-01-01_lambeth_terms/calm_all.py term [term ...]

Reuses hidden(), rows() and curl() from ../sweep_2026-11-13_lambeth/calm_search.py (browser User-Agent, cookie jar,
one request every 3 s). Writes out/<term>_p1.html and out/<term>_all.html (outside the repository) and results_all.json."""
import html,re,subprocess,sys,time,os,json
BASE='https://archives.lambethpalacelibrary.org.uk/CalmView/'
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sweep_2026-11-13_lambeth')); from calm_search import hidden, rows, curl
res={}
ALLV=os.environ.get('ALLV','0')
for term in sys.argv[1:]:
    safe=re.sub(r'\W+','_',term)
    # redo search to get a fresh page bound to the session
    form=curl(f'out/{safe}_form.html',BASE+'advanced.aspx?src=CalmView.Catalog','out/jar.txt')[2]
    d=hidden(form); d['ctl00$main$DSCoverySearch1$ctl03$SearchText$AnyText_default']=term; d['ctl00$main$DSCoverySearch1$ctl01$Button1']='Search'
    code,eff,page=curl(f'out/{safe}_p1.html',BASE+'advanced.aspx?src=CalmView.Catalog','out/jar.txt',d,BASE+'advanced.aspx?src=CalmView.Catalog')
    t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',page)))
    tot=re.search(r'\d+ to \d+ of (\d+)',t); tot=int(tot.group(1)) if tot else len(rows(page))
    if tot>20:
        m=True
        if m:
            d=hidden(page); d['__EVENTTARGET']='ctl00$main$TopPager$ctl15'; d['__EVENTARGUMENT']=''; d['ctl00$main$TopPager$ctl15']=ALLV
            code,eff2,page=curl(f'out/{safe}_all.html',eff,'out/jar.txt',d,eff)
    R=rows(page)
    res[term]={'total':tot,'rows':[[rid,' | '.join(c for c in cells if c)[:300]] for rid,cells in R]}
    print(f'== {term}: total {tot}, rows got {len(R)}',flush=True)
json.dump(res,open('results_all.json','w'),indent=1,ensure_ascii=False)
