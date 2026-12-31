"""Key replay adapter for kommunist1920no15 (CAW I.301.8.664/5, p. 97, f. 656).

Uses ASCII Latin transliteration from key.tsv because docs/_replay.py's fold()
retains ASCII letters only. Every archival slip and unframed digit run is
bracketed in reading.md so unmarked differences are checked strictly.

Run: python docs/_replay.py kommunist1920no15 --check
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading.md',
}

# Explicit framing resynchronizations for the 5 archival anomalies in g47-g63 (see NOTES.md):
# offset -> (advance_digits, is_no_d3_only)
ANOMALIES = {
    231: (1, False),   # g47+1: stray '6'
    256: (2, False),   # g52+1: stray '66'
    261: (1, False),   # g53+1: stray '6'
    265: (2, True),    # g54+0: '12' (ch) missing third null digit
    297: (4, False),   # g60+2..g61+0: '0058' (00 filler + garbled [м])
    310: (2, False),   # g63+0: '73' (context: d=28 for ezhe[d]nevny)
}

# Map key.tsv Latin column to exact single-token ASCII strings matching reading.md
LATIN_MAP = {
    '01': 'k', '02': 'a', '03': 'l', '04': 'sch', '05': 'sh', '06': 'z',
    '07': 't', '08': 'o', '09': 'b', '10': 'p', '11': 'j', '12': 'ch',
    '13': 'zh', '14': 's', '15': 'm', '16': 'v', '17': 'r', '18': 'y',
    '19': 'c', '20': 'e', '21': 'i', '22': 'u', '23': 'g', '24': 'f',
    '25': 'yu', '26': 'ya', '27': 'kh', '28': 'd', '29': 'n',
}


def _load_stream():
    lines = [
        ln.strip()
        for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
        if ln.strip() and not ln.strip().startswith('#')
    ]
    return ''.join(g for ln in lines for g in ln.split())


def mechanical():
    stream = _load_stream()
    units = []
    i = 0
    while i < len(stream):
        if i in ANOMALIES:
            adv, is_no_d3 = ANOMALIES[i]
            raw = stream[i:i + adv]
            if is_no_d3:
                code = raw[:2]
                units.append((code, LATIN_MAP[code]))
            else:
                units.append((raw, None))
            i += adv
            continue
        raw = stream[i:i + 3]
        code = raw[:2]
        units.append((code, LATIN_MAP.get(code)))
        i += 3
    return [('p97', [units])]


def reading():
    text = (HERE / 'reading.md').read_text(encoding='utf-8')
    m = re.search(r'## Transliteration \(for key replay\)\s*```\s*(.*?)\s*```', text, re.S)
    if not m:
        raise ValueError('Transliteration block not found in reading.md')
    line = ' '.join(m.group(1).split())
    # Bracketed restorations (n[a], oper[a]tivnaya, predlagae[m], ezhe[d]nevny[e], sostoya[niya]) stay marked in reading.md
    return {'p97': line}
