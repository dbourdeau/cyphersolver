"""count_strict.py READING... : strict counts (S = sure) in the lot-1/lot-2 markup, as dudout/scripts/count_reading.py, but a
lone punctuation mark is not counted as a sure word (count_reading.py counts it; 20 Dec 2026)."""
import sys,re,collections
for fn in sys.argv[1:]:
    c=collections.Counter(); punct=0
    for line in open(fn,encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        p=line.split(' ',1)
        if len(p)<2: continue
        txt=re.sub(r'«[^»]*»?',' ',p[1]); txt=re.sub(r'^[^«]*»',' ',txt) if '»' in txt else txt
        for m in re.finditer(r'\{[^}]*\}|\[[^\]]*\]|<[^>]*>|[^\s{}\[\]<>]+', txt):
            w=m.group(0)
            if w.endswith('-'): continue
            if not w[0] in '{[<' and not re.search(r'\w',w): punct+=1; continue
            k='P+' if w.startswith('{') and '†' in w else 'P' if w.startswith('{') else 'R' if w.startswith('[') else 'I' if w.startswith('<') else 'S'
            c[k]+=1
    W=sum(c.values())
    print('%s S %d P %d P+ %d R %d I %d words %d sure %.1f%% (lone punct dropped: %d)'%(fn,c['S'],c['P'],c['P+'],c['R'],c['I'],W,100*c['S']/W,punct))
