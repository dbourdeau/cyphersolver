"""rx.py <regex> <ctx> files...: contexts on whitespace-joined OCR text"""
import sys,re,glob,os
sys.stdout.reconfigure(encoding='utf-8')
rx=re.compile(sys.argv[1],re.I); c=int(sys.argv[2])
for pat in sys.argv[3:]:
    for f in sorted(glob.glob(pat)):
        s=re.sub(r'\s+',' ',open(f,encoding='utf-8',errors='replace').read()); e=0;n=0
        for m in rx.finditer(s):
            if m.start()<e: continue
            e=m.end()+c; n+=1
            if n>25: print('   ... more'); break
            print('*',os.path.basename(f)[:28],'@%d'%m.start(),s[max(0,m.start()-c):e])
