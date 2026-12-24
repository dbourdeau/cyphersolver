"""Replay the undivided cipher of 26 June 1775, by reading paragraph."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'supplement_2026-12-24/key.tsv',
    'transcription': 'supplement_2026-12-24/cipher.txt',
    'reading': 'supplement_2026-12-24/reading_fr_diplomatic.md',
}
# Period-witnessed unequal-length polyphones (264 fro/ci; 676 francois/france).
COMBINATIONS = {
    ('482', '551', '264', '122'): (2, 'ci'),
    ('448', '676'): (1, 'france'),
    ('589', '676'): (1, 'france'),
}
SHORTENED = {'115_4': 'arti', '167_4': 'atten', '240_5': 'negoci'}
# Some reading paragraphs start after the first group on the cited line.
START_OFFSETS = {'f140r.6': 5, 'f143r.17': 5, 'f144v.2': 5, 'f146v.11': 5}
PARAGRAPH = re.compile(r'^\*\*\d+\. \((f\. \d+[rv]\.\d+)\)\*\*\s*', re.M)
GROUP_HOLE = re.compile(r'\[(?:[0-9xX]+|…)\]')
QUALIFIER = re.compile(r'\s+\((?:\?|p)\)')


def rows(path):
    return [line for line in (ROOT / path).read_text(encoding='utf-8').splitlines()
            if line.strip() and not line.startswith(('#', 'CLEAR'))]


def passages(path):
    """Return the heading, paragraph starts and bodies in the French reading."""
    text = (ROOT / path).read_text(encoding='utf-8')
    _, first_run = text.split('## First cipher run', 1)
    first_run, second_run = first_run.split('## Second cipher run', 1)
    paragraphs = PARAGRAPH.split(second_run)[1:]
    bodies = {'f138r.1': first_run.split('\n', 1)[1].strip()}
    for label, body in zip(paragraphs[::2], paragraphs[1::2]):
        bodies[label.replace(' ', '').replace('f.', 'f')] = body.strip()
    if len(bodies) != 13:
        raise ValueError(f'Expected 13 cipher passages in {path}')
    return bodies


def replay_text(text):
    """Convert editorial signs to the shared replay notation."""
    text = QUALIFIER.sub('', text.replace(' ([831] = ex?)', ''))
    text = GROUP_HOLE.sub('#', text)
    return text.translate(str.maketrans('{}()', '[][]'))


def reading(path=SOURCES['reading']):
    return {label: replay_text(text) for label, text in passages(path).items()}


def mechanical(legacy=False):
    key_path = 'key/key_v3.tsv' if legacy else SOURCES['key']
    tx_path = 'transcriptions/1775-06-26_cipher_settled.txt' if legacy else SOURCES['transcription']
    rd_path = 'reading_fr_diplomatic.md' if legacy else SOURCES['reading']
    key = {}
    for row in rows(key_path):
        group, value, *_ = row.split('\t')
        key[group] = '' if value == '0' else value

    starts = set(passages(rd_path))
    paragraphs = {}
    for row in rows(tx_path):
        line, *groups = row.partition('  #')[0].split()
        for i, raw in enumerate(groups):
            if line in starts and i == START_OFFSETS.get(line, 0):
                paragraph = []
                paragraphs[line] = paragraph
            if '{struck}' not in raw:
                group = re.split(r'[_{]', raw, maxsplit=1)[0]
                val = SHORTENED.get(raw, key.get(group) if legacy else key.get(raw, key.get(group)))
                paragraph.append((raw, val))
                if not legacy and 'supplement_2026-12-24' in str(SOURCES['key']):
                    for seq, (idx, alt) in COMBINATIONS.items():
                        if len(paragraph) >= len(seq) and tuple(re.split(r'[_{]', g, maxsplit=1)[0] for g, _ in paragraph[-len(seq):]) == seq:
                            paragraph[idx - len(seq)] = (paragraph[idx - len(seq)][0], alt)
    if paragraphs.keys() != starts:
        raise ValueError('The reading and transcription have different paragraph starts')
    return [(label, [paragraph]) for label, paragraph in paragraphs.items()]
