"""Key replay adapter for targets/armanni1642 (docs/_replay.py)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading.md',
}

RUNS = [["R01", ["57", "26", "49", "15", "29", "11", "27", "99", "19", "28", "99", "13", "89", "19", "21", "15", "21", "11", "28", "82", "27", "63"], "[..] ne la [..] si scriveva [..] [..] [..]"], ["R02", ["99", "15", "13", "89", "15", "20", "11", "89", "19", "59"], "secretario"], ["R03", ["29", "21", "59", "17", "59"], "luogo"], ["R04", ["39", "19", "27", "39", "11"], "mi [..] ma"], ["R05", ["19", "59", "28"], "io"], ["R06", ["14", "19", "28", "29", "X", "49", "59"], "di [m]ano"], ["R07", ["39", "19", "X", "29"], "[mia]"], ["R08", ["19", "29", "28", "69", "11", "14", "89", "57", "49", "15"], "il padr[o]ne"], ["R09", ["19", "29", "28", "39", "19", "59"], "il mio"], ["R10", ["20", "15", "28", "29", "15", "28", "39", "19", "15", "28", "57", "26"], "te le mie [..]"],
        # second document, ASI 4th ser., XII, pp. 344-345, 21 September 1642
        ["S01", ["39", "59", "89", "20", "11", "25", "14", "19", "26", "21", "19", "29", "15", "49", "59"], "morta di vileno"],
        ["S02", ["29", "11", "26", "70"], "la [..]"],
        ["S03", ["38", "29", "11", "26", "29", "X"], "[..]la la"],
        ["S04", ["20", "89", "11", "14", "19", "20", "59", "89", "X"], "traditora"]]


def load_key():
    key = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        next(f)
        for line in f:
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            parts = line.split('\t')
            if parts[2] == 'separator':
                key[parts[0]] = ''
            elif parts[1]:
                key[parts[0]] = parts[1]
            else:
                key[parts[0]] = None
    return key


def mechanical():
    key = load_key()
    out = []
    for rid, toks, _ in RUNS:
        word = [(t, key.get(t)) for t in toks if key.get(t) != '']
        out.append((rid, [word]))
    return out


def reading():
    return {rid: rd for rid, _, rd in RUNS}
