"""Test same-file cipher alphabets on the 1914 Khartoum telegram without fitting to it."""
import collections
from difflib import SequenceMatcher

def norm(s):
    return ''.join(c for c in s.lower() if c.isalpha())

pairs = [
    ('Tfwax fozzy xomsv fzwuv socht','move matthew from tokar'),
    ('cswfw zjdls fjgjr zwnwd lwgvv dnzxd njdlr vlvsz wsxns xvbsr','promotion wills to dongola and sending sagar to red sea'),
    ('Gwzvg wnjkd nxsoj grwdj dcgvp xwmrv lvsdx eznxp xfqxs','to talodi under wilson in place of sagar next december'),
    ('cmuvl bgtmx blebn ltfuz nugs gwuyt hutni xtgxn sxoml ybngf','hewnson has just inspected government land at bagtir stop'),
]
pairs=[(norm(a),norm(b)) for a,b in pairs]

def best_pairs(cipher, plain):
    candidates=[]
    for i in range(len(cipher)):
        for j in range(len(plain)):
            a,b={},{}
            for n,(c,p) in enumerate(zip(cipher[i:],plain[j:]),1):
                if (c in a and a[c]!=p) or (p in b and b[p]!=c):break
                a[c]=p;b[p]=c
                if n>=8 and n-len(a)>=2:candidates.append((n,n-len(a),cipher[i:i+n],plain[j:j+n],i,j))
    return sorted(candidates,reverse=True)
def decode(key,s):
    return ''.join(key.get(c,'?') for c in s)
if __name__=='__main__':
    for i,(c,p) in enumerate(pairs):
        print(i,len(c),len(p));print(best_pairs(c,p)[:7])

import random
import string
from pathlib import Path
import hashlib
import json

def fit_reciprocal(left, right):
    # Each observed pair supplies one vote for the same two-letter swap either way.
    # For these anchors the largest tally for each letter is unambiguous.
    tallies = collections.Counter(tuple(sorted((a,b))) for a,b in zip(left,right) if a != b)
    key = {}
    for (a,b), support in sorted(tallies.items(),key=lambda row:(-row[1],row[0])):
        if a not in key and b not in key:
            key.update({a:b,b:a})
    return key

def lcs(a,b):
    prev=[0]*(len(b)+1)
    for letter in a:
        curr=[0]
        for i,ch in enumerate(b):
            curr.append(prev[i]+1 if letter==ch else max(curr[-1],prev[i+1]))
        prev=curr
    return prev[-1]

def calibration(key, tests):
    def concordance(k):
        return sum(lcs(decode(k,c),p) for c,p in tests)
    hit=concordance(key)
    # Random involutions have the same number of known letters as their tested key.
    used=sorted(key)
    rnd=random.Random(2909)
    scores=[]
    for unused in range(2000):
        letters=used[:];rnd.shuffle(letters)
        trial={}
        for i in range(0,len(letters),2):
            a,b=letters[i:i+2];trial.update({a:b,b:a})
        scores.append(concordance(trial))
    return dict(matched=hit,possible=sum(len(p) for _,p in tests),random_best=max(scores),
                random_median=sorted(scores)[len(scores)//2],at_least_observed=sum(x>=hit for x in scores),
                control_trials=len(scores))

def paired(k):
    return ' '.join(a+b for a,b in sorted(k.items()) if a<b)

def report():
    # No target letters enter the fits or the held-out comparisons.
    a,p=pairs[2]
    k12=fit_reciprocal(a[1:],p[1:])
    # Two remaining letters could be fixed points or paired. Their exchange is
    # corroborated by the independently copied MATTHEW (cipher y -> plain h).
    missing=sorted(set(string.ascii_lowercase)-set(k12));assert missing==['h','y']
    full12={**k12,'h':'y','y':'h'}
    b,q=pairs[3]
    b_suffix=b[25:]
    q_suffix='vernmentlandatbagtirstop'
    k16=fit_reciprocal(b_suffix,q_suffix)
    # b[0] is before the name; leave it out of the prior-word control.
    # HEW[N]SON and i/j are the original spellings/normalization tested.
    b_control=(b[1:17],'hewnsonhasjustin')
    full16={**k16,'z':'c','c':'z'}   # middle of inspected; verify separately
    assert all(k16.get(a)==b for a,b in zip('mubt','hesn'))
    variants=['wftzkccuqkknpbyxpoytxuota','wftzkccugkknpbyxpoytxuota',
              'wftzkccuqkkupbyxpoytxuota','wftzkccugkkupbyxpoytxuota']
    result={'training12':{'cipher':a[1:],'plain':p[1:],'key_pairs':paired(k12),
            'direct_matches':sum(x==y for x,y in zip(decode(k12,a[1:]),p[1:])),
            'length':len(p[1:]),'held_out':[{'decoded':decode(k12,c),'clear_copy':p} for c,p in pairs[:2]],
            'holdout_LCS_control_no_hy':calibration(k12,pairs[:2]),'full_table':paired(full12)},
            'training16':{'cipher_suffix':b_suffix,'clear_suffix':q_suffix,'key_pairs':paired(k16),
            'decoded_suffix':decode(k16,b_suffix),'direct_matches':sum(x==y for x,y in zip(decode(k16,b_suffix),q_suffix)),
            'length':len(q_suffix),'held_out':{'cipher':b_control[0],'decoding':decode(k16,b_control[0]),'clear':b_control[1]},
            'holdout_LCS_control':calibration(k16,[b_control]),'full_table_as_attested':paired(full16),
            'partial_decoding':decode(full16,b),'unknown_cipher_letters':sorted(set(string.ascii_lowercase)-set(full16))},
            'target_apply_frozen_keys':[{'cipher':ct,'key12':decode(full12,ct),'key16':decode(full16,ct)} for ct in variants]}
    print(json.dumps(result,indent=2))
    dest=Path(__file__).resolve().parent
    (dest/'results.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':
    report()
