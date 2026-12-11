#!/usr/bin/env python3
"""Re-decode and re-align the witnesses, verifying the published ledgers."""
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
# New edition uses exact D/P-path decoding with editorial word divisions.
NEW={
    '4394':(468,528), '4399':(119,134), '4400':(99,110),
    '4402':(108,117), '4403':(159,182), '4745':(130,160),
    'existing-decipherments/4424':(25,26), 'existing-decipherments/4742':(23,24),
}
COMPARISONS={
    '4394':{'codex':(458,528),'blind':(460,528)},
    '4399':{'codex':(119,134),'blind':(116,133)},
    '4400':{'codex':(99,109)}, '4402':{'codex':(108,117)},
    '4403':{'codex':(164,182)}, '4745':{'codex':(134,160)},
    'existing-decipherments/4424':{'sibling-only':(20,26)},
    'existing-decipherments/4742':{'without-residual-gloss':(22,24)},
}

def check_reading(d, ledger, language):
    import re, unicodedata
    def norm(s):
        s=unicodedata.normalize('NFD',s.lower())
        if language=='es': s=s.translate(str.maketrans({'v':'u','b':'u','y':'i'}))
        return ''.join(c for c in s if c.isalnum())
    text=(d/f'reading_{language}.md').read_text().split('## Reading\n',1)[1]
    text=re.sub(r'\*[^*]*\*',' ',text)
    marked=[]
    for m in re.finditer(r'\[[^\]]+\]|[A-Za-z]\.[A-Za-z]\.|\b\w+\b',text):
        v=m.group(0)
        marked.extend((norm(w),v.startswith('[')) for w in v.strip('[]?').split())
    expected=[(norm(w),r['status']=='hole') for r in ledger for w in r['word'].split()]
    assert marked==expected,(d,'reading/ledger mismatch')

def check_new(d, key_doc, expected, language, reading=False, allow_empty_slots=False):
    plan=[x for ln in (d/'word_plan.txt').read_text().splitlines()
          if ln.strip() and not ln.startswith('#') for x in ln.split()]
    tx=load_tx(d/'transcription.txt')
    decryption,_,count,ledger=decode_and_count(tx,key_doc['key'],plan,language=language,allow_empty_slots=allow_empty_slots)
    a,n=expected
    assert (count['sure'],count['cipher_words'])==(a,n),(d,count)
    assert (d/'decryption.txt').read_text()==decryption.replace('      \t','\t'),(d,'literal decryption')
    assert rows(d/'words.tsv')==[{k:str(v) for k,v in row.items()} for row in ledger],(d,'ledger')
    result={'sure':a,'cipher_words':n,'holes':n-a,'status':count['status']}
    if reading and d.parent.name=='existing-decipherments':
        result['claim_type']='existing decipherment; candidate catalogue correction'
    assert json.loads((d/'count.json').read_text())==result,(d,'count file')
    if reading: check_reading(d,ledger,language)
    return a,n

def replay_new():
    for tag,expected in NEW.items():
        d=ROOT/tag
        language='nl' if tag.endswith('/4424') else 'es'
        key=json.loads((d/'key.json').read_text())
        assert 'DEL+' not in key['key']
        if tag in ('4394','4745'):
            assert key['sign_aliases']=={'Je':'le'} and 'Je' not in key['key']
            assert key['key']['le']['primary']=='pu' and 'G4' not in key['key']
        counts=[]
        a,n=check_new(d,key,expected,language,reading=True)
        for variant,target in COMPARISONS[tag].items():
            v=d/'comparison'/variant
            vkey=json.loads((v/'key.json').read_text()) if (v/'key.json').exists() else key
            va,vn=check_new(v,vkey,target,language)
            counts.append(f'{variant} {va}/{vn}')
        status='read from existing decipherment' if tag.startswith('existing-') else 'read in part'
        print(f'{tag}: {a}/{n} ({a/n:.2%}), {status}; comparison: '+', '.join(counts))
        # For 4394 and 4399 the image-reconciled reading is not the lower
        # independently reported count. Expose the latter separately.
        if tag in ('4394','4399'):
            low=min(COMPARISONS[tag].values(),key=lambda x:x[0]/x[1])
            print(f'  conservative provider count: {low[0]}/{low[1]} ({low[0]/low[1]:.2%})')
    d=ROOT/'existing-decipherments/4742'
    aligned=rows(d/'alignments.tsv')
    train=[r for r in aligned if r['alphabet']=='A' and r['source'].startswith('fr2')]
    test=[r for r in aligned if r['alphabet']=='A' and r['source'].startswith('fr5')]
    k={}
    for r in train:
        for c,p in zip(r['cipher'].replace(' ',''),r['plain'].replace(' ','')):
            assert c not in k or k[c]==p
            k[c]=p
    mapped=unknown=bad=0
    for r in test:
        for c,p in zip(r['cipher'].replace(' ',''),r['plain'].replace(' ','')):
            if c not in k: unknown+=1
            elif k[c]==p: mapped+=1
            else: bad+=1
    receipt={'training':'fr2 7 March only','holdout':'fr5 first annotated block 12 March',
             'mapped':mapped,'unknown':unknown,'unmapped_mismatch':bad,'total_aligned':mapped+unknown+bad}
    assert receipt==json.loads((d/'holdout.json').read_text())
    assert (mapped,unknown,bad)==(73,3,0)
    print('4742 annotated holdout: 73/76 mapped, 3 unknown, no contradictory characters')

