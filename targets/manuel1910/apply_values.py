"""Put the known values into the three telegrams (code_values.tsv, from telegrams with the words written above the groups).
    python apply_values.py            print the telegrams with their values and the counts
    python apply_values.py --write    also write m0015_decryption.txt, m0019_decryption.txt and m0021_decryption.txt
The result is not a reading: two thirds of the groups have no value."""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
VALUES = {r['group']: r['word'] for r in csv.DictReader(open(HERE / 'code_values.tsv', encoding='utf-8'), delimiter='\t')}
SHORT = {'06': '.', '05': '[05]'}
total = known = 0
codes = set()
for doc in ('m0015', 'm0019', 'm0021'):
    out = [f'# {doc}: values from code_values.tsv. Groups without a value are left as figures. Not a reading.']
    for line in (HERE / f'{doc}_transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('#'):
            continue
        row = []
        for t in line.split():
            g = '97183' if t.strip('?') == '47183' else t.strip('?')    # corrected by the receiver
            if g in SHORT:
                row.append(SHORT[g])
                continue
            total += len(g) == 5
            if g in VALUES:
                known += 1
                codes.add(g)
            row.append(f'<{VALUES[g]}>' if g in VALUES else t)
        out.append(' '.join(row))
    print('\n'.join(out))
    if '--write' in sys.argv:
        (HERE / f'{doc}_decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(f'{known} of {total} five-figure groups have a value ({len(codes)} different groups); {len(VALUES)} values in the table')
