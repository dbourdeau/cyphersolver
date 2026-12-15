"""Adapter for docs/_replay.py: apply daily 11-column July 1936 Blue Code transposition permutation."""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "decoded_groups.txt"}

GRID = [
    "n x n x    ",
    " n n n n x ",
    "      x  xx",
    "x x    x   ",
    "  x   x    ",
    " x   x     ",
    "      x   x",
    "   xxx   x ",
    "x        x ",
    "x      x xx",
    " x    xxxxx",
]

ALPH = (
    'A', 'E', 'Ha', 'He', 'Hi', 'Ho', 'Fu', 'I', 'Ka', 'Ke', 'Ki',
    'Ko', 'Ku', 'Ma', 'Me', 'Mi', 'Mo', 'Mu', 'Na', 'Ne', 'Ni', 'No',
    'O', 'Ra', 'Re', 'Ri', 'Ro', 'Ru', 'Sa', 'Se', 'Shi', 'So', 'Su',
    'Ta', 'Te', 'Chi', 'To', 'Tsu', 'U', 'Wa', 'Wi', 'Ya', 'Yo', 'Yu'
)
K2I = {c: i + 1 for i, c in enumerate(ALPH)}

def _decrypt_block(toks, perm):
    L = min(len(toks), 90)
    active = [(r, c) for r in range(11) for c in range(11) if GRID[r][c] in (' ', 'n')][:L]
    aset = set(active)
    grid = [[None]*11 for _ in range(11)]
    pos = 0
    for col1 in perm:
        col = col1 - 1
        for r in range(11):
            if (r, col) in aset:
                grid[r][col] = toks[pos]
                pos += 1
    plain = [grid[r][c] for (r, c) in active if GRID[r][c] == ' ']
    return [plain[i:i+4] for i in range(0, len(plain) - 3, 4)]

def _load_blocks():
    key = json.load(open(os.path.join(HERE, 'key.json'), encoding='utf-8'))
    perm = key['permutation_1based']
    out = []
    for line in open(os.path.join(HERE, 'ciphertext.txt'), encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        lid, rest = line.split('	', 1)
        toks = rest.split()
        # Handle optional single-drop repair note encoded in key.json for #4695
        ins = key.get('drop_repairs', {}).get(lid)
        if ins is not None:
            toks = toks[:ins] + ['..'] + toks[ins:]
        groups = _decrypt_block(toks, perm)
        words = []
        for g in groups:
            units = []
            for sym in g:
                if sym in K2I:
                    units.append((sym, sym.lower()))
                else:
                    units.append((sym, None))
            words.append(units)
        out.append((lid, words))
    return out

def mechanical():
    return _load_blocks()

def reading():
    out = {}
    for line in open(os.path.join(HERE, 'decoded_groups.txt'), encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        lid, rest = line.split('	', 1)
        out[lid] = rest
    return out
