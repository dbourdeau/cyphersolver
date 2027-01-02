"""Ours, written apart from the contributor's program: applies key.tsv to transcription.txt and counts the words.

    python decode.py           writes decryption.txt and words.tsv
    python decode.py --check   compares them with the files here

A word is whole when every sign is visible, has no mark of doubt (? *) and has a value from a table or from a
decipherment of the time that gives the word. Values inferred from the sentence only (status "inferido" in key.tsv) make a hole."""
import csv,re,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
KEY={r['signo']:r for r in csv.DictReader(open(HERE/'key.tsv',encoding='utf-8'),delimiter='\t')}
CUT='[..]'
def sign(t):
    """(letters, hole) for one sign of the copy; letters '' for a sign without value, None when the key has none"""
    if t==CUT: return CUT,True
    part=CUT in t; t=t.replace(CUT,'')
    if t not in KEY and t[-1:] in ('_','T'): return ('',part)
    half=twice=False; doubt=part
    if t not in KEY:
        if t[-1] in '?*': doubt=True; t=t[:-1]
    if t not in KEY and t[-1:] in ('_','T'): return ('',doubt)
    if t not in KEY and re.search(r'\+[ab]$',t): half=True; t=t[:-2]      # the two halves of one doubled vowel
    elif t not in KEY and t.endswith('+'): twice=True; t=t[:-1]
    if t not in KEY: return ('\u00b7'+CUT if part else None),True
    v=KEY[t]['valor']
    if twice: v=v[0]+v if len(v)>1 else v+v                               # a cross above doubles the letter
    if t=='32' and twice: doubt=True                                      # the table of 1610 has rra; the word here wants rara
    return ('\u00b7'+CUT if part else v),doubt or KEY[t]['origen']=='inferido'
def words():
    """[place, [(sign, letters, hole)...]]; clear words have the sign None"""
    out=[];page='';n=0;go=False
    for l in open(HERE/'transcription.txt',encoding='utf-8'):
        l=l.strip()
        if not l or l[0]=='#': continue
        if l[0]=='@': page=l[1:];n=0;continue
        n+=1
        for w in l.split():
            if w[0]=='{': out.append([f'{page}.{n}',[(None,w[1:-1],False)]]);go=False;continue
            s=[(t,)+sign(t) for t in re.sub(r'(?<=\[)\.\.(?=\])','\u2025',w.rstrip('=')).replace('.','\0').replace('\u2025','..').split('\0')]
            if go: out[-1][1]+=s
            else: out.append([f'{page}.{n}',s])
            go=w.endswith('=')
    return [w for w in out if any(v!='' for _,v,_ in w[1])]
def main():
    W=words();rows=[];lines={};tot=whole=0
    for p,s in W:
        v=''.join('\u00b7' if x is None else x for _,x,_ in s)
        if s[0][0] is None: lines.setdefault(p,[]).append('{'+v+'}');continue
        hole=any(h for _,_,h in s);tot+=1;whole+=not hole
        lines.setdefault(p,[]).append(f'<{v}>' if hole else v)
        rows.append(f"{tot}\t{p}\t{'.'.join(t for t,_,_ in s)}\t{v}\t{'hole' if hole else 'whole'}")
    out={'decryption.txt':'# decode.py: transcription.txt with key.tsv. <..> a hole, {..} in clear, [..] hidden by the binding, \u00b7 no value.\n'+''.join(f"{p} {' '.join(w)}\n" for p,w in lines.items()),
     'words.tsv':'n\tplace\tsigns\tletters\tstate\n'+'\n'.join(rows)+f'\n# whole {whole} of {tot}\n'}
    bad=0
    for f,x in out.items():
        if '--check' in sys.argv: same=(HERE/f).read_bytes()==x.encode();bad+=not same;print(f,'same' if same else 'DIFFERENT')
        else: (HERE/f).write_bytes(x.encode())
    n=sum(t is not None for _,s in W for t,_,_ in s)
    print(f'words {tot}, whole {whole} ({whole/tot:.3f}), holes {tot-whole}');sys.exit(bad>0)
if __name__=='__main__': main()
