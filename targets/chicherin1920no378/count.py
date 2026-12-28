"""Check reading.md against decryption.txt and count the words that stand as the key gives them."""
import pathlib,re,sys
sys.stdout.reconfigure(encoding='utf8')
D=pathlib.Path(__file__).resolve().parent
dec=''.join(l for l in (D/'decryption.txt').read_text(encoding='utf8').splitlines() if not l.startswith('#'))
blocks=re.findall(r'```\n(.*?)```',(D/'reading.md').read_text(encoding='utf8'),re.S)
grid=''.join(blocks[0].split()); words=blocks[1].split()
txt='';fl=[];b=False
for ch in grid:
    if ch=='[': b=True
    elif ch==']': b=False
    else: txt+=ch; fl.append(b)
assert len(txt)==len(dec)==639
assert all(f or a==c for a,c,f in zip(txt,dec,fl)), 'an unbracketed letter differs from the key output'
assert ''.join(words)==txt
p=ok=0
for w in words:
    ok+=not any(fl[p:p+len(w)]); p+=len(w)
print(f'{sum(not f and a==c for a,c,f in zip(txt,dec,fl))} of 639 cells as received; {ok} of {len(words)} words ({ok/len(words):.1%}) as the key gives them')
