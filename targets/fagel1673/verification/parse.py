import re
def toks(p):
    out=[]; inb=False
    for l in open(p):
        if l.startswith('#') or '|' not in l: continue
        i,t=l.rstrip('\n').split('|',1); cur=''
        seg=''
        for c in t:
            if c=='{': inb=True; continue
            if c=='}': inb=False; seg+=' '; continue
            if inb: seg+=c
        seg=seg.replace('~~',' ~ ')
        for x in re.findall(r"~|'?\d+'?\??|[A-Z]|[;:]",seg): out.append((x.replace('?','').replace("'",''),i))
    return out
