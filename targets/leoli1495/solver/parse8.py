import re,sys,collections
def parse(fn):
    """returns list of words; each word list of signs; code signs as '<x>'; clear text skipped (word break)."""
    words=[];cur=[];cont=False
    for ln in open(fn,encoding='utf8'):
        if ln.startswith('#') or not ln.strip(): continue
        body=ln.split(':',1)[1]
        toks=re.findall(r'\{.*?\}|<.*?>|\S+',body)
        for k in toks:
            if k.startswith('{'):
                if cur: words.append(cur); cur=[]
                words.append(['{'+k[1:-1]+'}'])
            elif k.startswith('<'):
                if cur: words.append(cur); cur=[]
                words.append([k])
            elif k=='/':
                if cur: words.append(cur); cur=[]
            elif k in ('=','-'): pass
            else: cur.append(k.rstrip('?'))
        # line end: word continues only if line ended with = or -
        if toks and toks[-1] not in ('=','-'):
            if cur: words.append(cur); cur=[]
    if cur: words.append(cur)
    return words
if __name__=='__main__':
    W=parse(sys.argv[1])
    cw=[w for w in W if not w[0].startswith('{') and not w[0].startswith('<')]
    flat=[s for w in cw for s in w]
    C=collections.Counter(flat)
    print('cipher words',len(cw),'signs',len(flat),'types',len(C))
    print(C.most_common())
    print('code signs',collections.Counter(w[0] for w in W if w[0].startswith('<')))
    # what precedes 'o'
    pre=collections.Counter(); post=collections.Counter()
    for w in cw:
        for i,s in enumerate(w):
            if s=='o': pre[w[i-1] if i else '^']+=1; post[w[i+1] if i+1<len(w) else '$']+=1
    print('before o',pre); print('after o',post)
    print('word-final',collections.Counter(w[-1] for w in cw).most_common())
    print('word-initial',collections.Counter(w[0] for w in cw).most_common())
    print('lengths',collections.Counter(len(w) for w in cw))
