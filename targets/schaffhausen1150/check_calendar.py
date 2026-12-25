"""Compare the nine rays with the fixed Jewish calendar (weekday of Rosh Hodesh, first day where it has two).
Python standard library only. Written for the review of issue #3663, apart from the contributor's program."""
import pathlib, re
# molad-based weekday of Rosh Hodesh
def el(y):
    m=235*((y-1)//19)+12*((y-1)%19)+(7*((y-1)%19)+1)//19
    p=204+793*(m%1080);h=5+12*m+793*(m//1080)+p//1080;q=1080*(h%24)+p%1080
    d=1+29*m+h//24
    a=d
    leap=lambda y:(7*y+1)%19<7
    if q>=19440 or (d%7==2 and q>=9924 and not leap(y)) or (d%7==1 and q>=16789 and leap(y-1)): a=d+1
    if a%7 in(0,3,5): a+=1
    return a
leap=lambda y:(7*y+1)%19<7
def row(y):
    L=el(y+1)-el(y)
    ml=[30,30 if L%10==5 else 29,29 if L%10==3 else 30,29]+([30,30,29] if leap(y) else [30,29])+[30,29,30,29,30,29]
    # first day of RH (30th of previous month if 30)
    d=el(y);o=[];wd=lambda x:x%7+1   # a%7: 0=Sun -> 1
    o.append(wd(d));cur=d
    for i,l in enumerate(ml[:-1]):
        cur+=l
        o.append(wd(cur-1) if l==30 else wd(cur))
    return o

T = {}
for l in (pathlib.Path(__file__).resolve().parent / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('ray'):
        k, v = l.split('\t'); T[int(k[4:])] = v
seen = supplied = 0
for v in T.values():
    supplied += sum(len(re.findall(r'\d', x)) for x in re.findall(r'\[(.*?)\]', v)); seen += len(re.findall(r'\d', v))
print('letters:', seen, 'with', supplied, 'supplied')
def fits(first):
    for k in range(9):
        want = row(first + 3761 + k)
        got = re.sub(r'[\[\] ]', '', re.sub(r'\[.*?\]', lambda m: '.' * len(re.findall(r'\d', m[0])), T[9 - k]).replace('4!', '.')).replace('_', '.')
        if not re.match(got, ''.join(map(str, want))): return False
    return True
print('first years 1000-1300 that fit every clear letter (the slip and the left-out letter aside):', [y for y in range(1000, 1300) if fits(y)])
