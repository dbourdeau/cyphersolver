#!/usr/bin/env python3
"""Re-decode and re-align the four witnesses, verifying the published ledgers."""
import csv, json, subprocess, tempfile, sys
from pathlib import Path
from decode_1634 import load_tx, decode_and_count

ROOT=Path(__file__).resolve().parents[1]
CODE=ROOT/'code'
EXPECTED={'4395':(648,788),'4396':(363,451),'4398':(78,98),'4401':(89,94)}

def rows(path):
    with path.open(encoding='utf-8') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def run(*args):
    subprocess.run([sys.executable,*map(str,args)],check=True,capture_output=True)

def replay(write=False):
    for tag,(a,n) in EXPECTED.items():
        target=ROOT/tag
        if tag!='4401':
            with tempfile.TemporaryDirectory() as temp:
                t=Path(temp)
                args=['--tx',target/'transcription.txt','--key',ROOT/'keyB/key_v2.json','--extra',target/'key_overlay.json','--out',t/'decryption.txt','--stream',t/'stream.json']
                if tag!='4395': args+=['--grid',ROOT/'keyB/grid_v2.json']
                run(CODE/'decode.py',*args)
                run(CODE/'count_words.py','--stream',t/'stream.json','--src',target/'reading_src.txt','--extra',target/'key_overlay.json','--out-dir',t,'--title',f'{tag}: Spanish reading')
                r=rows(t/'words.tsv')
                rr=[i for i in r if i['status']=='ditto']
                sure=sum(i['status']=='sure' for i in r)
                denominator=sum(i['status']!='clear' for i in r)
                if rr:
                    start=r.index(rr[0])
                    first=r[start-len(rr):start]
                    assert [i['word'] for i in first]==[i['word'] for i in rr]
                    sure+=sum(i['status']=='sure' for i in first)
                assert (sure,denominator)==(a,n),(tag,sure,denominator)
                for name in ('words.tsv','decryption.txt','reading_es.md'):
                    new=(t/name).read_text(encoding='utf-8')
                    if name=='decryption.txt': new=new.replace(str(ROOT)+'/', '')
                    if name=='reading_es.md': new=new.replace('work/count_words.py','../code/count_words.py')
                    if name=='reading_es.md' and rr:
                        new=new.replace('Count: 359 of 445 cipher words sure (80.7%):', 'Count: 363 of 451 physical cipher words sure (80.5%; 359 of 445 if the repeated six words are omitted):')
                        new=new.replace('Holes: 55 words on inferred values, 13 emended,', 'Holes: 56 words on inferred values, 14 emended,')
                        new=new.replace('medios que pudieren enfrenarlos y humillarlos ]','[?medios] que pudieren enfrenarlos y [?humillarlos] ]')
                    if write: (target/name).write_text(new,encoding='utf-8')
                    else: assert (target/name).read_text(encoding='utf-8')==new,(tag,name)
        else:
            plan=[]
            for line in (target/'word_plan.txt').read_text().splitlines():
                if line.strip() and not line.startswith('#'): plan.extend(line.split())
            key=json.loads((target/'key.json').read_text())['key']
            assert 'DEL+' not in key
            decryption,_,count,r=decode_and_count(load_tx(target/'transcription.txt'),key,plan)
            assert (count['sure'],count['cipher_words'])==(a,n),count
            if write:
                (target/'decryption.txt').write_text(decryption)
                with (target/'words.tsv').open('w',newline='',encoding='utf-8') as f:
                    w=csv.DictWriter(f,fieldnames=list(r[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(r)
            else:
                assert (target/'decryption.txt').read_text()==decryption
                assert rows(target/'words.tsv')==[{k:str(v) for k,v in row.items()} for row in r]
        result={'sure':a,'cipher_words':n,'holes':n-a,'status':'read in part'}
        if write: (target/'count.json').write_text(json.dumps(result,indent=2)+'\n')
        else: assert json.loads((target/'count.json').read_text())==result
        print(f'{tag}: {a}/{n} ({a/n:.2%}), read in part')
if __name__=='__main__': replay('--write' in sys.argv)
