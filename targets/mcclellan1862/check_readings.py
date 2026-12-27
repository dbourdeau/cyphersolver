"""check_readings.py [DIR] [SID...]: check that each reading (DIR/<sid>.md; default reading/ in the target folder, readings/ here) gives, under each '## Section N'
heading, exactly the words the decoder gives for that section, in the same order. Anything in [square brackets] is the
editor's (code names resolved, slips, missing words) and is left out of the comparison, as are capitals, stops, apostrophes,
hyphens, digits in parentheses and the lost-word marks XX, XX2, ZZ. Lines that start with '_' are notes and are not compared.
Also refuses working text: 'NO LINE NUMBER', '? to ?', 'work/', 'gaps', 'not fetched', 'Status:', 'Stops are not added'."""
import sys,os,re,glob,csv
from sections_all import sections
TARGET=os.path.exists('profile.json')          # run in the target folder: reading/, transcription/<sid>.txt, account.tsv
D=sys.argv[1] if len(sys.argv)>1 and os.path.isdir(sys.argv[1]) else ('reading' if TARGET else 'readings')
want=[a for a in sys.argv[1:] if not os.path.isdir(a)]
A=list(csv.DictReader(open('account.tsv' if TARGET else 'work/account.tsv'),delimiter='\t'))
TX={}
for a in A:
    for x in a['tx_file'].split():
        s=x[:9] if re.match(r'\d{3}-\d{4}[ab]$',x[:9]) else x[:8]
        TX.setdefault(s,x)
BAD=['NO LINE NUMBER','? to ?','work/','gaps','not fetched','Status:','Stops are not added']
def norm(s):
    s=re.sub(r'\[[^\]]*\]',' ',s); s=re.sub(r'\(\d+\)',' ',s); s=s.lower().replace('_',' ').replace('-',' ').replace("'",'').replace('\u2019','')
    toks=[re.sub(r'[^a-z0-9&]','',w) for w in s.split()]
    return [w for w in toks if w and w not in ('xx','xx2','zz')]
bad=0; n=0
for f in sorted(glob.glob(os.path.join(D,'*.md'))):
    sid=os.path.basename(f)[:-3]
    if want and sid not in want: continue
    n+=1; txt=open(f).read(); probs=[b for b in BAD if b in txt]
    blocks=re.split(r'^## Section (\d+)[^\n]*\n',txt,flags=re.M)
    secs=sections(sid,f'transcription/{sid}.txt' if TARGET else 'tx/'+TX[sid])
    got={int(blocks[i]):blocks[i+1] for i in range(1,len(blocks),2)}
    for i,x in enumerate(secs):
        if not x['text']: continue
        if i+1 not in got: probs.append(f'section {i+1} missing'); continue
        body=re.split(r'^## ',got[i+1],flags=re.M)[0]
        r=norm(' '.join(l for l in body.splitlines() if not l.startswith('_')))
        d=norm(x['text'])
        if r!=d:
            j=next((k for k in range(min(len(r),len(d))) if r[k]!=d[k]),min(len(r),len(d)))
            probs.append(f"section {i+1}: words differ at {j}: reading '{' '.join(r[j:j+6])}' / decoder '{' '.join(d[j:j+6])}' ({len(r)} vs {len(d)} words)")
    if probs: bad+=1; print(sid,'; '.join(probs))
print(f'{n} readings checked, {bad} with problems')
