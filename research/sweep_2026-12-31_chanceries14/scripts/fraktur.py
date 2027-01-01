"""second pass over cached OCR texts of the volumes in vols.tsv with Fraktur long-s spellings"""
import re,hashlib,os
S='/tmp/claude-0/s/285542918479/scratchpad/'
P=re.compile(r'(?i)(ge[hb]eim[\s\-¬⸗=]*[fſs]c[hb]ri[fſ]t\w*|[CE][hb]i[fſ]{1,2}er\w*|[CE][hb]i[fſ]{2}re\w*|ge[hb]eim\w* (Zei[ck][hb]en|[SſsfE]\S?c?[hb]ri[fſ]t\S*|Bu[ck][hb][fſs]taben)|[fſ]c[hb]edul\w* (secret|occult|ferret)|in (secretis|occultis) (litteris|caracteribus))')
for l in open(S+'ch/vols.tsv'):
    i=l.split('\t')[0]
    if not re.match(r'gesch|bub_gb_3Z|script|bub_gb_YX|10001|hanser|vatik|ausd|royal|magyar|oeuv|niccol|docum|bub_gb_P|bub_gb_Z',i): continue
    p=S+'cache/'+hashlib.sha1(f'https://archive.org/stream/{i}/{i}_djvu.txt'.encode()).hexdigest()
    if not os.path.exists(p): continue
    x=open(p,errors='ignore').read()
    for m in P.finditer(x): print(i,m.start()*100//len(x),'%',re.sub(r'\s+',' ',x[max(0,m.start()-110):m.end()+130]))
