"""Rebuild the unedited readings and exercise the original independent-witness test."""
import csv
import hashlib
import io
import json
import re
from collections import Counter
from pathlib import Path
import subprocess
import sys
import tempfile

root=Path(__file__).resolve().parent
lion=root/'lionello'
spin=root/'spinello'

def rows(path):
    with path.open(encoding='utf-8') as file:
        return list(csv.DictReader(file,delimiter='\t'))

def check_decode(path, records):
    expected = io.StringIO()
    writer = csv.writer(expected, delimiter='\t', lineterminator='\n')
    writer.writerow(['line', 'word', 'cipher', 'strict'])
    writer.writerows(records)
    if expected.getvalue() != path.read_text(encoding='utf-8'):
        raise ValueError(f'Strict decode differs from {path.name}')


key=json.loads((lion/'key.json').read_text())['prim']
graded={ (r['line'],int(r['word'])):r for r in rows(lion/'1516_words.tsv') }
for year,wanted in [('1512',845),('1516',786)]:
    decoded=[]
    for line in (lion/f'{year}_cipher.txt').read_text().splitlines():
        if not line.strip() or line.startswith('#'): continue
        loc,*words=line.split()
        for pos,word in enumerate(words,1):
            plain=''.join(key.get(sign,'?') for sign in word)
            decoded.append([loc,pos,word,plain])
            if year=='1516':
                grade=graded[(loc,pos)]
                assert (word,plain)==(grade['cipher'],grade['strict']), (loc,pos,word,plain,grade)
    assert len(decoded)==wanted,(year,len(decoded),wanted)
    check_decode(lion/f'{year}_strict.tsv',decoded)
    print(year,len(decoded),'cipher groups')
editorial=Counter()
for line in (lion/'1512_reading.txt').read_text().splitlines():
    if not line.startswith('p') or ' | ' not in line: continue
    reading=line.split(' | ',1)[1].split(' ||')[0]
    for token in re.findall(r'\[[^\]]*\]|\{[^}]*\}|\S+',reading):
        grade='U' if token=='[...]' else 'C' if token.startswith('[') else 'B' if token.startswith('{') else 'A'
        editorial[grade]+=1
assert editorial=={'A':460,'B':1,'C':224,'U':129},editorial
print('1512 editorial classes, 814 reading units after joins:',dict(editorial))
class_counts=Counter(r['class'][0] for r in graded.values())
assert class_counts=={'A':471,'B':14,'C':250,'U':51},class_counts
print('1516 editorial classes:',dict(class_counts))
controls=[r for r in rows(lion/'blind_glyph_review.tsv') if r['expected_control']]
assert len(controls)==5 and all(r['call']==r['expected_control'] for r in controls)
assert {r['call'] for r in controls}=={'ARCH','HOOK','GAMMA'}
frozen={r['sign']:r['value'] for r in rows(spin/'KEY_FROZEN.tsv')}
data=rows(spin/'365_transcription.tsv')
check_decode(spin/'365_strict.tsv',[(r['line'],r['word'],r['signs'],''.join(frozen.get(s,'?') for s in r['signs'].split())) for r in data])
assert (len(data),sum(len(r['signs'].split()) for r in data))==(100,462)
print('Spinello',len(data),'cipher groups, 462 signs. Strict output uses only 19 pre-test mappings.')
with tempfile.TemporaryDirectory() as folder:
    temp = Path(folder)
    for line in (spin / 'MANIFEST.sha256').read_text().splitlines():
        digest, filename = line.split()
        assert hashlib.sha256((spin / filename).read_bytes()).hexdigest() == digest, filename
    subprocess.run([sys.executable, '-I', spin / 'build_key.py', spin / 'p367_settled.tsv', temp / 'key.tsv'], check=True, stdout=subprocess.DEVNULL)
    assert (temp / 'key.tsv').read_bytes() == (spin / 'KEY_FROZEN.tsv').read_bytes()
    subprocess.run([sys.executable, '-I', spin / 'settle_p365.py', spin / 'reader_1.txt', spin / 'reader_2.txt',
                    temp / 'h1.tsv', temp / 'h2.tsv'], check=True, stdout=subprocess.DEVNULL)
    for actual, expected in [('h1.tsv', 'p365_settled_h1.tsv'), ('h2.tsv', 'p365_h2_report.tsv')]:
        assert (temp / actual).read_bytes() == (spin / expected).read_bytes()
    subprocess.run([sys.executable,str(spin/'heldout_test.py'),str(spin/'KEY_FROZEN.tsv'),str(spin/'p365_settled_h1.tsv'),str(spin/'lex_italian.txt'),folder],check=True)
    assert (Path(folder)/'RESULT.txt').read_bytes()==(spin/'original_holdout.txt').read_bytes()
