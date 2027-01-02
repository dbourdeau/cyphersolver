"""Rebuild all witnesses, the diplomatic division and the whole-text validation.
Run directly, or via docs/_replay.py. Only --write generates files.
"""
from pathlib import Path
import hashlib, json, re, runpy, sys

D=Path(__file__).resolve().parent
DIVIDED=False
POLYPHONY={}
SOURCES={'key':'key.json','transcription':'texts/*/tape.txt','reading':'texts/*/division.txt'}
def read(path):return (D/path).read_text(encoding='utf-8')
wires=json.loads(read('wires.json'))
key=json.loads(read('key.json'))
K='rows' in key
if K:
    main={f'{i:02}':c for i,c in enumerate(key['rows'][0]['key']) if i}
    auto=main
else:
    def mapping(m):return {k.zfill(2):v for k,v in m.items()}
    main=mapping(key['curated'])
    auto=mapping(key.get('main') or key['automatic'])
cipher=runpy.run_path(str(D/'cipher.py'))
run,edition=cipher['run'],cipher['edition']

def records(n):
    a={}
    for line in read(f'texts/{n}/tape.txt').splitlines():
        if line.startswith('#'):continue
        if line.startswith('@'):
            label=line[1:]
            assert label not in a
            a[label]=[]
        else:a[label].extend(line.split())
    return a

def letter(p,k=main):
    if p=='|':return '|'
    if K and p.isdigit() and (int(p)==0 or int(p)>=30):return '·'
    return k.get(p,'?')

def string(ps,k=main):return ''.join(letter(p,k) for p in ps)

def build(n):
    a=records(n)
    seq=edition(n,a)
    rows=['witness\tfirst_slot\tpairs\tmechanical'+('' if K else '\tautomatic')]
    for r,ps in [(r,run(n,gs,r)) for r,gs in a.items()]+[('division',seq)]:
        for i in range(0,len(ps),20):
            u=ps[i:i+20]
            rows.append(f'{r}\t{i+1}\t{" ".join(u)}\t{string(u)}'+('' if K else '\t'+string(u,auto)))
    return seq,'\n'.join(rows)+'\n'

def output(path,content,write):
    if write:(D/path).write_text(content,encoding='utf-8',newline='\n')
    else:assert read(path)==content,path

def projections(write=False):
    rows=['# model: ru-caw','# source: complete primary texts, one per transmission, first witness in tape.txt']
    for n in wires:
        ps,grid=build(n)
        output(f'texts/{n}/decode.tsv',grid,write)
        a=records(n)
        for r,v in a.items():
            if r not in ('train','development','reserve','transfer'):continue
            for p in run(n,v,r):
                c=letter(p)
                rows.append(p+'\t'+('?' if c in '?|·' else c))
            rows.append('break\t?')
    output('validation.tsv','\n'.join(rows)+'\n',write)

# One token per estimated word. A bare word stands as the key gives it.
# raw~word is read too: the two agree once capitals, hard or soft i, the soft
# sign and doubled letters are set aside (see spelling). raw=proposal marks a
# hole: a word with a wrong or missing figure, or not read, including names,
# doubtful boundaries and entire words supplied by the editor. ! marks service
# matter or padding. An underscore on the left consumes no cipher.
def spelling(s):
    """What the sender leaves out: capitals, the short i, the soft sign, doubled letters."""
    s=s.lower().replace('й','и').replace('ь','')
    return ''.join(c for i,c in enumerate(s) if not i or c!=s[i-1])

def divide(n):
    result=[]
    for line in read(f'texts/{n}/division.txt').splitlines():
        for token in line.split():
            word,sep,proposal=token.partition('~' if '~' in token else '=')
            src=word.removeprefix('!').replace('_','')
            if word.startswith('!'):kind='service'
            elif '~' in token:
                assert spelling(src)==spelling(proposal),(n,token)
                kind='literal'
            elif sep:kind='hole'
            else:kind='literal'
            result.append((src,kind,proposal))
    return result

