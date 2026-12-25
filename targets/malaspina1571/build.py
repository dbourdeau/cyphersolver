"""Lay the cipher words of transcription.txt beside every letter the key allows.  python3 -I -B build.py > decryption.txt"""
import os,re
H=os.path.dirname(os.path.abspath(__file__))
K={'0':'p','1':'rf','1.':'r','2':'ed','2:':'ac','3':'os','4':'ib','5':'nu','8':'tm','9':'lg','h':'h'}
C={'5 5':'che','3 3':'et','9 1 3:':'io','0 2 3:':'il','3 2 3:':"del ch'",'5 2 3:':'gli','4 8 4:':'S. Altezza','5 3 4:':'Duca di Fiorenza',
   '8 4 9:':"l'Ambasciatore",'9 3 4:':'di Ferrara','9 9':'del','1 1 5 2 3:':'quegli','4 1 5 4':'qui'}
print('# Every value the key allows, unedited: n/u = the sign 5 may be n or u. {..} = word code. / = a line of the letter ends inside the word. [..] = signs hidden under the folded slip (line beginnings) or a repair.')
join=False; buf=[]
def out(w):
    j=' '.join(w).replace(' /','').replace('[..] ','').strip()
    return '{'+C[j]+'}' if j in C else ' '.join(x if x in('/','[..]') else '/'.join(K[x]) for x in w)
for ln in open(os.path.join(H,'transcription.txt')):
    t=ln.split(); name=t[0]; s=re.sub(r'<([^>]*)>',lambda m:'<'+m[1].replace(' ','_')+'>',' '.join(t[1:])).split()
    row=[]; w=['/'] if join else []; join=False
    for x in s+['END']:
        if x in ('7-','b-','q','d',',','=','END') or x[0]=='<':
            if x=='=': w.append('/'); join=True
            if w: row.append((' '.join(y for y in w if y!='/'),out(w))); w=[]
            if x[0]=='<': row.append(('',x.replace('_',' ')))
        else: w.append(x)
    print(name+': '+' | '.join((a+' = ' if a else '')+b for a,b in row))
