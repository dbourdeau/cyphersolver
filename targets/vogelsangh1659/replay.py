"""Key replay adapter for targets/vogelsangh1659 (docs/_replay.py)."""

ALPH = 'abcdefghiklmnopqrstvwxyz'
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading.md',
}


def dec(kch, nums):
    idx0 = ALPH.index(kch.lower())
    return [(f'{kch}:{n}', ALPH[(idx0 + 90 - n) % 24]) for n in nums]


def mechanical():
    return [
        ('L1_P1', [
            dec('S', [80, 79, 71, 76, 55, 55, 67]),
            dec('T', [73, 71, 72, 66, 60, 54, 89, 72, 52, 56, 66]),
            dec('T', [59, 23, 42, 56, 20]),
            dec('T', [60, 74, 67]),
            dec('T', [23, 56, 24, 43, 88, 80, 23, 33]),
            dec('T', [43, 56, 50, 76, 55, 67]),
        ]),
        ('L1_P2', [
            dec('A', [78, 82, 62, 72, 74, 71, 82, 58, 76]),
        ]),
        ('L1_P3', [
            dec('A', [77, 71, 86, 50]),
            dec('A', [59, 62, 48]),
            dec('A', [89, 62, 56, 62, 58, 63, 48]),
            dec('A', [47, 66, 78]),
            dec('A', [71]),
            dec('A', [70, 62, 80, 86, 87, 84, 62, 81, 56, 66, 62, 60, 72]),
        ]),
        ('L2_P1', [
            dec('M', [71, 51, 88, 61, 37, 58, 90, 87, 73, 49, 61, 74, 49, 83, 73, 85, 67, 88, 89, 71]),
            dec('A', [83, 62, 38, 26, 73, 82, 87, 62, 58]),
            dec('A', [84, 86, 57, 80, 90, 86, 60, 72]),
        ]),
    ]


def reading():
    return {
        'L1_P1': 'den Heer Montagu niet b[e]ter als [e]en Swe[e]d sel[f]s',
        'L1_P2': 'niet ruii[m]',
        'L1_P3': 'over het beleidt van U WelEd geklaegt',
        'L2_P1': 'g[e]corrumpeerde Terlong Heer Sid[n]ei geklaegt',
    }
