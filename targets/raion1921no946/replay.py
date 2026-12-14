"""Replay the provisional preparation and width-12 transposition of no. 946."""
import argparse
import csv
from io import StringIO
import json
from pathlib import Path
import statistics

HERE = Path(__file__).resolve().parent
VERIFY = HERE / 'verification'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key':'key.json','transcription':'source-body.txt','reading':'segments.tsv'}


def rows(path):
    return list(csv.DictReader(path.read_text(encoding='utf-8').splitlines(),delimiter='\t'))


def tsv(fields,values):
    page=StringIO()
    writer=csv.writer(page,delimiter='\t',lineterminator='\n')
    writer.writerow(fields)
    writer.writerows(values)
    return page.getvalue()


def ink():
    cells=[]
    for line,content in enumerate((HERE/SOURCES['transcription']).read_text(encoding='utf-8').upper().splitlines(),1):
        for group,token in enumerate(content.split(),1):
            cells.extend((line,group,place,symbol) for place,symbol in enumerate(token,1))
    assert len(cells)==245 and [i for i,c in enumerate(cells,1) if c[-1]=='?']==[16]
    assert len({(r,g) for r,g,_,_ in cells})==49
    return cells


def prepare(cells):
    wire=[(i,c[-1]) for i,c in enumerate(cells,1)]
    for edit in rows(HERE/'source-to-model-edits.tsv'):
        source=int(edit['source_cell'])
        i=next(k for k,(p,_) in enumerate(wire) if p==source)
        symbol=edit['character']
        if edit['action']=='insert_after':
            wire.insert(i+1,(None,symbol))
        elif edit['action']=='omit':
            assert wire[i]==(source,symbol)
            wire.pop(i)
        else:
            raise ValueError(edit)
    assert len(wire)==243 and wire[64]==(None,'?')
    assert {i for i in range(1,246)}-{p for p,c in wire}=={130,244,245}
    return wire


def transposed(wire):
    key=json.loads((HERE/SOURCES['key']).read_text(encoding='utf-8'))
    order=key['wire_block_for_each_plain_column_zero_based']
    width=key['width']
    assert sorted(order)==list(range(width)) and width==12
    placed=[None]*len(wire)
    read=iter(enumerate(wire,1))
    for block in range(width):
        column=order.index(block)
        for slot in range(column,len(wire),width):
            placed[slot]=next(read)
    assert next(read,None) is None
    return placed,order


def source_check():
    original=ink()
    model=prepare(original)
    actual,order=transposed(model)
    transcript=''.join(c for _,(p,c) in actual)
    wire=''.join(c for p,c in model)
    fixed=json.loads((VERIFY/'selected-fit.json').read_text(encoding='utf-8'))
    assert fixed['order']==order and fixed['width']==len(order)
    assert fixed['positions']==len(actual) and fixed['unknown']==transcript.count('?')
    assert fixed['stream']==wire==(VERIFY/'6711t.txt').read_text(encoding='utf-8').strip()
    assert fixed['plaintext']==transcript==(HERE/'fitted-letter-stream.txt').read_text(encoding='utf-8').strip()
    assert fixed['position_map']==[i-1 for i,_ in actual]
    assert fixed['ink_positions']==[p for _,(p,_) in actual]
    return original,actual,transcript,fixed


def segments(transcript):
    end=0
    s=rows(HERE/SOURCES['reading'])
    for row in s:
        start,stop=int(row['start']),int(row['end'])
        assert start==end+1 and stop>=start
        assert transcript[start-1:stop]==row['source']
        if row['class'] in {'exact','exact_bound','protocol_exact'}:
            assert row['translit']==row['source']
        end=stop
    assert end==len(transcript)
    return s


def levenshtein(first,second):
    prev=list(range(len(second)+1))
    for i,x in enumerate(first,1):
        curr=[i]
        for j,y in enumerate(second,1):
            curr.append(min(prev[j]+1,curr[-1]+1,prev[j-1]+(x!=y)))
        prev=curr
    return prev[-1]


def mechanical():
    original,actual,transcript,fixed=source_check()
    return [('946', [[(c, None if c=='?' else c) for c in row['source']] for row in segments(transcript)])]


def reading():
    original,actual,transcript,fixed=source_check()
    return {'946':' '.join(row['translit'] if row['class']=='exact' else '#'*len(row['source'])
                           for row in segments(transcript))}