print('Original Spinello test reproduced exactly; 5/5 masked Lionello controls correct.')

# The translation preserves every source coordinate and marks the one revised sign.
previous = rows(spin/'365_reading.tsv')
aligned = rows(spin/'365_translation_aligned.tsv')
assert len(previous) == len(aligned) == 100
changes = []
for old, new in zip(previous, aligned):
    assert (old['line'], old['word'], old['signs']) == (new['line'], new['word'], new['signs'])
    assert new['english_gloss'].strip()
    assert new['strict_key'] == ''.join(frozen.get(sign, '?') for sign in new['signs'].split())
    assert new['reviewed_strict'] == ''.join(frozen.get(sign, '?') for sign in new['reviewed_signs'].split())
    if old['signs'] != new['reviewed_signs']:
        changes.append(new)
    else:
        assert (old['reading'], old['status']) == (new['editorial_italian'], new['reading_status'])
assert len(changes) == 1
day = changes[0]
assert (day['line'], day['word'], day['strict_key'], day['reviewed_strict']) == ('p365.12','4','treder?','tredec?')
assert day['signs'].split() == ['x','b','m','a','m','b','g']
assert day['reviewed_signs'].split() == ['x','b','m','a','m','z','g']
assert any(r['sign']=='g' and r['value']=='i' for r in rows(spin/'later_key_additions.tsv'))
assert day['reviewed_strict'][:-1] + 'i' == day['editorial_italian'] == 'tredeci'
assert sum(r['reading_status']=='hole' for r in aligned) == 19
print('100 aligned cipher groups, 462 signs; day under the crib tredec?, with previously supported g = i: tredeci.')

# Align every editorial phrase and each intervening unread unit to the English.
for year, expected_lines, expected_holes in [('1512', 65, 129), ('1516', 72, 51)]:
    source_phrases = []
    italian_lines = {}
    for line in (lion / f'{year}_reading.txt').read_text().splitlines():
        if not re.match(r'^p\d{3}\.\d+\s', line):
            continue
        label, reading = line.split(maxsplit=1)
        reading = reading.removeprefix('| ').split(' ||')[0].strip()
        italian_lines[label] = reading
        parts = [part.strip() for part in re.split(r'(\[\.\.\.\])', reading) if part.strip()]
        source_phrases.extend((label, str(n), part) for n, part in enumerate(parts, 1))
    english_rows = rows(lion / f'{year}_english_aligned.tsv')
    assert [(r['line'], r['part'], r['graded_italian']) for r in english_rows] == source_phrases
    for r in english_rows:
        if r['graded_italian'] == '[...]':
            assert (r['kind'], r['english']) == ('unread', '[unread]'), r
        else:
            assert r['kind'] == 'phrase' and r['english'].strip() and '[unread]' not in r['english'], r
    holes = Counter(r['line'] for r in english_rows if r['kind'] == 'unread')
    assert len(italian_lines) == expected_lines and sum(holes.values()) == expected_holes
    if year == '1516':
        group_gaps = Counter(r['line'] for r in graded.values() if r['class'].startswith('U'))
        assert holes == group_gaps
    print(f'{year}: {len(italian_lines)} translated lines, {sum(holes.values())} individually marked unread units.')
