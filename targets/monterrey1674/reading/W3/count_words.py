"""Count strict words, words with a departure and unread stretches in a reading file (lines starting **label**)."""
import sys,re
def strip_brackets(s):
    # returns list of tokens: ('dep',word), ('unread',..), ('text',chunk)
    out=[];i=0;buf=''
    while i<len(s):
        c=s[i]
        if c=='«':
            j=s.index('»',i); w=s[i+1:j]; i=j+1
            if i<len(s) and s[i]=='[':
                d=0
                while True:
                    if s[i]=='[': d+=1
                    elif s[i]==']':
                        d-=1
                        if d==0: break
                    i+=1
                i+=1
            out.append(('text',buf)); buf=''; out.append(('dep',w))
        elif c=='[' and s[i:i+2]=='[?':
            d=0
            while True:
                if s[i]=='[': d+=1
                elif s[i]==']':
                    d-=1
                    if d==0: break
                i+=1
            i+=1; out.append(('text',buf)); buf=''; out.append(('unread',''))
        else: buf+=c; i+=1
    out.append(('text',buf)); return out
S=D=U=0
for l in open(sys.argv[1]):
    m=re.match(r'\*\*[^*]+\*\*(.*)',l)
    if not m: continue
    for k,v in strip_brackets(re.sub(r'\{[^}]*\}', ' ', m.group(1))):  # clear text in braces is not cipher (fixed 3 Dec after the cold check)
        if k=='dep': D+=1
        elif k=='unread': U+=1
        else:
            S+=len([w for w in re.split(r'[\s()]+',v) if re.search(r'\w',w)])
print(sys.argv[1].split('/')[-1],'strict',S,'dep',D,'unread',U)
