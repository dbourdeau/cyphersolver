import re,html,glob,sys,os
def txt(p):
    t=open(p,encoding='utf8',errors='replace').read()
    t=re.sub(r'(?s)<(script|style|nav|header|footer)\b.*?</\1>','',t);t=html.unescape(re.sub('<[^>]+>',' ',t));return re.sub(r'\s+',' ',t)
pat=re.compile(r'encipher|cipher|encoded|not Latin|undeciphered|illegible|illiterate|pseudo|meaningless|unintelligible|cannot be read|no sense|make sense|reversed|imitation|scribble',re.I)
for f in sorted(glob.glob('*.html'),key=lambda x:int(x[:-5])):
    x=txt(f); h=pat.findall(x)
    if h:
        m=pat.search(x); print(f[:-5],sorted(set(a.lower() for a in h)),'|',x[max(0,m.start()-120):m.end()+160])
