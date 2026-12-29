# early.sh n : pre-1200 hits of file n, both lists
i=$1; (python -X utf8 top.py p$i/words.tsv vowel+1 30 1200 | cut -c1-210 > /tmp/t$i)& (python -X utf8 excess.py p$i/pass1.tsv p$i/docs.tsv 500 | python -X utf8 -c "
import sys,re
n=0
for i,l in enumerate(sys.stdin,1):
    m=re.findall(r'\b(\d{3,4})\b',l.split(' | ')[0])
    if m and int(m[-1])<1200:
        n+=1
        if n<=60: print(i,l.rstrip()[:330])
" > /tmp/e$i)& wait; echo "== words"; cat /tmp/t$i; echo "== excess"; cat /tmp/e$i
