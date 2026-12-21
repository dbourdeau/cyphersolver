#!/usr/bin/env python3
"""Build and replay the key-guided all-line candidate transcription.

Only ids present on the Gabbrielli sheet may receive a value. Direct visual
observations are distinguished from uncertain, transferred pre-key labels.
The output retains missing stretches and makes every proposed edit traceable
back to the frozen token span, including deliberate regroupings.
"""
import argparse
import csv
import hashlib
import io
from collections import Counter, defaultdict
from pathlib import Path
from replay import load_tsv, lines, decode

HERE = Path(__file__).resolve().parent


def clean_label(label):
    return label[:-1] if label.endswith('?') else label


def literal(ids, key, include_candidates):
    output = []
    for sign in ids:
        if sign == '[...]' or sign.startswith('{'):
            output.append(sign)
        elif sign == '?':
            output.append('[?]')
        elif sign.endswith('?'):
            value = key[sign[:-1]]['value'].upper()
            output.append(f'[{value}?]' if include_candidates else '[?]')
        else:
            output.append(key[sign]['value'].upper())
    return ''.join(output)


def create():
    key_rows = load_tsv(HERE/'key_gabbrielli24.tsv')
    key = {row['sign_id']: row for row in key_rows}
    assert len(key_rows) == len(key)
    mapping = {}
    for name in ('frozen_shape_map.tsv', 'guided_additions.tsv'):
        for row in load_tsv(HERE/name):
            assert row['sign_id'] in key, row
            mapping[row['frozen_shape']] = row
    overrides = defaultdict(dict)
    for row in load_tsv(HERE/'guided_overrides.tsv'):
        start, end = int(row['start']), int(row['end'])
        signs = row['sign_ids'].split()
        assert all(sign.rstrip('?') in key for sign in signs), row
        assert start not in overrides[row['line']], row
        overrides[row['line']][start] = (end, signs, row['basis'])
    frozen = {}
    for file in ('frozen_transcription.txt', 'frozen_v11_v26.txt'):
        for lid, bounds, tokens in lines(HERE/file):
            frozen[lid] = (file, bounds, tokens)
    assert sorted(frozen) == [f'{side}{i:02}' for side in 'RV' for i in range(1,27)]
    direct_lines = set()
    counts = Counter()
    transcription = ['# Gabbrielli key 24, all-line working transcription.',
                     '# Direct visual proposals use sheet IDs; ? suffix means candidate only.',
                     '# Standalone ? = unassigned, [...] = unsegmented; braces = clear Italian.',
                     '# All candidate values are from sheet-attested sign IDs.']
    candidate = ['# Literal all-line candidate replay (values in [brackets?] are uncertain).',
                 '# [?] = unassigned, [...] = gap; capitals preserve key values, braces preserve clear text.']
    strict = ['# Directly reviewed spans only; transferred candidates are shown as [?].',
              '# Direct visual readings are AI-assisted and remain subject to human review.']
    audit_stream = io.StringIO()
    audit = csv.writer(audit_stream, delimiter='\t', lineterminator='\n')
    audit.writerow(['line','source_file','start','end','frozen_tokens','sheet_ids','literal_candidate','grade','basis'])
    for lid, (file,bounds,tokens) in sorted(frozen.items()):
        i = 0
        line_ids = []
        used = set()
        while i < len(tokens):
            start = i+1
            tok = tokens[i]
            if start in overrides[lid]:
                end, ids, basis = overrides[lid][start]
                assert start <= end <= len(tokens)
                assert all(not x.startswith('{') and x != '[...]' for x in tokens[i:end]), (lid,start,end)
                grade='visual-review'
                direct_lines.add(lid)
                used.add(start)
            elif tok.startswith('{'):
                end,ids,grade,basis=start,[tok],'cleartext','Literal pre-key clear Italian retained'
            elif tok == '[...]':
                end,ids,grade,basis=start,[tok],'gap','Unsegmented pre-key stretch retained'
            else:
                pair = ' '.join(clean_label(x) for x in tokens[i:i+2])
                is_pair = i+1 < len(tokens) and i+2 not in overrides[lid] and pair in mapping
                source = pair if is_pair else clean_label(tok)
                end = start+int(is_pair)
                entry = mapping.get(source)
                if entry:
                    ids = [entry['sign_id']+'?']
                    grade = 'transfer-candidate'
                    basis = entry['basis']
                else:
                    ids = ['?']
                    grade = 'unassigned'
                    basis = 'No unique shape assignment from the existing label and sheet'
            source_tokens = tokens[i:end]
            audit.writerow([lid,file,start,end,' '.join(source_tokens),' '.join(ids),literal(ids,key,True),grade,basis])
            for sign in ids:
                if sign.startswith('{'): counts['cleartext_spans'] += 1
                elif sign == '[...]': counts['gaps'] += 1
                elif sign == '?': counts['unassigned_positions'] += 1
                elif sign.endswith('?'): counts['candidate_signs'] += 1
                else: counts['direct_signs'] += 1
            line_ids.extend(ids)
            i=end
        assert used == set(overrides[lid]), (lid,used,overrides[lid])
        transcription.append(f'{lid} {bounds} '+ ' '.join(line_ids))
        candidate.append(f'{lid} '+literal(line_ids,key,True))
        strict.append(f'{lid} '+literal(line_ids,key,False))
    counts['lines'] = len(frozen)
    counts['lines_with_direct_spans'] = len(direct_lines)
    counts['visual_override_spans'] = sum(len(rows) for rows in overrides.values())
    outputs = {
        'key_guided_transcription.txt': '\n'.join(transcription)+'\n',
        'key_guided_decipherment.txt': '\n'.join(candidate)+'\n',
        'key_guided_direct_only.txt': '\n'.join(strict)+'\n',
        'guided_audit.tsv': audit_stream.getvalue(),
    }
    return outputs, counts


def check_frozen():
    key = {r['sign_id']: r for r in load_tsv(HERE/'key_gabbrielli24.tsv')}
    mapping = {r['frozen_shape']: r for r in load_tsv(HERE/'frozen_shape_map.tsv')}
    report=[]
    for name in ('frozen_transcription.txt','frozen_v11_v26.txt'):
        path=HERE/name
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        report.append(f'# {name} sha256={digest}')
        for spans in (False,True):
            results,counts=decode(path,key,mapping,spans)
            report.append(f'# {"numeric span" if spans else "single token"} replay: {len(results)} lines; ' + ', '.join(f'{k}={v}' for k,v in sorted(counts.items())))
            for lid,bounds,tokens,output,audit in results:
                report.append(f'{lid} {"".join(output)}')
                report.append('  '+' '.join(f'{src}:{val}' for _,_,src,_,val,_ in audit))
            report.append('')
    actual=(HERE/'frozen_blind_decode.txt').read_text()
    assert '\n'.join(report)+'\n' == actual, 'Frozen replay mismatch'
    print('Frozen replay: byte-for-byte match in both modes on both inputs')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    outputs,counts=create()
    for name,value in outputs.items():
        path=HERE/name
        if args.check:
            assert path.read_text()==value,f'{name}: replay mismatch'
        else:
            path.write_text(value,encoding='utf-8')
    check_frozen()
    print('Guided replay:', 'byte-for-byte match' if args.check else 'generated',len(outputs),'files')
    for k,v in sorted(counts.items()): print(f'{k}: {v}')


if __name__=='__main__': main()
