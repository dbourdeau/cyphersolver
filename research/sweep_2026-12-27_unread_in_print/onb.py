import sys,urllib.parse,urllib.request,re,html,time
for q in sys.argv[1:]:
    u='https://obv-at-oenb.alma.exlibrisgroup.com/view/sru/43ACC_ONB?version=1.2&operation=searchRetrieve&maximumRecords=5&query='+urllib.parse.quote(q)
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf8')
    print('##',q,re.findall(r'numberOfRecords>(\d+)',t))
    for r in t.split('<record>')[1:]:
        print('  *',html.unescape(' | '.join(x for x in re.findall(r'<subfield code="[a-z0-9]">([^<]*)',r)))[:1500])
    time.sleep(2)
