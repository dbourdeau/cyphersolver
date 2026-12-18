"""Small independent replay. Needs no key search, language file or other repository checkout."""
from data import *
import string,re
def obj(name):
    return json.loads(Path(name+'.json').read_text())
def run():
    # Independent explicit order of the 13 outlines, no look-up in the inferred key.
    order=(31,33,34,1,2,3,4,5,6,7,8,9,32)
    k=[x+b for x in order for b in (0,10)]
    mapping={x:y for x,y in zip(k,string.ascii_uppercase)}
    alphabet=obj('alphabet')
    assert alphabet['key']==k and alphabet['winners']==1
    assert alphabet['link']['assignment']==[0,2,1,3,4,5,6,7,8]
    assert len(alphabet['variants'])==16
    assert [a['candidates']for a in alphabet['leave_one_out']]==[1]*8+[2]
    assert alphabet['orders_with_ABC']==6
    keyrows=list(csv.DictReader(open('key.csv')))
    assert len(keyrows)==39 and {int(r['signe']):r['sortie_brute'] for r in keyrows if r['sortie_brute']!='·'}==mapping
    assert sum(int(x['bas'])+int(x['marges']) for x in keyrows)==282
    assert all(int(x['points'])==2 for x in keyrows if x['sortie_brute']=='·')
    assert {x['sortie_brute'] for x in keyrows if x['statut']=='absent, prédit'}==set('JVWX')
    a=obj('reading')
    clean=[r for r in Path('decryption.txt').read_text().splitlines() if r and not r.startswith('#')]
    assert len(clean)==54 and len(a)==18
    ct=[list(map(int,r.split()))for r in Path('ciphertext.txt').read_text().splitlines() if not r.startswith('#')]
    assert ct==P+M
    tbl=list(csv.DictReader(open('readings.csv')))
    assert [int(r['signe'])for r in tbl]==flat(ct)
    cov=obj('coverage')
    assert cov['total']==282 and cov['uncertain']==sum(bool(r['remarque'])for r in tbl)==8
    assert cov['flagged_positions']==[r['ligne']+'.'+r['position']for r in tbl if r['sens_retenu']=='0']
    assert cov['flagged']==len(cov['flagged_positions'])==24
    assert cov['retained']==sum(int(r['sens_retenu'])for r in tbl)==258
    assert cov['fillers']==sum(r['sortie_brute']=='·' for r in tbl)==99
    assert cov['letters']==sum(r['statut']=='lettre' for r in tbl)==159
    spaced=Path('reading.txt').read_text().splitlines()
    words=[w for line in spaced if re.match(r'^[1-9]\s',line) for w in line.split()[2:]]
    clean_words=sum('[' not in w for w in words)
    assert (clean_words,len(words))==(15,27)
    assert cov['words']==dict(cipher_words=27,holes=12,clean=15,read_share=clean_words/len(words))
    for i,(r,rec) in enumerate(zip(ct,a,strict=True)):
        letters=[mapping.get(v,'·') for v in r]
        assert clean[3*i]==fmt(r) and clean[3*i+1].split()==letters
        s=''.join(letters).replace('·','')
        assert s==rec['raw']==clean[3*i+2]==re.sub('[^A-Z]','',rec['spaced'])
        assert any(line.split('   ',1)==[rec['id'],rec['spaced']] for line in spaced)
        assert [x['ch'] for x in rec['cells']]==letters
        assert [x['sortie_brute']for x in tbl if x['ligne']==rec['id']]==letters
        assert s[0]==('ABCDEFGHIACBDEFGHI'[i])
        if i>=9:assert len(s)==1
        else:assert a[codes.index(rec['side'])+9]['raw']==s[0]
        # Re-encode only real letters. A filler is irrecoverable without its stored identity.
        assert [k[ord(c)-65] for c in s]==[v for v in r if v in mapping]
        assert [v if c=='·' else k[ord(c)-65] for c,v in zip(letters,r)]==r
    assert [r['raw'] for r in a[:9]]==alphabet['lines']
    assert [r['raw'] for r in a[9:]]==alphabet['margins']
    assert obj('roster')['as_good']==1 and obj('roster')['best']==13
    for v in obj('readback').values():
        assert v['control']['rank']==v['photo']['rank']==1
        assert v['photo']['best_key']==k and v['photo']['ties']==1
        assert v['photo']['omit_one']==[1]*9 and v['photo']['fourgrams']==134
    print('OK · A–I · 183 letter positions round-trip · 99 probable nulls · 24 sense reservations')
if __name__=='__main__':run()
