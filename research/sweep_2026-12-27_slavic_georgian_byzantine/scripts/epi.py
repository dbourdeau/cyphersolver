"""epi.py FILE...: text of saved epigrafika.ru / gramoty.ru record pages without menus."""
import re,html,sys
sys.stdout.reconfigure(encoding='utf8')
for f in sys.argv[1:]:
    t=open(f,encoding='utf8').read()
    t=re.sub(r'<(script|style|select|header|footer|nav).*?</\1>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s*\n\s*','/',t); t=re.sub(r'/+','/',t); t=re.sub(' +',' ',t)
    i=t.find("Местонахождение"); i=t.find("Город/") if i<0 else i; t=t[max(0,i):]; print("#####",f,len(t)); print(t[:3500])
