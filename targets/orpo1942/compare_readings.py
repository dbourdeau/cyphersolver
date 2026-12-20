#!/usr/bin/env python3
"""Pair-level audit of editorial proposals. Does not change the received text."""
from decode import HERE, make_tables, positions, outputs, csv_string, require
import argparse

def compare():
    files, record = outputs()
    key = record['key']
    enc, dec = make_tables(key)
    proposed = dict(l.split() for l in (HERE/'proposed.txt').read_text().splitlines() if l)
    require(set(proposed)==set(record['slices']),"Slice names differ")
    rows = []
    for tag, item in record['slices'].items():
        ct = item['ciphertext']
        raw = item['raw_plaintext']
        reading = proposed[tag]
        require(len(raw)==len(reading), tag+" has different lengths")
        for j, (a,b) in enumerate(positions(len(ct),key['width'])):
            old, new = raw[a]+raw[b], reading[a]+reading[b]
            original = ct[2*j:2*j+2]
            hypothetical = enc[new]
            if old == new:
                require(hypothetical==original,"Unexpected pair")
                continue
            distance = sum(x!=y and x!='.' for x,y in zip(original,hypothetical))
            if '.' in original:
                category = 'inferred gap'
                require(distance==0,"A filled pair contradicts the surviving letter")
            elif tag=='D67a' and j==81:
                category = 'recorded ALT'
                require(hypothetical=='XP',"Scan alternative must be XP")
            elif distance==2:
                category = 'both ciphertext letters differ'
            else:
                category = 'one ciphertext letter differs'
            rows.append((tag,j,2*j,a,b,old,new,original,hypothetical,distance,category))
    return csv_string(['slice','pair_index','ct_offset','pt_top','pt_bottom','raw','proposed',
                       'received','would_encrypt_as','known_ct_differences','category'],rows)

if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--write',action='store_true')
    file = HERE/'edits.csv'
    text = compare()
    if args.parse_args().write:
        file.write_bytes(text.encode('utf-8'))
    else:
        require(file.read_bytes()==text.encode('utf-8'),"Different editorial audit")
        print('Editorial proposals match edits.csv. Both inferred gap pairs preserve the received letters.')
