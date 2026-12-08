import sys; sys.path.insert(0,'.'); sys.stdout.reconfigure(encoding='utf-8')
from run1g import G
K = {'R':'ل','T':'ا','S6':'و','C':'ر','B':'د','X':'ت','V':'ز','A':'ع','W':'ك'}
cribs = "اهناس شنوده الله بسم الرحمن الرحيم عليك السلام ورحمه وبركاته علي ابن ابو ابي اكرمك ابقاك حفظك اعزك الله فداك جعلت كتابي كتابك اليك امرك حالك عافاك اسعدك ادام اطال بقاءك نعمته محمد يحنس مينا بقطر مرقس جرجه ابنوده بخوم تادرس".split()
cribs = [c.replace('ء','') for c in cribs]
def iso(sig, word, fixed):
    m={}; r={}
    for s,ch in zip(sig,word):
        if s=='*': continue
        if fixed is not None and s in fixed and fixed[s]!=ch: return False
        if s in m and m[s]!=ch: return False
        if ch in r and r[ch]!=s: return False
        m[s]=ch; r[ch]=s
    return True
for mode,fx in [('karabacek',K),('free',None)]:
    print('==',mode)
    for c in cribs:
        hits=[]
        for gi,(g,p) in enumerate(G):
            L=len(c)
            # whole group, or tail of a partial group, or word inside group (prefix/suffix clitics)
            for st in range(0,len(g)-L+1):
                sig=g[st:st+L]
                if iso(sig,c,fx) and (len(set(c))<len(c) or fx is not None):
                    hits.append((gi,st,' '.join(sig)))
        if hits: print(c, hits[:6], len(hits))