def audit():
    source,projected,text,fixed=source_check()
    measure=segments(text)
    for archived in rows(VERIFY/'source-line-counts.tsv'):
        line=int(archived['row'])
        ink_row=[(g,k,c) for r,g,k,c in source if r==line]
        assert len(ink_row)==int(archived['slots'])
        assert len({g for g,_,_ in ink_row})==int(archived['groups'])
        assert sum(c=='?' for _,_,c in ink_row)==int(archived['unresolved'])
    counts={row['class']:sum(s['class']==row['class'] for s in measure) for row in measure}
    exact=[(int(row['start']),int(row['end'])) for row in measure if row['class']=='exact']
    exact_cells=[p for a,b in exact for _,(p,_) in projected[a-1:b]]
    assert len(exact)==8 and len(set(exact_cells))==37 and None not in exact_cells
    assert [text[a-1:b] for a,b in exact]==['LEJAVE','FIRMY','V','SHESTQ','CENA','VYSOKA','I','RESHENIE']
    assert counts=={'unassigned':5,'exact':8,'inferred':19,'conjectural':2,'exact_bound':1,
                   'gap':1,'protocol_inferred':1,'protocol_exact':1}
    experiments=rows(VERIFY/'scores.tsv')
    assert [int(row['trial']) for row in experiments]==list(range(100))
    scores=[float(row['score']) for row in experiments]
    assert scores==[fixed['trial_score'],*fixed['control_scores']]
    assert all(s<scores[0] for s in scores[1:])
    for r in rows(VERIFY/'fit-alternatives.tsv'):
        start,stop=int(r['start']),int(r['end'])
        assert r['observed']==text[start-1:stop]
        assert levenshtein(r['observed'],r['candidate'])==int(r['edits'])
    earlier=(VERIFY/'245-trial-projection.txt').read_text(encoding='utf-8').strip()
    assert len(earlier)==245 and earlier.endswith('STOPXXXET')
    stop=0
    for r in rows(VERIFY/'245-trial-alignment.tsv'):
        a,b=map(int,r['positions'].split('-'))
        assert a==stop+1 and r['literal']==earlier[a-1:b]
        stop=b
    assert stop==len(earlier)
    for r in rows(VERIFY/'245-trial-alternatives.tsv'):
        start,stop=int(r['start']),int(r['end'])
        assert r['literal']==earlier[start-1:stop]
        assert len(r['literal'])==len(r['candidate'])
        assert sum(a==b for a,b in zip(r['literal'],r['candidate']))==int(r['exact'])
        assert int(r['exact'])+int(r['conflicts'])==len(r['literal'])
    cited_readings=[line[2:] for line in (HERE/'READING.md').read_text(encoding='utf-8').splitlines()
                    if line.startswith('> ')]
    assert len(cited_readings)==2
    for name,literal in zip(('reading-ru.txt','translation-en.txt'),cited_readings):
        assert (HERE/name).read_bytes()==(literal+'\n').encode('utf-8')
    placed={p:(i,wire) for i,(wire,(p,c)) in enumerate(projected,1) if p is not None}
    source_table=tsv(('source_cell','row','group','in_group','letter','status','working_wire','projection'),
        [(i,r,g,s,c,'retained' if i in placed else 'omitted in trial',placed.get(i,('',''))[1],placed.get(i,('',''))[0])
         for i,(r,g,s,c) in enumerate(source,1)])
    fit_table=tsv(('projection','working_wire','source_cell','source_coordinate','character','status'),
        [(i,w,p or '',f'r{source[p-1][0]}g{source[p-1][1]}p{source[p-1][2]}' if p else '',c,
          'inserted placeholder' if p is None else 'source unread' if c=='?' else 'source letter')
         for i,(w,(p,c)) in enumerate(projected,1)])
    print('Five rows, 49 source groups, 245 source cells. Source damage at 16.')
    print('Trial: 243 projected slots, unknowns at 53 (inserted) and 188 (from source 16).')
    print('Eight exact words cover 37 source cells. Counts exclude both STOP candidates and boundary-dependent SO.')
    print(f'Selected score {scores[0]:.6f}; 99 controls, mean {statistics.mean(scores[1:]):.6f}, max {max(scores[1:]):.6f}, 0 at or above the selected fit.')
    return {'source-ledger.tsv':source_table,'projection-ledger.tsv':fit_table,
            'source-cells.txt':''.join(' '.join(c for rr,g,p,c in source if rr==r)+'\n' for r in range(1,6)),
            'cipher-projection.txt':''.join(text[i:i+12]+'\n' for i in range(0,len(text),12)),
            'literal-spans.txt':' '.join(row['source'] for row in measure)+'\n'}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true',help='regenerate the deterministic target files')
    opts=parser.parse_args()
    for name,text in audit().items():
        target=HERE/name
        expected=text.encode('utf-8')
        if opts.write:
            target.write_bytes(expected)
        else:
            assert target.read_bytes()==expected,name


if __name__=='__main__':
    main()
