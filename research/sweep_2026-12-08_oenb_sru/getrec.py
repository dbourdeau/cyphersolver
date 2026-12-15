"""python getrec.py <009 id ...>: full MARC incl. AVA call number for each record id (AC/RZ/GZ ids)."""
import sys, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET
M='{http://www.loc.gov/MARC21/slim}'
for rid in sys.argv[1:]:
    u=('https://obv-at-oenb.alma.exlibrisgroup.com/view/sru/43ACC_ONB?version=1.2&operation=searchRetrieve&maximumRecords=3&query='
       + urllib.parse.quote('alma.other_system_number="%s"' % rid))
    r=ET.fromstring(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
    for rec in r.iter(M+'record'):
        print('=====', rid)
        for f in rec:
            t=f.get('tag')
            if f.tag.endswith('controlfield') or t in ('035','040','042','049','970','971','998','999','983','984','974'): continue
            print(t, ' | '.join('%s:%s'%(s.get('code'),s.text) for s in f))
    time.sleep(1)
