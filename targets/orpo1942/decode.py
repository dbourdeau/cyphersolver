#!/usr/bin/env python3
"""Read the recovered Orpo key and verify the raw G.P.D. 665 decryption.

Python 3, standard library only. Nothing here normalizes German or guesses
lost letters. All pair labels in the output use transmission order.
"""
import argparse
import csv
import hashlib
import io
import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ABC = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def make_tables(key):
    a, b = key['A'], key['B']
    require(key['alphabet'] == ABC, "Expected the 25-letter alphabet with I and J combined")
    for square in a, b:
        require(''.join(sorted(square)) == ABC, "Each box must be a permutation")
    require(key['same_row_encryption_shift'] == 1 and key['rounds'] == 2, "Expected DK² with shift +1")
    enc, dec = {}, {}
    for first, second in itertools.product(ABC, repeat=2):
        pair = first + second
        x, y = first, second
        for _ in range(2):
            r, i = divmod(a.index(x), 5)
            s, j = divmod(b.index(y), 5)
            shift = int(r == s)
            x, y = b[5*r+(j+shift) % 5], a[5*s+(i+shift) % 5]
        require(x+y not in dec, "Ciphertext collision")
        enc[pair] = x+y
        dec[x+y] = pair
    require(len(dec) == 625, "Expected 625 distinct digraphs")
    return enc, dec


def positions(n, width):
    require(n % 2 == 0 and width > 0, "Invalid length or line width")
    for start in range(0, n, 2*width):
        half = min(width, (n-start)//2)
        for col in range(half):
            yield start+col, start+col+half


def decipher(ct, width, enc, dec):
    require(set(ct) <= set(ABC+'.'), "Unexpected symbol in ciphertext")
    msg = ['?'] * len(ct)
    verified = ['.'] * len(ct)
    changes, rows = [], []
    for k, (i, j) in enumerate(positions(len(ct), width)):
        idx = 2*k
        pair = ct[idx:idx+2]
        if '.' in pair:
            changes.append(dict(ct_offset=idx, received=pair, pt_offsets=[i,j]))
            rows.append((k,idx,pair,i,j,'??','','erasure'))
            continue
        plain = dec[pair]
        msg[i], msg[j] = plain
        rows.append((k,idx,pair,i,j,plain,enc[plain],'verified'))
    # Read the plaintext back from its two lines, independently of the loop above.
    for start in range(0, len(msg), 2*width):
        block = msg[start:start+2*width]
        h = len(block)//2
        for col, (a, b) in enumerate(zip(block[:h], block[h:])):
            off = start+2*col
            if '?' in (a, b):
                require('.' in ct[off:off+2], "Extra erasure")
                continue
            transmitted = enc[a+b]
            require(transmitted == ct[off:off+2], "Round trip failed at "+str(off))
            verified[off:off+2] = transmitted
    return dict(ciphertext=ct, raw_plaintext=''.join(msg), reencrypted_known_pairs=''.join(verified),
                verified_pairs=len(rows)-len(changes), erasures=changes), rows


def csv_string(header, rows):
    stream = io.StringIO(newline='')
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue()


def outputs():
    key = json.loads((HERE/'key.json').read_text(encoding='utf-8'))
    data = (HERE/'ciphertext.txt').read_bytes()
    source = [line.split() for line in data.decode('ascii').splitlines() if line.strip()]
    require(len(source) == len(dict(source)) == 8, "Missing or duplicate slice")
    enc, dec = make_tables(key)
    parts, rows = {}, []
    for tag, ct in source:
        v, local = decipher(ct, key['width'], enc, dec)
        parts[tag] = v
        rows.extend([(tag,)+r for r in local])
    count = sum(x['verified_pairs'] for x in parts.values())
    distinct = len({r[3] for r in rows if r[-1]=='verified'})
    erasures = sum(len(x['erasures']) for x in parts.values())
    require((count, distinct, erasures) == (552,277,2), "Unexpected coverage")
    record = dict(key=key, source_sha256=hashlib.sha256(data).hexdigest(),
                  transmitted_order=True, zero_based_offsets=True, possible_pairs=len(dec),
                  verified_pairs=count, distinct_received_pairs=distinct, erased_pairs=erasures, slices=parts)
    lines = ''.join(tag+'\t'+v['raw_plaintext']+'\n' for tag, v in parts.items())
    files = {'raw.txt': lines, 'solution.json':json.dumps(record,ensure_ascii=False,indent=2)+'\n',
             'pairs.csv':csv_string(['slice','pair_index','ct_offset','received','pt_top','pt_bottom',
                                     'plain_pair','reencrypted','status'],rows),
             'table.csv':csv_string(['ciphertext','plaintext'],sorted(dec.items()))}
    return files, record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check',action='store_true',help='check all four supplied raw decryption artifacts')
    mode.add_argument('--rebuild',action='store_true',help='write the four derived raw decryption files')
    args = parser.parse_args()
    files, record = outputs()
    if args.check:
        for name, text in files.items():
            require((HERE/name).read_bytes() == text.encode('utf-8'), "File differs from decryption: "+name)
        print('All four derived files match.')
    elif args.rebuild:
        for name, text in files.items():
            (HERE/name).write_bytes(text.encode('utf-8'))
    else:
        print(files['raw.txt'],end='')
    print('625 distinct mappings. 552 complete pairs re-encrypt exactly. 2 damaged pairs left open.')


if __name__ == '__main__':
    main()