# The five later witnesses use the original general cipher table of 1635.
# Reconstruct the literal source-cell overlay from the transcribed tables.
def check_sheet():
    d=ROOT/'key1635'
    cells={}
    uncertain={'ble','blo','171','174','214','215','216','sim'}
    for filename in ('alphabet_syllables.tsv','nomenclator.tsv'):
        for r in rows(d/filename):
            sign=r['sign']
            assert sign not in cells
            if sign not in uncertain:
                cells[sign]=r['value']
    for r in rows(d/'operator_forms.tsv'):
        sign,base,op=r['sign'],r['base'],r['operator']
        v=cells[base]
        if op.startswith('final_'):
            assert v[-1].lower() in 'aeiou'
            val=v[:-1]+op[-1]
        elif op=='duplicate':
            val=v+v
        else:
            assert op=='literal' and base.isdecimal()
            val=base
        assert sign not in cells or cells[sign]==val
        cells[sign]=val
    overlay=rows(d/'sheet_extensions.tsv')
    assert len(overlay)==len(cells)
    assert all(r['grade']=='D' and cells[r['sign']]==r['value'] for r in overlay)
    for tag in ('5441','5442','5443','5445','5448'):
        key=json.loads((ROOT/tag/'key.json').read_text())['key']
        assert all(key[t]['values'][v]['grade']=='D' for t,v in cells.items()),tag
    print(f'1635 sheet: {len(cells)} attested cells and operator forms checked against all five late keys')

LATE={'5441':(73,75),'5442':(39,44),'5443':(91,93),
      '5445':(124,129),'5448':(308,309),'5484':(17,21)}

def replay_late():
    check_sheet()
    for tag,expected in LATE.items():
        d=ROOT/tag
        key=json.loads((d/'key.json').read_text())
        a,n=check_new(d,key,expected,'es',reading=True)
        status='read' if a*100>=95*n else 'read in part'
        print(f'{tag}: {a}/{n} ({a/n:.2%}), {status}')
        if tag in ('5441','5442','5443','5484'):
            # The Opus blind ledger records the independent editorial alignment;
            # sum its classifications separately from the mechanical final replay.
            with (d/'comparison/opus/words_opus_blind.tsv').open(encoding='utf-8') as f:
                op=list(csv.DictReader((ln for ln in f if not ln.startswith('#')),delimiter='\t'))
            comparisons={'5441':[(None,73,75)],'5442':[(None,39,44)],
                         '5443':[(None,89,93)],'5484':[('D118',16,21),('D117',16,20)]}
            for witness,ea,en in comparisons[tag]:
                ledger=[r for r in op if witness is None or r['witness']==witness]
                rr=[r for r in ledger if r['opus_status'].startswith('sure')]
                assert sum(int(r['count']) for r in rr)==ea
                assert sum(int(r['count']) for r in ledger)==en
                print(f'  independent review ledger ({witness or tag}): {ea}/{en}')
        if tag in ('5445','5448'):
            v=d/'comparison'/'blind'
            blind={'5445':(117,129),'5448':(298,309)}[tag]
            ba,bn=check_new(v,key,blind,'es',allow_empty_slots=True)
            print(f'  unchanged-key raw blind: {ba}/{bn} ({ba/bn:.2%})')
        if tag=='5448':
            a,n=check_new(d/'comparison'/'initial',key,(307,309),'es')
            print(f'  before the independently recovered syllable: {a}/{n} ({a/n:.2%})')
        if tag=='5484':
            a,n=check_new(d/'D117',key,(17,20),'es',reading=True)
            print(f'  duplicate D.117 (not added): {a}/{n} ({a/n:.2%})')
            for witness,want in ((d,(16,21)),(d/'D117',(15,20))):
                plan=[x for ln in (witness/'word_plan.txt').read_text().splitlines()
                      if ln.strip() and not ln.startswith('#') for x in ln.split()]
                _,_,result,_=decode_and_count(load_tx(witness/'transcription.txt'),key['key'],plan,
                                               reject_signs={'117','Ccap','ir'})
                assert (result['sure'],result['cipher_words'])==want,(witness,result)
                print(f'  without same-letter-only alignments: {want[0]}/{want[1]}')

if __name__=='__main__':
    replay('--write' in sys.argv)
    replay_new()
    replay_late()
