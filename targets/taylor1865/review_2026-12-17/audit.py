"""Run python3 audit.py from any directory. Uses only the standard library.
All proposed words are hypotheses. The comparisons are conditional on them.
"""
from pathlib import Path
from itertools import product
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from continue_analysis import vig

COME = "COMERETRIBUTION"
COMPLETE = "COMPLETEVICTORY"
RALLY = "RALLYTOTHEFRONT"
PHASES = range(15)


def distance(a, b):
    assert len(a) == len(b)
    return sum(x != y for x, y in zip(a, b))


def omit(text, i):
    return text[:i] + text[i+1:]


def edits(raw, plain, key):
    """Try every phase and every removal in the longer of raw and predicted."""
    assert abs(len(raw) - len(plain)) == 1
    attempts = []
    for phase, i in product(PHASES, range(max(len(raw), len(plain)))):
        predicted = vig(plain, key, True, phase)
        long, short = sorted((raw, predicted), key=len, reverse=True)
        attempts.append((distance(omit(long, i), short), phase, i+1, long[i]))
    best = min(attempts)[0]
    winners = [r for r in attempts if r[0] == best]
    print(raw, plain, len(attempts), 'trials. Best (remaining differences, phase, site from 1, letter)', winners)
    return winners


def brent():
    print('4 Feb / vol 196 frame 0010, left page. Preliminary letter choices, no edits')
    raw = 'QFPIIIW VIFN UMMBPR FLZW IHIDY NVZL YKA FRXMYZ IYL IM OQOF IFS FFY UANUSEM DYWYAW FY AS KIWY NFAQ KLXA M'
    pt = 'ORDERED EAST BEYOND THIS PLACE ONLY TWO BATTER IES BY BOAT FOR MON TGOMERY PUSHED ON BY RAIL FROM THER E'
    assert len(raw.split()) == len(pt.split())
    offset = 0
    print('group offset first direct proposal required differences (sites from 1)')
    for n, (c, p) in enumerate(zip(raw.split(), pt.split()), 1):
        expected = vig(p, COME, True, offset)
        assert len(c) == len(p)
        delta = ' '.join(f'{i}{a}>{b}' for i, (a,b) in enumerate(zip(c, expected), 1) if a != b)
        print(n, offset, c, vig(c, COME, offset=offset), p, expected, delta or '-')
        offset += len(c)
    assert offset == 84
    print('Fit to proposed text by phase 0-14, out of', offset)
    for k in [COME, COMPLETE, RALLY, 'MANCHESTERBLUFF', 'THENAVYOURPRIDE']:
        print(k, [offset - distance(vig(raw, k, offset=i), pt) for i in PHASES])


def march():
    print('\n8 Mar / vol 196 frame 0053, #2535 ledger (spaces preserved)')
    segment = 'JKRGOYQZFMW NPWG QRNVIDT AVXZZVV MVVGT QMEEYKI HIEAWECTM YDGIW SAN EHZLKDIE VL'
    for i in (12, 13):
        print('as posted', i, vig(segment, COMPLETE, offset=i))
    assert vig('MWCWG', COMPLETE, offset=68) == 'ROADS'
    for letter, errors in [('F', 1), ('E', 0)]:
        raw = 'JKRGOYQZ' + letter + 'MW'
        assert edits(raw, 'STEAMBOATS', COMPLETE) == [(errors, 13, 2, 'K')]
    fixed = omit(segment, 1).replace('QZFMW', 'QZEMW')
    print('two explicit edits', 13, vig(fixed, COMPLETE, offset=73))
    assert 73 + len(fixed.replace(' ', '')) == 140
    assert vig(fixed, COMPLETE, offset=73) == 'STEAMBOATS SHUN CAPTURE PREVENT THEIR CAPTURE MACHINERY MOVED OFF COLUMBUS GA'
    print('group, running offset, direct, best phase(s) and residual errors')
    for raw, plain, pos in [('EHZLKDIE', 'COLUMBUS', 130), ('VL', 'GA', 138),
                            ('TLGAIIOKGS', 'EACHENGINE', 140), ('GBOBJ', 'ENEMY', 150),
                            ('YLMIO', 'USING', 155), ('VASD', 'THEM', 160)]:
        scores = [distance(vig(raw, COMPLETE, offset=i), plain) for i in PHASES]
        best = [i for i, s in enumerate(scores) if s == min(scores)]
        print(raw, pos, vig(raw, COMPLETE, offset=pos), plain, best, min(scores))
        assert best == ([3] if pos == 140 else [pos % 15])
    for i in [3, 5]:
        print('engine then continuous suffix at', i, vig('TLGAIIOKGS GBOBJ YLMIO VASD', COMPLETE, offset=i))

    print('\n9 Mar / vol 196 frame 0056, both R signs retained first')
    assert vig('PH FWPVNS', COME, offset=24) == 'ON MOBILE'
    assert edits('YSEXZFUFLRRZCNFHD', 'MONTGOMERYROADTR', COME) == [(0, 2, 10, 'R'), (0, 2, 11, 'R')]
    for raw in ['YSEX ZFUFLR RZCNF HD', 'YSEX ZFUFLR ZCNF HD']:
        print(raw, vig(raw, COME, offset=32))
    print('Repeat last phase', vig('RZCNF', COME, offset=41))
    assert vig('TCXPZRZ JBPWD', COME, offset=60) == 'ROLLING STOCK'

    print('\n17 Mar / vol 196 frame 0071')
    assert edits('GHVHTQAVP', 'MONTGOMERY', COME) == [(0, 10, 8, 'Q')]
    for plain in ['MONTGOMERY', 'MONTGOMRY']:
        print(plain, vig(plain, COME, True, 70))
    print('Literal', vig('GHVHTQ AVP', COME, offset=70))
    print('One unused phase', vig('GHVHTQA', COME, offset=70), '_', vig('VP', COME, offset=78))


