"""Strict word-cover score: share of decoded letters covered by a segmentation into dictionary words.
Words of 3+ letters from the lexicon (accents stripped) plus the archaic list; 1-2 letter words only from SHORT.
Each run is segmented on its own by dynamic programming maximising covered letters; uncovered letters count as misses."""
import json,unicodedata,sys,os
H=os.path.dirname(os.path.abspath(__file__))
LEX=os.path.abspath(os.path.join(H,'../../../../sources/raw/new_targets_2026-12-03_main/lexicon/fr_words.json'))
def strip(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if unicodedata.category(c)!='Mn' and c.isalpha())
SHORT={'a','y','le','la','de','du','en','un','il','et','ne','je','me','ce','se','sa','si','on','ou','au','qu','lu','eu','nu','ni','ma','mo','ta','te','tu','vu','su','pu','du','l','d','s','n','j','c','m','t'}
ARCH=['avoit','avoient','etoit','etoient','seroit','seroient','auroit','auroient','pourroit','feroit','devoit','vouloit','faisoit','tems','scavoir','sçavoir','seur','connoitre','paroit','paroitre','foiblesse','foible','czar','dannemarc','pologne','prusse','suede','saxe','moscovites','moscovie']
W=set(strip(w) for w in json.load(open(LEX)) if len(strip(w))>=3)|set(ARCH)
MAXL=max(len(w) for w in W)
def cover(s):
    n=len(s); best=[0]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for L in range(1,min(MAXL,i)+1):
            w=s[i-L:i]
            if (L>=3 and w in W) or (L<=2 and w in SHORT):
                if best[i-L]+L>best[i]: best[i]=best[i-L]+L
    return best[n]
def score(runs):
    tot=sum(len(r) for r in runs); cov=sum(cover(r) for r in runs)
    return cov/tot if tot else 0.0, cov, tot
