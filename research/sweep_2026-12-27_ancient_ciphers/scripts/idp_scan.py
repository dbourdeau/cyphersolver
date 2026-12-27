import os,re,sys
pat=re.compile(rb"kryptogr|kryptisch|geheimschr|cryptogr|crittogr|cryptic|in cipher|cypher|secret writ|unidentified (script|writ|char)|unknown (script|writ|char|lang)|undeciphered|unentziffert|not (yet )?(been )?(read|deciphered)|unbekannte? schrift|pseudo-?(script|writ|schrift)",re.I)
out=open(sys.argv[2],'w',encoding='utf8')
for r in sys.argv[3:]:
  for d,_,fs in os.walk(os.path.join(sys.argv[1],r)):
    if 'intake_files' in d: continue
    for f in fs:
        b=open(os.path.join(d,f),'rb').read()
        for m in list(pat.finditer(b))[:3]:
            out.write(f+' | '+re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',b[max(0,m.start()-250):m.end()+250].decode('utf8','replace')))+'\n')
    out.flush()
out.write('END\n')
