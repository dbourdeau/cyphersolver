"""Adapter for docs/_replay.py: key_bouille.tsv applied to the five transcribed letters, against read/<doc>_reading.md.

The decode rule is make_decryptions.py's: one group, one key value, the first of 'a/b' (the others are declared as
polyphony); '|' is a separator; a group written 'n?' (unsure reading) is still looked up; a group not in the key (the
context readings of tentative.tsv included) is an open code. Each letter is one run (label = its document). The
margin lines of f19 (M1, M2: 'de novembre') are printed inside the sentence in the reading and are kept in order. In
the readings, [x] marks letters or words the key does not give and [...] is a hole; the clear words of the letter that
the reading prints in brackets are marked too. The groups are syllables and words, with no word division, so words are
counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
DOCS = [('f88', 'groups1778_f88.txt', 'read/f88_reading.md'),
        ('f101', 'groups1778_f101.txt', 'read/f101_reading.md'),
        ('f19', 'cipher_f19_groups.txt', 'read/f19_reading.md'),
        ('f70', 'cipher_f70_groups.txt', 'read/f70_reading.md'),
        ('f114', 'cipher_f114_groups.txt', 'read/f114_reading.md')]
SOURCES = {'key': 'key_bouille.tsv', 'transcription': ', '.join(d[1] for d in DOCS),
           'reading': ', '.join(d[2] for d in DOCS)}


def _key():
    key, poly = {}, {}
    for line in open(os.path.join(HERE, SOURCES['key']), encoding='utf8'):
        p = line.rstrip('\n').split('\t')
        if len(p) > 1 and p[0].isdigit():
            vals = p[1].split('/')
            key[p[0]] = vals[0]
            if len(vals) > 1:
                poly[p[0]] = vals[1:]
    return key, poly


POLYPHONY = _key()[1]


def mechanical():
    key = _key()[0]
    out = []
    for doc, fn, _ in DOCS:
        word = []
        for line in open(os.path.join(HERE, fn), encoding='utf8'):
            line = line.rstrip('\n')
            if line[:1] == '#' or not line.strip():
                continue
            body = line.split(':', 1)[1] if ':' in line else line
            for t in body.split():
                if t == '|':
                    continue
                g = t.rstrip('?')
                word.append((g, key.get(g)))
        out.append((doc, [word]))
    return out


def reading_runs():
    """-> {doc: (text, [(line number in the reading file, offset of the line in text)])}: the reading file's lines that
    are not comments, joined with spaces, each the length it has in the file; a hole [...] becomes '#'."""
    out = {}
    for doc, _, fn in DOCS:
        text, offs = '', []
        for n, line in enumerate(open(os.path.join(HERE, fn), encoding='utf8').read().split('\n')):
            if not line.strip() or line.startswith('#'):
                continue
            line = re.sub(r'\[\s*(\.\.+|…)\s*\]', lambda m: ' #'.ljust(len(m.group())), line)
            if text:
                text += ' '
            offs.append((n, len(text)))
            text += line
        out[doc] = (text, offs)
    return out


def reading():
    return {k: t for k, (t, _) in reading_runs().items()}
