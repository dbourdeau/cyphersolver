"""Replay the undivided cipher of 26 June 1775, by reading paragraph."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key/key_v3.tsv',
    'transcription': 'transcriptions/1775-06-26_cipher_settled.txt',
    'reading': 'reading_fr_diplomatic.md',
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


def mechanical():
    key = {}
    for row in rows(SOURCES['key']):
        group, value, *_ = row.split('\t')
        key[group] = '' if value == '0' else value

    starts = set(passages(SOURCES['reading']))
    paragraphs = {}
    for row in rows(SOURCES['transcription']):
        line, *groups = row.partition('  #')[0].split()
        for i, raw in enumerate(groups):
            if line in starts and i == START_OFFSETS.get(line, 0):
                paragraph = []
                paragraphs[line] = paragraph
            if '{struck}' not in raw:
                group = re.split(r'[_{]', raw, maxsplit=1)[0]
                paragraph.append((raw, SHORTENED.get(raw, key.get(group))))
    if paragraphs.keys() != starts:
        raise ValueError('The reading and transcription have different paragraph starts')
    return [(label, [paragraph]) for label, paragraph in paragraphs.items()]
