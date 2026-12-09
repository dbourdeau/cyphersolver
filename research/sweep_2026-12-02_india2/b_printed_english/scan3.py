import sys,re,time,json
sys.path.insert(0,'.')
from fetch1 import fetch
SH=int(sys.argv[1]);NS=int(sys.argv[2])
SP='C:/Users/dbour/AppData/Local/Temp/claude/1e52951c8aadf967/4d915756-a29c-4851-b3de-ebbad2ccc528/scratchpad/dl2/b_printed_english'
RX=re.compile(r'(?<![dD]e)(cypher|cipher|cyphered|ciphered)|in code\b|code language|secret language|undeciphered|not deciphered|undecoded|not decoded|cannot be deciphered|could not be deciphered|in numerals',re.I)
FIL=re.compile(r'rest of|remainder|portion|part of|parts of|undecoded|not decoded|not deciphered|undeciphered|omitted|cannot be (de)?ciphered|could not be (de)?ciphered|untranslated|not translated|figures|numerals|written in (a )?(cy|ci)pher|in (a )?(cy|ci)pher[\)\]\.,;]|is in (cy|ci)pher|are in (cy|ci)pher|(cy|ci)phered (letter|despatch|dispatch)|letters? in (cy|ci)pher|in code|(cy|ci)pher (letter|despatch|dispatch|message|telegram)',re.I)
bad=re.compile(r'mere (cypher|cipher)|a (mere )?(cypher|cipher)\b|Cypher Code|Crest|ciphering|write and cipher|perfect cyphers|mere cyphers',re.I)
W=250
items=json.load(open('raw/extra_sel2.json',encoding='utf8'))
out=open('raw/scan3_%d.txt'%SH,'a',encoding='utf8')
for n,(i,t) in enumerate(items):
    if n%NS!=SH: continue
    try: tx=open(fetch(i,SP),encoding='utf8',errors='ignore').read()
    except Exception as e: out.write('## %s FETCHERR %s\n'%(i,str(e)[:50])); out.flush(); continue
    last=-9999; k=0; tot=0
    for m in RX.finditer(tx):
        tot+=1
        c=re.sub(r'\s+',' ',tx[max(0,m.start()-W):m.end()+W]).encode('ascii','replace').decode()
        if m.start()-last<W or bad.search(c) or not FIL.search(c[W-120:W+120]): continue
        last=m.start(); k+=1
        out.write('## %s %d | %s\n'%(i,m.start(),c))
    out.write('== done %s | %s | %d %d %d\n'%(i,t[:50].replace('\n',' '),len(tx),tot,k)); out.flush()
    time.sleep(1)
