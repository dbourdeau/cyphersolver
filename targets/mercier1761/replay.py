"""Adapter for docs/_replay.py: key1761.tsv applied to transcription.txt, against decipherment.txt, line by line.

The decode rule is apply_key.py's: one code group, one key value; a group the key marks '?' or does not list is an
open code; '+' is dropped; a group written 'n?' (unsure reading) is still looked up. Clear text ({...}) is left out on
both sides (decipherment.txt shortens the long clear passages with '…'). The letter is one run (label "f1": its line and
image breaks fall inside words, and those of decipherment.txt do not follow the cipher's); a word hyphenated at the
end of a line of decipherment.txt is joined. In decipherment.txt [n] is
a code group with no value, [x] a marked emendation, [?] after a word a doubtful value (not an emendation), a word in
( ) a gloss. The groups are syllables and words with no word division, so words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key1761.tsv', 'transcription': 'transcription.txt', 'reading': 'decipherment.txt'}


def _key():
    key = {}
    for line in open(os.path.join(HERE, SOURCES['key']), encoding='utf8'):
        if line[:1].isdigit():
            g, v = line.rstrip('\n').split('\t')[:2]
            if v != '?':
                key[g] = v
    return key


def _lines(path, pat):
    img = None
    for line in open(os.path.join(HERE, path), encoding='utf8'):
        m = re.match(r'\[img(\d+)\]', line)
        if m:
            img = m.group(1); continue
        m = re.match(pat, line.rstrip('\n'))
        if m and img:
            yield 'f1', m.group(2)


def mechanical():
    key, out = _key(), []
    for label, s in _lines(SOURCES['transcription'], r'(l\d+):(.*)$'):
        word = []
        for t in re.finditer(r'\{([^}]*)\}|(\d+)\??', s.replace('+', '')):
            if t.group(1):                                  # clear text: decipherment.txt shortens the long
                continue                                    # passages, so they are left out on both sides
            else:
                word.append((t.group(2), key.get(t.group(2))))
        if out and out[-1][0] == label:
            out[-1][1][0].extend(word)
        else:
            out.append((label, [word]))
    return out


def reading():
    out = {}
    for label, s in _lines(SOURCES['reading'], r'(l\d+)\s+(.*)$'):
        s = re.sub(r'\[\d+[^\]]*\]', ' # ', s)            # [n], [235=ril?]: a group with no value
        s = re.sub(r'\[\?\]', '', s)                       # doubtful, not an emendation
        s = re.sub(r'\([^)]*\)', ' ', s)                   # a gloss
        s = re.sub(r'\{[^}]*\}', ' ', s).rstrip()          # clear text
        prev = out.get(label)
        out[label] = s if prev is None else (prev[:-1] + s if prev.endswith('-') else prev + ' ' + s)
    return out
