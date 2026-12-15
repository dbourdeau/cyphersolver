from collections import Counter
import csv
import json
import random

from continuation import run
from transfer import (HERE, RAW, LOCK, PASS_ORDER, MASK_SEED, ORDER_SEED, Polish,
                      key_digest, load_mask, orient, validate_mask, sample_masks)


def main():
    with (RAW/'february_continuation.tsv').open() as handle:
        rows=list(csv.DictReader(handle,delimiter='\t'))
    assert [int(r['row']) for r in rows]==list(range(7,14))
    rows=[r['groups'].split() for r in rows]
    assert all(len(row)==20 for row in rows)
    data=json.loads(LOCK.read_text()); assert data['key_sha256']==key_digest()
    base=load_mask();rotation=data['rotation']//90;mirror=data['mirror']
    actual=orient(base,rotation,mirror);model=Polish()
    score,paths=run(model,rows,actual,6)
    rng=random.Random(ORDER_SEED+4)
    nulls=[]
    for i in range(999):
        nulls.append(('within row',i+1,run(model,[rng.sample(r,len(r)) for r in rows],actual,6)[0]))
    for i,mask in enumerate(sample_masks(199,MASK_SEED,validate_mask(base)),1):
        nulls.append(('physical C4',i,run(model,rows,orient(mask,rotation,mirror),6)[0]))
    count=Counter(k for k,_,s in nulls if s>=score)
    estimates={'score':score,'row_null_ge':count['within row'],'stencil_null_ge':count['physical C4'],
               'row_null_max':max(v for k,_,v in nulls if k=='within row'),
               'stencil_null_max':max(v for k,_,v in nulls if k=='physical C4')}
    (HERE/'february-score.json').write_text(json.dumps(estimates,indent=2)+'\n')
    with (HERE/'february-replay.tsv').open('w') as f,(HERE/'february-nulls.tsv').open('w') as n:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['pass','row','column','token'])
        for p,items in zip(PASS_ORDER,paths):
            writer.writerows((p,*item) for item in items)
            print(p,' '.join(t for _,_,t in items))
        writer=csv.writer(n,delimiter='\t',lineterminator='\n')
        writer.writerow(['null','trial','score']);writer.writerows(nulls)
    print(estimates)

if __name__=='__main__':
    main()
