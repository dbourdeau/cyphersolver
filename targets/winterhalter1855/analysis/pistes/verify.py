"""Fast controls on the included results. Does not need scans, corpora or executables."""
from data import *
from certificate import test as proof, digit_dates
from records import fits
from solver import examples,job,negative,trials,languages
from motifs import exact_dots
from pairs import invert,joint
from margins import effect
from hashlib import sha256
from copy import deepcopy
def J(name):return json.loads(Path(name+'.json').read_text())
def verify():
    from check_key import run
    from alphabet import trial as recover
    from roster import compare
    run()
    assert json.loads(json.dumps(recover()))==J('alphabet')
    assert compare(J('alphabet')['lines'])==J('roster')
    assert all(anchors(P)[i] is None for i in test)
    assert len(flat(rows(P,train)))==205 and set(flat(rows(P,test)))-set(flat(rows(P,train)))=={6,29,32}
    assert exact_dots()==J('motifs')['dots']
    assert exact_dots()['per_line']['firsts_in_order']==12
    a=J('ink');assert all(q['blank']['positive']==8 and q['pitch']['positive']==9 for q in a['sensitivity'].values())
    assert all(np.diff(x).tolist()==v['pitch']for x,v in zip(X,a['rows']))
    c=J('certificate')
    for k,data in [('photo',P),('other',W)]:
        assert proof(data)==c[k]['proof'] and c[k]['by_lines']['5']==[]
        assert len(proof(data)['first'])==(7 if k=='photo' else 4) and len(proof(data)['second'])==17
        assert digit_dates(rows(data,train))['solutions']==0
    assert c['sensitivity'].get('date_compatible',0)==0 and c['sensitivity']['versions']==64
    for name,t,m in variants():
        assert not list(fits(rows(t,train),range(2,9),39))
        assert effect(t,m)==J('margins')['variants'][name]['effects']
    for k in range(5):
        for a,b in itertools.product(set(flat(P)),repeat=2):
            assert joint(*invert(a,b,k),k)==a
    t=J('ternary');assert all(t[l]['synthetic']['control_ok']for l in languages)
    r=J('pairs')['results'];assert len(r)==3 and all(len(r[l])==10 for l in r)
    assert all(z['rank']!=[1,1]for q in r.values()for z in q.values())
    # Explicit non-leakage check. Any substitution of the two test rows must leave fits identical.
    alt=deepcopy(P);alt[4]=[27];alt[7]=[1,31,34,43]
    for mode in trials:
        assert job('fr',mode,'photo',P,0)==job('fr',mode,'photo',alt,0)
        for i in train:
            mixed=negative(0)[i];assert mixed[:4]==P[i][:4] and Counter(mixed)==Counter(P[i])
    meta=J('blind.experiment');assert meta['sha256']==sha256(Path('blind.fits').read_bytes()).hexdigest()
    lines=Path('blind.fits').read_text().splitlines();assert len(lines)==2208
    for ln in lines:
        ident,score,r,k=ln.split()
        assert len(k)==55
        if ident.endswith('.photo'):
            mode=ident.split('.')[1]
            present=set(map(int,job('fr',mode,'photo',P,0).split()[3:]))-{0}
            assert present=={i for i,v in enumerate(k)if v!='?'}
    a=list(csv.DictReader(open('blind.ranks.csv')))
    assert len(a)==96
    assert [x['experiment'] for x in a if x['l5_rank']==x['l8_rank']==x['train_rank']=='1']==['fr0.cross']
    ctrl=J('blind.controls')
    assert [sum(v[1]['letters']>=.95*v[1]['target']for k,v in ctrl.items() if k.endswith(s))for s in ('prose','fields')]==[66,42]
    st=J('stability')['fr']
    assert len(st['cross.photo']['known'])==20 and not st['cross.photo']['fixed'] and len(st['cross.ctrl']['fixed'])==18
    assert sum(x['invertible'] for x in st['cross.photo']['roundtrip'])==170
    w=J('witness');assert [sum(q['accuracy'][1]['letters']for q in w[l].values())for l in languages]==[350,103,143]
    for group in w.values():
        for q in group.values():
            assert [[q['key'][x]for x in r]for r in q['s']]==q['t']
            assert next(fits(q['t'],[6])) is not None
    h=J('imprint');assert h['grids']*h['alphabets']==1487616 and len(h['words'])==27
    assert [h['outputs'][l]['ranks']['held']for l in languages]==[9,10,3]
    assert all(h['outputs'][l]['results']['ctrl0']['known'][1]['letters']==40 for l in languages)
    print('OK · 15 of 27 words clean (55.6%) · 12 holes · 282 positions · 64 sensitivity analyses · 96 configurations · 30 record witnesses')
if __name__=='__main__':verify()
