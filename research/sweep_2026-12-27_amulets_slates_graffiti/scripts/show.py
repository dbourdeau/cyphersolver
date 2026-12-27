import sys,json,re
sys.stdout.reconfigure(encoding='utf-8')
cue=re.compile(r'kirch|church|[ée]glise|chiesa|iglesia|parro|kyrk|jahrh|jh\.|si[eè]cle|secolo|siglo|cent|portal|tympan|medi|moyen|chapit|abbey|abba|abtei|kloster|stein|stone|cross|kreuz|croix|croce|tomb|grab|saxon|norman|bl[ei]|lead|plomb|piombo|dom |cathed|schiefer|tile|flies|carreau|wall|mauer|mur ',re.I)
bad=re.compile(r'hierogl|egypt|maya|etrus|hittit|cuneif|sanskrit|vasen|iberi|roman von|java|india|china|chines|creta|minoan|cypr|\bvase|telegr|computer|psych|lykisch|lyci|glocke|\bbell\b|campana|cloche',re.I)
for l in open(sys.argv[1],encoding='utf-8'):
    r=json.loads(l); t=' // '.join(re.sub(r'\s+',' ',x) for x in r['text'][:2]).replace('{{{','[').replace('}}}',']')
    s=(str(r['title'])+' '+t)
    if bad.search(s) or not cue.search(t): continue
    print('-',r['id'][:45],'|',str(r['title'])[:45],'|',r['year'],'|',t[:260])
