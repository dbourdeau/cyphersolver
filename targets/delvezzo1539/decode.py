"""Apply key.tsv to transcription.txt, sign by sign, with nothing edited: python decode.py > decryption.txt"""
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
here = os.path.dirname(os.path.abspath(__file__))
key = {}
for l in open(os.path.join(here, 'key.tsv'), encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    sign, value = l.rstrip('\n').split('\t')[:2]
    assert sign not in key, sign
    key[sign] = value
print('# Output of decode.py: key.tsv applied to transcription.txt, unedited. "?" = no value or sign not read; "…" = group not read.')
print('# "-" = the word runs over the line end; codes stand in square brackets; clear text is left out.')
total = valued = 0
for l in open(os.path.join(here, 'transcription.txt'), encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    label, _, body = l.rstrip('\n').partition(':')
    body = re.sub('~~.*?~~', ' · ', re.sub('‹[^›]*›', ' · ', body))
    words = []
    for w in body.split('·' if '[·]' not in body else ' · '):
        out = ''
        for s in w.split():
            if s == '-':
                out += '-'
            elif s == '[…]':
                out += '…'
            else:
                total += 1
                v = key.get(s, '?')
                valued += v != '?'
                out += v
        if out:
            words.append(out)
    if words:
        print(label + ': ' + ' · '.join(words))
print('# signs: %d, with a value: %d' % (total, valued))