def compact(s):return s.replace('·','').replace('|','')
def audit(write=False):
    projections(write)
    words=['wire\tstart\tend\tstatus\toutput_without_nulls\teditorial']
    total=right=0
    for n in wires:
        ps,_=build(n)
        plain=string(ps)
        slots=[i for i,c in enumerate(plain,1) if c not in '·|']
        items=divide(n)
        given=''.join(s for s,_,_ in items)
        actual=compact(plain)
        if given!=actual:
            i=next((i for i,(x,y) in enumerate(zip(given,actual)) if x!=y),min(len(given),len(actual)))
            raise ValueError((n,i,given[i:i+36],actual[i:i+36]))
        index=exact=count=0
        text=[]
        for src,status,proposal in items:
            start,end=(slots[index],slots[index+len(src)-1]) if src else ('-','-')
            index+=len(src)
            if status!='service':
                count+=1
                if status=='literal':
                    assert src.isalpha() and compact(plain[start-1:end])==src,(n,src,start,end)
                    exact+=1
            shown=(proposal or src) if status=='literal' else ('[?'+proposal+']' if proposal else '[…]')
            if status=='service':shown=proposal
            if shown:text.append(shown)
            words.append(f'{n}\t{start}\t{end}\t{status}\t{src or "-"}\t{shown or "-"}')
        ru=re.sub(r' +([.,!?])',r'\1',' '.join(text))
        ru=ru.replace('« ','«').replace(' »','»')
        tape=read(f'texts/{n}/tape.txt').splitlines()
        head=tape[1].split('   ',1)[1]
        close=tape[-1].split('   ',1)[1]
        ru='⟨'+head+'⟩ '+ru+' ⟨'+close+'⟩'
        output(f'texts/{n}/ru.txt',ru+'\n',write)
        if not write:
            o=json.loads(read('profile.json'))['outcome']
            item=next(t for t in o['texts'] if t['doc']==n)
            assert (count,count-exact,round(exact/count,6))==(item['cipher_words'],item['holes'],item['read_share']),n
        print(f'{n}  {exact}/{count}   {count-exact} holes')
        total+=count
        right+=exact
    output('words.tsv','\n'.join(words)+'\n',write)
    if not write:
        assert (right,total)==(92,135)
        counted=[t for t in o['texts'] if t.get('state')!='decoded, not read']
        cw=sum(t['cipher_words'] for t in counted)
        rd=sum(t['cipher_words']-t['holes'] for t in counted)
        assert round(rd/cw,6)==o['fraction_read']
    print(f'All transmissions {right}/{total} estimated words. {total-right} holes.')

# docs/_replay strips Cyrillic. Use an injective two-letter transport avoiding
# its i/j and u/v mergers. Compare the diplomatic division, including every
# damaged slot. audit() separately regenerates the marked reading and counts.
def latin(c):
    i='абвгдежзийклмнопрстуфхцчшщыьъэюя'.index(c)
    return 'ab'[i//16]+'abcdefghklmnopqr'[i%16]

def mechanical():
    out=[]
    for n in wires:
        ps,_=build(n)
        out.append((n,[[(p,latin(letter(p)) if letter(p)!='?' else None)
                         for p in ps if letter(p) not in '·|']]))
    return out

def reading():
    audit()
    def display(s,kind,proposal):
        word=''.join(latin(c) if c!='?' else '#' for c in s)
        if kind=='literal':return word
        if kind=='service':return '['+word+']'
        # The review is conservative. Charge each supplied or doubtful word
        # as a hole over its entire observed span. Insertions are in words.tsv.
        return '['+'#'*sum(1 if c=='?' else 2 for c in s)+']'
    return {n:' '.join(display(*w) for w in divide(n)) for n in wires}

if __name__=='__main__':
    if '--write' not in sys.argv:
        for line in read('SHA256SUMS.txt').splitlines():
            digest,name=line.split('  ',1)
            assert hashlib.sha256((D/name).read_bytes().replace(b'\r',b'')).hexdigest()==digest,name
    audit('--write' in sys.argv)
