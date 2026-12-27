import sys,re,html
sys.stdout.reconfigure(encoding='utf-8')
rx=re.compile(r'(?i)geheimschrift|kryptogr|\bbfk\b|unediert|ungedeutet|nicht (entziff|gedeut|lesbar)|unklar|\brunen')
for f in sys.argv[1:]:
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',open(f,encoding='utf8').read())))
    i=t.find('Signatur'); print(f.split('/')[-1],t[i:i+45])
    for x in rx.finditer(t): print('     ',t[max(0,x.start()-140):x.end()+140])
