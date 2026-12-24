# tokeniser v2 (structure rule found during key building): at a group start, 5 = word terminator; 6 = first digit of a 4-digit nomenclator group (any digits, 5 included); otherwise a 2-digit group.
# a lone digit left before a terminator (or at a line/section end) is written 'd!'.
import re,os
from common import sections,digits,TRAIN,HELD
def parse(s):
    words=[];w=[];i=0;n=len(s)
    while i<n:
        c=s[i]
        if c=='5':
            if w: words.append(w); w=[]
            i+=1; continue
        if c=='6' and i+3<n: w.append(s[i:i+4]); i+=4; continue
        if i+1>=n or s[i+1]=='5': w.append(c+'!'); i+=1; continue
        w.append(s[i:i+2]); i+=2
    if w: words.append(w)
    return words
def words_of(rec,skip_damaged=True):
    W=[]
    for h,ls in sections(rec):
        dam='gutter' in h and rec=='R8093'
        if dam:
            if skip_damaged: continue
            for l in ls: W+=parse(digits(l))
        else: W+=parse(''.join(digits(l) for l in ls))
    return W
