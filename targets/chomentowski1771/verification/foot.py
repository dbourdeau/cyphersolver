from collections import Counter
import csv
import json
import random

from continuation import run
from transfer import (HERE, RAW, LOCK, PASS_ORDER, MASK_SEED, ORDER_SEED, Polish,
                      key_digest, load_mask, orient, validate_mask, sample_masks)


def main():
    with (RAW/'biala_foot.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    assert [int(r['row']) for r in rows]==list(range(15,21))
    rows=[r['groups'].split() for r in rows]
    assert all(len(row)==20 for row in rows)
    data=json.loads(LOCK.read_text()); assert data['key_sha256']==key_digest()
    base=load_mask(); rotation=data['rotation']//90; mirror=data['mirror']
    actual=orient(base,rotation,mirror); model=Polish()
    real, paths=run(model,rows,actual,14)
    rng=random.Random(ORDER_SEED+3)
    lines=[]
    for i in range(999):
        lines.append(('within row',i+1,run(model,[rng.sample(r,len(r)) for r in rows],actual,14)[0]))
    for i,mask in enumerate(sample_masks(199,MASK_SEED,validate_mask(base)),1):
        lines.append(('physical C4',i,run(model,rows,orient(mask,rotation,mirror),14)[0]))
    pre=(HERE/'biala-replay.tsv').open()
    context=list(csv.DictReader(pre,delimiter='\t'));pre.close()
    with (HERE/'biala-full-replay.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['pass','source','row','column','token'])
        for p,tokens in zip(PASS_ORDER,paths):
            writer.writerows(r.values() for r in context if r['pass']==str(p))
            writer.writerows((p,'new foot',r,c,t) for r,c,t in tokens)
            print(p,' '.join(t for _,_,t in tokens))
    with (HERE/'foot-nulls.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['null','trial','score']);writer.writerows(lines)
    count=Counter(k for k,_,s in lines if s>=real)
    (HERE/'foot-score.json').write_text(json.dumps({'score':real,'row_null_ge':count['within row'],
      'row_null_max':max(v for k,_,v in lines if k=='within row'),'stencil_null_ge':count['physical C4'],
      'stencil_null_max':max(v for k,_,v in lines if k=='physical C4')},indent=2)+'\n')
    print(real,dict(count))

if __name__=='__main__':
    main()
