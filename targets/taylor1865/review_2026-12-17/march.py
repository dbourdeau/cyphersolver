"""13 March, all triples sharing the same key letter and one ciphertext replacement."""
import csv
from pathlib import Path
import sys

from lee import apply, KEY
from vocab import vocabulary, ABC

ROOT = Path(__file__).resolve().parents[1]
# Reconciled T05, A1/A2 + sheet B, FF in final MOBILE as in the November candidate.
SIGNS = 'TSMHP JHI NJYE L SVIVF XYSNJIOX MZ CBRG OEE KXK ZJX HN HUQAMW TR GTZUB MPSZ TSXMVZBEO JHOMGGOSZX TJ FFJJFX'
PT = 'READY FOR FIEL D EIGHT THOUSAND TR OOPS CAN GET RID OF THOMAS ON NORTH THEM RELIEVING INVESTMENT OF MOBILE'


def checks(words):
    ink = SIGNS.replace(' ', '')
    proposal = PT.replace(' ', '')
    needed = apply(proposal, direction=1)
    assert len(ink) == len(proposal) == 87
    print('Raw', apply(ink))
    changes = [i for i in range(87) if ink[i] != needed[i]]
    print('Differences', changes, 'matches', 87-len(changes))
    assert changes == [49,52,79]
    print('Offset, key, cipher, direct, expected cipher, proposal at all T and all O under R')
    for i, c in enumerate(ink):
        if c == 'T' or (proposal[i] == 'O' and KEY[i%15] == 'R'):
            print(i, KEY[i%15], c, apply(ink)[i], needed[i], proposal[i])
    assert [i for i,c in enumerate(ink) if c == 'T' and KEY[i%15] == 'R'] == changes
    assert apply(ink.replace('T','F')) != proposal
    for x in ABC:
        result = apply(''.join(x if c == 'T' and KEY[i%15] == 'R' else c for i,c in enumerate(ink)))
        trio = [result[49:51],result[51:56],result[79:81]]
        print(x, *trio, [words[w] for w in trio])
        if x == 'F':
            assert result == proposal
    print('Candidates for the three unknown plain letters allowing independent choices')
    for template in ('_N','N_RTH','_F'):
        print(template, [template.replace('_',c) for c in ABC if words[template.replace('_',c)]])

    print('Comparisons in selected original alignment tables, R over T or R over proposed O')
    # Offset here means position in the source reconstruction, counting alphabetic cipher only.
    for filename, selection in [
        ('alignment.tsv', {'v196-0061'}),
        ('nov1_alignment.tsv', {'v196-0052','v196-0018-beauregard'}),
        ('nov9_alignment.tsv', {'v196-0064-personnel','v196-0071-surget'})]:
        with (ROOT/filename).open() as f:
            pos = 0
            for row in csv.DictReader(f, delimiter='\t'):
                name = row.get('doc',row.get('document'))
                if name not in selection:
                    continue
                pos = int(row.get('reconstructed_offset',pos))
                raw = row.get('as_read',row.get('raw_candidate'))
                fixed = row.get('corrected',row.get('reconstructed_cipher'))
                if len(raw) == len(fixed):
                    for j,(a,b) in enumerate(zip(raw,fixed)):
                        if KEY[(pos+j)%15] == 'R' and (a=='T' or b=='F'):
                            print(name, pos+j, raw, fixed, a, b, apply(fixed,phase=pos))
                pos += len(fixed)


if __name__ == '__main__':
    checks(vocabulary(Path(sys.argv[1]))[0])
