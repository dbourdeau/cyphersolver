"""Shared by the scripts of this folder: cuts a cipher copy into groups.
Copies of 30 Dec 2026: {clear: ...} = words in clear, {x} = letters in clear inside a ciphered word, [?] = doubtful, ~~x~~ = struck out.
Notes in square brackets are skipped (the older copies have some in French)."""
import re,unicodedata
def canon(y):
    """iii = 111, ii0 = 110, ij and y with two dots = y"""
    y=y.lower().replace('ÿ','y').replace('ij','y')
    if re.fullmatch('[i0-9]+',y) and ('ii' in y): y=y.replace('i','1')
    return y
def groups(path):
    """list of (place, group, kind, doubtful); kind g = group, c = words in clear, s = letters in clear inside a word"""
    out=[];page='';n=0;pend=None
    txt=open(path,encoding='utf8').read()
    txt=re.sub(r'~~.*?~~',' ',txt)
    for l in txt.splitlines():
        if re.match('## ',l): page=re.sub(r'^## ([Pp]age )?','',l).split(' ')[0];n=0;continue
        if l[:1]=='#' or not l.strip(): continue
        n+=1
        l=re.sub(r'<[^>]*:\s*([^<>]*)>',r' \1 ',l)          # words written above the line, put in place
        for x in re.finditer(r'\{[^{}]*\}(\[\?\])?|\[\?\]|\[[^\]]*\]|[^\s;/:,.\[\]{}]+',l):
            x=x.group()
            if x=='[?]':
                if out: out[-1]=out[-1][:3]+(True,)
                continue
            if x[0]=='[': continue
            if x[0]=='{':
                t=re.sub(r'\[\?\]','',x).strip('{}')
                out.append((f'{page}.{n}',t.replace('clear:','').strip(),'c' if 'clear:' in t else 's','[?]' in x)); continue
            y=canon(x)
            if re.search('[a-z0-9]',y): out.append((f'{page}.{n}',y,'g',False))
    return out
