import csv
from collections import Counter
import json
import random

from transfer import (HERE, RAW, LOCK, PASS_ORDER, MASK_SEED, ORDER_SEED, Polish,
                      key_digest, load_mask, orient, validate_mask, sample_masks, read_witnesses)


def run(model, rows, phase_mask, offset):
    values=[[ (i+offset+1,j+1,group) for i,row in enumerate(rows) for j,group in enumerate(row)
             if phase_mask[i+offset][j]==phase] for phase in PASS_ORDER]
    score=model.measure([[c for _,_,c in group] for group in values])
    return score,values


def main():
    with (RAW/'biala_continuation.tsv').open() as handle:
        rows=list(csv.DictReader(handle,delimiter='\t'))
    assert [int(r['row']) for r in rows]==list(range(7,15))
    rows=[r['groups'].split() for r in rows]
    assert all(len(row)==20 for row in rows)
    lock=json.loads(LOCK.read_text())
    assert lock['key_sha256']==key_digest()
    base=load_mask();model=Polish()
    phase_mask=orient(base,lock['rotation']//90,lock['mirror'])
    score,paths=run(model,rows,phase_mask,6)
    rng=random.Random(ORDER_SEED+2)
    nulls=[]
    for i in range(999):
        nulls.append(('within row',i+1,run(model,[rng.sample(row,len(row)) for row in rows],phase_mask,6)[0]))
    for i,trial in enumerate(sample_masks(199,MASK_SEED,validate_mask(base)),1):
        nulls.append(('physical C4',i,run(model,rows,orient(trial,lock['rotation']//90,lock['mirror']),6)[0]))
    counts=Counter(kind for kind,_,value in nulls if value>=score)
    summary={'score':score,'cell_count':sum(map(len,rows)),
             'row_null_ge':counts['within row'],'mask_null_ge':counts['physical C4'],
             'row_null_max':max(v for k,_,v in nulls if k=='within row'),
             'mask_null_max':max(v for k,_,v in nulls if k=='physical C4')}
    (HERE/'continuation-score.json').write_text(json.dumps(summary,indent=2)+'\n')
    with (HERE/'continuation-nulls.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['null','trial','score']);writer.writerows(nulls)
    with (HERE/'biala-replay.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['pass','source','row','column','token'])
        earlier=run(model,read_witnesses()['144-s18'],phase_mask,0)[1]
        for phase,old,new in zip(PASS_ORDER,earlier,paths):
            for label,items in [('held prior transcription',old),('new continuation',new)]:
                for r,c,token in items:
                    writer.writerow([phase,label,r,c,token])
            print(phase,' '.join(c for _,_,c in old),'|',' '.join(c for _,_,c in new))
    print(summary)


if __name__=='__main__':
    main()
