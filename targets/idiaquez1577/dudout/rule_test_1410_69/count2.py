"""count2.py: words of images 3-6 (../images_3_6/words.tsv) read by the frozen key, or by the key with a given set of sign rules.
A word counts only if every sign with a rule mark in it is covered by a rule of the set and the result is the word of the reading."""
import sys,pathlib,re
H=pathlib.Path(__file__).resolve().parent; I=H.parent/'images_3_6'
sys.path.insert(0,str(I/'scripts')); from decode import load,tok
def n(s):
    s=re.sub(r'[^a-z?]','',s.lower().replace('v','u').replace('j','i').replace('y','i')); return re.sub(r'(.)\1+',r'\1',s.replace('quu','qu'))
def rule(t):
    d,b,mk,s=re.match(r"^(\.?)(\d+)([+.@e|]?)([\^_v'%²†=¨]*)",t).groups()
    if '²' in s: return 'R1'
    if b=='2' and mk: return 'R2'
    if d and b=='7': return 'R3'
    if '=' in s: return 'R4b'
    if '¨' in s: return 'R5'
    if '%' in s: return 'R4c' if b in('30','33','35','36') else 'R4a'
k=load(H.parent.parent/'key_frozen.tsv')
rows=[l.split('\t') for l in (I/'words.tsv').read_text(encoding='utf-8').splitlines()[1:]]
def count(rules):
    c=0; new=[]
    for a,w,sg,_,_,kind in rows:
        if kind in 'SC': c+=1; continue
        if kind!='R': continue
        if n(''.join(tok(t,k,rule(t) in rules) for t in sg.split()))==n(w): c+=1; new.append(w)
    return c,new
if __name__=='__main__':
    for name,r in (('frozen key alone',()),('R1 R3 (passed on 1410,69; R1 also on 1410,65)',('R1','R3')),('R1 R3 R4a R4b (each passed on at least one letter)',('R1','R3','R4a','R4b'))):
        c,new=count(r); print('%s: %d of %d%s'%(name,c,len(rows),' | '+' '.join(new) if new else ''))
