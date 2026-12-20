#!/usr/bin/env python3
"""Independent implementation check of the stored line-level replay and audit.

This verifies arithmetic, file alignment, and key membership. It is not a
second paleographic reader and cannot establish the correctness of a reading.
"""
import csv
import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE=Path(__file__).resolve().parent
LINE=re.compile(r'^[RV][0-9]{2} ')


def data(path):
    with path.open(newline='',encoding='utf-8') as f:
        return list(csv.DictReader(f,delimiter='\t'))


def tokenized(path):
    result={}
    for row in path.read_text().splitlines():
        if LINE.match(row):
            id_,bounds,body=row.split(' ',2)
            assert id_ not in result
            result[id_]=re.findall(r'\{[^}]*\}|\S+',body)
    return result


def plaintext(path):
    out={}
    for row in path.read_text().splitlines():
        if LINE.match(row):
            lid,value=row.split(' ',1)
            assert lid not in out
            out[lid]=value
    return out


def main():
    key=defaultdict(list)
    for r in data(HERE/'key_gabbrielli24.tsv'):
        key[r['sign_id']].append(r['value'].upper())
    assert all(len(v)==1 for v in key.values())
    actual=tokenized(HERE/'key_guided_transcription.txt')
    assert len(actual)==52
    candidate=plaintext(HERE/'key_guided_decipherment.txt')
    strict=plaintext(HERE/'key_guided_direct_only.txt')
    assert actual.keys()==candidate.keys()==strict.keys()
    count=Counter()
    for lid,tokens in actual.items():
        full=[];direct=[]
        for g in tokens:
            if g.startswith('{') or g=='[...]':
                full.append(g);direct.append(g);count['cleartext' if g.startswith('{') else 'gaps']+=1
            elif g=='?':
                full.append('[?]');direct.append('[?]');count['unassigned']+=1
            elif g.endswith('?'):
                val,=key[g[:-1]]
                full.append('['+val+'?]');direct.append('[?]');count['candidate']+=1
            else:
                val,=key[g]
                full.append(val);direct.append(val);count['direct']+=1
        assert ''.join(full)==candidate[lid],lid
        assert ''.join(direct)==strict[lid],lid
    print('52/52 line transcriptions replay exactly in both candidate and direct-only output.')
    for k,v in sorted(count.items()):print(f'{k}: {v}')
    # Audit coverage by exact slice of each unchanged source. Nothing may disappear.
    source={}
    for filename in ['frozen_transcription.txt','frozen_v11_v26.txt']:
        for lid,tokens in tokenized(HERE/filename).items():source[lid]=(filename,tokens)
    grouped=defaultdict(list)
    for row in data(HERE/'guided_audit.tsv'):grouped[row['line']].append(row)
    assert source.keys()==grouped.keys()
    audited=0
    for lid,(filename,tokens) in source.items():
        next_start=1;rebuilt=[]
        for row in grouped[lid]:
            start,end=int(row['start']),int(row['end'])
            assert row['source_file']==filename
            assert start==next_start and start<=end<=len(tokens)
            assert row['frozen_tokens']==' '.join(tokens[start-1:end])
            rebuilt.extend(re.findall(r'\{[^}]*\}|\S+',row['sheet_ids']))
            next_start=end+1
            audited+=1
        assert next_start==len(tokens)+1
        assert rebuilt==actual[lid]
    print(f'Audit: {audited} source spans, exact coverage and no overlaps across 52 lines.')
    for filename in ['frozen_transcription.txt','frozen_v11_v26.txt']:
        rows=tokenized(HERE/filename)
        signs=[t for ts in rows.values() for t in ts if not t.startswith('{') and t!='[...]']
        flagged=[t for t in signs if '?' in t]
        clean=[t for t in signs if '?' not in t]
        gaps=sum(t=='[...]' for ts in rows.values() for t in ts)
        print(f'{filename}: {len(rows)} lines; {len(signs)} tokens; {len(flagged)} flagged; {gaps} gaps; {len(set(signs))} exact forms incl. ? flags; {len(set(clean))} clean forms')
        for seq in [('p','hookoval','dash2'),('dash2^m','n','p','hookoval','dash2'),('loop^s','tri','eight^o','eight^v')]:
            repeats=sum(tuple(ts[i:i+len(seq)])==seq for ts in rows.values() for i in range(len(ts)-len(seq)+1))
            print('  clean exact repeat', ' '.join(seq), repeats)
    for row in (HERE/'frozen_checksums.sha256').read_text().splitlines():
        expected,filename=row.split(maxsplit=1)
        assert hashlib.sha256((HERE/filename).read_bytes()).hexdigest()==expected,filename
    print('Frozen inputs, key, initial map and initial raw decode: recorded SHA-256 values match.')


if __name__=='__main__':main()
