"""The rebuilt key and its transcription, in the notation in which they were made (marks after the number: ^ roof, - bar, ' stroke).

Numbers up to 240 without a mark are letters or syllables; every other number is a word or a phrase. Used by count.py. The decoding with the code
book of the time is ../resolution.py.
"""
import csv, pathlib

HERE = pathlib.Path(__file__).resolve().parent


def key(fn='key.tsv'):
    with open(HERE / fn, encoding='utf-8') as f:
        return {r['number']: r['value'] for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t') if r['value']}


def lines():
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            label, body = l.split(':', 1)
            yield label, body.split()
