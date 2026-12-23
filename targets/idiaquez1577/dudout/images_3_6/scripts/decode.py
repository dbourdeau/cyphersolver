"""decode.py transcription key_frozen.tsv [--rules]  : mechanical decode, one line per page line.
--rules adds the five sign rules found on this letter (see NOTES); without it only the frozen key is used."""
import re,sys
def load(p):
    k={}
    for l in open(p,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        a,b,c=l.rstrip('\n').split('\t')[:3]; k.setdefault(a,{})[b]=c
    return k
TOK=re.compile(r"^(\.?)(\d+)([+.@e|]?)([\^_v'%²†=¨]*)(\?*)$")
def tok(t,k,rules):
    t0=t.rstrip('?')
    if t0 in k['code']: return '['+k['code'][t0]+']'
    if t0 in k['special'] and not rules: return k['special'][t0]
    m=TOK.match(t)
    if not m: return '?'
    dot,num,mk,sup,_=m.groups()
    C=dict(k['cons']); S=dict(k['sup'])
    if rules:
        if '²' in sup: return ''            # small 2 above: sign cancelled
        if num=='2' and mk: C['2']='f'      # 2 + vowel mark: f
        if dot and num=='7': C['7']='ch'    # dot before 7: ch
        if num=='13' and not mk and not sup: return 'j'
        if num=='36' and '%' in sup: sup=sup.replace('%','')
        if num in('30','31','33','35','36'):
            if '=' in sup: C[num]=C[num].replace('r','l'); sup=sup.replace('=','')
            elif '%' in sup: sup=sup.replace('%','')
        if num=='15' and '¨' in sup: C['15']='ll'; sup=sup.replace('¨','')
        S['%']='r'
    elif dot: return '?'
    if num in k['vowel'] and not mk and not(rules and num=='2'): b=k['vowel'][num]
    elif num in C: b=C[num]+(k['mark'][mk] if mk else '')
    else: return '?'
    for s in sup:
        if s not in S: return '?'
        b+=S[s]
    return b
def lines(p):
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n')
        if '\t' in l and not l.startswith('#'):
            a,b=l.split('\t',1); yield a,b.split()
if __name__=='__main__':
    k=load(sys.argv[2]); r='--rules' in sys.argv
    for a,t in lines(sys.argv[1]): print(a+'\t'+' '.join('/' if x in('/','/?') else tok(x,k,r) for x in t))
