# S2_SENSE_B: convert blind_tx_v1.0 (plain digit rows) into the S2_01 notation read by decode_v1.0.py, mechanically.
# Rule: every 2 = '/' terminator; digits between terminators/clear text are paired left to right across line breaks;
# a word of one digit 6 -> '.', 8 -> ':'; any other odd leftover digit stays as a 1-digit token (decoder will show it as not in key).
# A '?' on any digit of a pair marks the pair. python3 -I to_notation_v1.0.py BLIND OUT
import sys,re
rows=[l.rstrip('\n').split('\t',3) for l in open(sys.argv[1],encoding='utf-8') if l.startswith('R8')]
order=['R8140','R8137','R8130','R8102']
out=['# blind_tx_v1.0 in S2_01 notation (mechanical, to_notation_v1.0.py). AI-made; no person has checked this by hand.']
stats={}
for r in order:
    out.append('[%s | blind_tx_v1.0]'%r)
    # stream of items: ('d',digit,doubt) | ('clear',txt) | ('br',)
    items=[]
    for rr,pg,ln,c in rows:
        if rr!=r: continue
        for part in re.split(r'(\{[^}]*\})',c):
            if part.startswith('{'): items.append(('clear',part)); continue
            for m in re.finditer(r'(\d)(\?)?',part): items.append(('d',m.group(1),bool(m.group(2))))
        items.append(('br',))
    toks=[];word=[];odd=0;words=0
    def flush(term):
        global odd,words
        if word:
            words+=1
            if len(word)%2==1: odd+=1
            if len(word)==1 and word[0][0] in '68' and term:
                toks.append('.' if word[0][0]=='6' else ':')
            else:
                i=0
                while i+1<len(word):
                    a,b=word[i],word[i+1]; toks.append(a[0]+b[0]+('?' if a[1] or b[1] else '')); i+=2
                if i<len(word): toks.append(word[i][0]+('?' if word[i][1] else ''))
        word.clear()
    for it in items:
        if it[0]=='d':
            if it[1]=='2': flush(True); toks.append('/')
            else: word.append((it[1],it[2]))
        elif it[0]=='clear': flush(False); toks.append(it[1])
        else: toks.append('|')
    flush(False)
    stats[r]=(words,odd)
    out.append(' '.join(toks))
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out)+'\n')
for r in order: print(r,'words=%d odd-length words=%d'%stats[r])
