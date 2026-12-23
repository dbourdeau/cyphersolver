"""Key read off the glossed lines of 4563 scans 0164 right - 0165 left only (data/gloss_train.tsv)."""
import random
ALPHA='abcdefghiklmnopqrstuwxy'          # no j; u and v share one block; z not seen
def rule(alpha=ALPHA):
    return {10+3*i+k:c for i,c in enumerate(alpha) for k in range(3)}   # 10-12=a, 13-15=b ... 76-78=y
# whole words: a number standing alone as a word
WORDS={'31':'ende','56':'met','209':'den','85':'van','559':'Vranckrijck','51':'in','80':'te','1129':'houden',
       '454':'Picardie','46':'het','69':'ons(e)','71':'op','77':'soo','74':'selffs','A':'de Coningh','Δ':'heere'}
def dec(word,key):
    """word = list of groups"""
    return ''.join(key.get(int(g),'?') if g.isdigit() else '<%s>'%g for g in word)
def shuffled(seed):
    a=list(ALPHA); random.Random(seed).shuffle(a); return rule(''.join(a))