def april():
    print('\n10 Apr / vol 11 frame 0045, November reading')
    raw = 'VEASGW LYWVEW VCG DS EIEX MF LFGH XCYKG MRU THIBJLG WT GJS EX FVWJ JMNH'
    pt = 'TROOPS SHOULD NOT BE SENT TO DEMO POLIS AND PORTION OF THE ST ORES ALSO'
    print(vig(raw, COME))
    changes = [(i, a, b, ord(a)-ord(b)) for i, (a,b) in enumerate(zip(
        raw.replace(' ', ''), vig(pt, COME, True).replace(' ', '')), 1) if a != b]
    print('1-based site, Nov, required, difference', changes)
    assert len(changes) == 6
    assert vig('EX FVWJ JMNH', COME, offset=47) == 'ST ORDS BLTO'

    print('\n11 Apr / vol 11 frame 0046 upper, Kovacs proposal')
    upper = 'QBQ SW XAV BSUBVG BWH M GRVEFIE IY XFVXOFI WVXZOIN YWF ZT UASUQTE JBFXA CS ECFXFR YFZ UBX ZOVN FAEU GHDXBHR'
    assert vig(upper, COME) == 'ONE OF THE TRAINS OUT A CARLOAD OF PRIVATE FREIGHT FOR MR GOODMAN BALES OF COTTON FOR THE RAIL ROAD COMPANY'
    for text in [upper, upper.replace(' M ', ' MC ')]:
        print(vig(text, COME))
        pos = [(g, j, c) for g, word in enumerate(text.split(), 1) for j, c in enumerate(word, 1)]
        print(len(pos), 'letters, (group, letter within group, sign) at multiples of 15', pos[14::15])
    print('C readings', vig('GRVEFCE CY', COME, offset=18))
    print('A reading in #2535', vig('GAVEFIE IY', COME, offset=18))
    print('Alternative skip at MC', vig('MC', COME, offset=17), vig('GRVEFIE IY', COME, offset=18))
    print('\n11 Apr / lower, retaining T and Q per human review with other adopted choices')
    lower = 'VXLNREM AVA QFBT RFU HTTE VHSH YYS PBKY CFLGWGN SK KVRMIATYQ WSILRIJ VBEU OY FLMWE UMSV C PEFQV EMFCKYSB RRQBKIZYYE HKHMSJ HUXIE'
    print(vig(lower, RALLY))
    assert vig(lower, RALLY).split()[4::13] == ['WIVL', 'CLOQK']
    print('Two conjectural substitutions', vig(lower.replace('HTTE', 'HTJE').replace('PEFQV', 'PEFCV'), RALLY))


if __name__ == '__main__':
    brent()
    march()
    april()
