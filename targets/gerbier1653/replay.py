"""Key replay adapter for targets/gerbier1653 (docs/_replay.py)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading.md',
}

RUNS = [["R01", [32, 33, 45, 20, 44], "notes"], ["R02", [42, 23, 13, 17, 21, 10, 47, 22], "re[a]ceave"], ["R03", [33, 41, 18, 22, 42], "order"], ["R04", [37, 12, 41, 8, 28, 11, 30, 22, 31, 46], "par[il]ament"], ["R05", [37, 42, 35, 24, 25, 23, 43, 23, 17, 42, 20, 45], "proffe[r] secret"], ["R06", [38, 42, 21, 8, 50, 19, 46, 5, 13, 27], "prejud[i]tial"], ["R07", [46, 42, 23, 10, 45, 55], "treaty"], ["R08", [14, 42, 55, 15, 22, 19], "brybed"], ["R09", [17, 4, 13, 4, 2, 6, 45, 12, 14, 27, 23], "cha[r]itable"], ["R10", [44, 3, 20, 18, 18, 19, 7, 32, 2], "shed[d]ding"], ["R11", [15, 27, 33, 50, 19], "bloud"], ["R12", [29, 55, 28, 13, 19, 56, 29, 35, 46, 4, 20, 42], "my lady mother"], ["R13", [44, 8, 43, 46, 22, 42, 44], "sisters"], ["R14", [14, 42, 33, 29, 27, 22, 56], "Bromley"], ["R15", [44, 13, 16, 26, 50, 8, 28, 77], "Sackvil[l]"], ["R16", [46, 4, 20, 44, 22, 11, 43], "the seas"], ["R17", [46, 4, 23, 4, 2, 21], "the[r]e"], ["R18", [3, 21, 23, 42, 20], "heere"], ["R19", [44, 47, 43, 37, 23, 16, 46], "suspect"], ["R20", [2, 23, 46, 45, 33, 50, 23, 41], "gett over"], ["R21", [17, 42, 22, 18, 8, 46], "credit"], ["R22", [44, 46, 13, 45, 22, 44, 11, 24, 24, 10, 6, 42, 21, 44], "states affaires"], ["R23", [14, 35, 36, 26, 23, 43, 52, 41, 6, 45, 46, 20, 32], "bookes written"], ["R24", [16, 33, 29, 30, 6, 43, 44, 5, 35, 32], "commission"], ["R25", [32, 13, 46, 48, 42, 22], "nature"], ["R26", [11, 28, 27, 35, 50, 52, 10, 32, 17, 22], "allouwance"], ["R27", [16, 34, 29, 22, 34, 49, 22, 42], "come over"], ["R28", [2, 23, 45, 46, 36, 24, 25], "gett off"], ["R29", [21, 32, 1, 13, 2, 23, 18], "engaged"], ["R30", [50, 23, 31, 46, 22, 42, 44], "venters"], ["R31", [35, 47, 20, 42], "over"], ["R32", [42, 8, 29, 22], "ri[p]e"], ["R33", [28, 20, 13, 47, 23], "leave"], ["R34", [28, 50, 41, 17, 4], "lurch"], ["R35", [52, 3, 22, 41, 20, 51, 8, 46, 3], "wherewith"], ["R36", [14, 41, 23, 12, 46, 3, 20], "breathe"], ["R37", [10, 2, 6, 45, 13, 46, 20], "agitate"], ["R38", [12, 16, 17, 33, 48, 32, 45, 22], "accounte"], ["R39", [18, 13, 31, 2, 22, 41, 35, 47, 43], "dangerous"], ["R40", [33, 42, 6, 2, 8, 31, 12, 27, 28, 17, 36, 37, 38, 56, 23, 43], "originall coppyes"], ["R41", [14, 36, 32, 19, 43], "bonds"], ["R42", [24, 13, 5, 45, 3], "faith"], ["R43", [17, 42, 23, 18, 5, 46], "credit"], ["R44", [43, 11, 25, 22, 16, 33, 32, 19, 47, 16, 45, 23], "safeconducte"]]


def load_key():
    key = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        next(f)
        for line in f:
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            parts = line.split('\t')
            key[int(parts[0])] = parts[1] if parts[1] else None
    return key


def mechanical():
    key = load_key()
    out = []
    for rid, nums, _ in RUNS:
        word = [(str(n), key.get(n)) for n in nums]
        out.append((rid, [word]))
    return out


def reading():
    return {rid: rd for rid, _, rd in RUNS}
