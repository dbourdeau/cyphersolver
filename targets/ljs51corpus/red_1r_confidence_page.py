"""Write a local page for going back over every letter decision of 1r.2 (f. 1r) with a confidence level.

python targets/ljs51corpus/red_1r_confidence_page.py <transcription.tsv>

For every sign of the transcription: the letter it has now and where that letter came from (the red letter checked
by the reader, a predicted letter the reader judged to fit, a shape match to a read sign, or the sign's group), and
the letters that look like it in red ink (the same skeleton with other dots, or a near shape), each with a clearly
read example from elsewhere on the page when there is one. The reader keeps or changes the letter and gives a
confidence (sure / probable / guess); exported as ljs51-1r2-confidence.json for the solver, which weights each
letter by it. Page: output/ljs51/red_1r/confidence/index.html.
"""
import csv, hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTD = Path(r'C:/Users/dbour/cypher/output/ljs51/red_1r')
# letters that look alike in red ink: one skeleton with other dots, or near shapes
FAMILIES = [list('بتثنيئ') + ['ٮ', 'ں'], list('رزودذ'), list('جحخ'), list('سش'), list('صض'), list('طظ'), list('عغ'), list('فق'),
            list('كل'), list('هة'), list('مو'), list('ال')]
GROUP_LETTER = {'B': 'ا', 'C4': 'ل', 'N': 'ب', 'E': 'ر', 'G1': 'ك', 'D3': 'ن', 'C': 'ں', 'D2': 'و', 'M2.11': 'ا', 'M3.6': 'ذ', 'I': 'ت'}


def source(r):
    n = r['note'] or ''
    if 'suspect check' in n and '->' in n:
        return 'you changed it in the suspect check'
    if 'suspect check: confirmed' in n:
        return 'you confirmed it twice (red letter check, then suspect check)'
    if 'same sign as' in n:
        return 'shape match: ' + n[n.index('same sign as'):].split(';')[0].split('(')[0].strip()
    if 'fits the round-2' in n or 'fits the prediction' in n:
        return 'a predicted letter you judged to fit the faint red'
    if 'colour-separated' in n:
        return 'you read it on the colour-separated view'
    if r['conf'] == 'sure':
        return 'you read the red letter (first check)'
    if r['type'] in GROUP_LETTER:
        return f"no red letter; its sign group ({r['type']}) is {GROUP_LETTER[r['type']]} elsewhere"
    return 'no letter yet'


def main():
    rows = [r for r in csv.DictReader((l for l in open(sys.argv[1], encoding='utf-8') if not l.startswith('#')), delimiter='\t')]
    letter_of = {}
    for r in rows:
        if r['conf'] == 'sure' and r['gloss'] not in ('', '?'):
            letter_of[r['sign']] = r['gloss']
        elif r['type'] in GROUP_LETTER:
            letter_of[r['sign']] = GROUP_LETTER[r['type']]
    # a clearly read example of each letter: a red letter read in the first check (or confirmed twice)
    example = {}
    for r in rows:
        s = source(r)
        if r['conf'] == 'sure' and ('first check' in s or 'twice' in s) and r['gloss'] not in example:
            example[r['gloss']] = r['sign'].rstrip('ab')
    signs = []
    for r in rows:
        cur = letter_of.get(r['sign'], '')
        alts = []
        for fam in FAMILIES:
            if cur in fam:
                alts += [x for x in fam if x != cur and x not in alts]
        img = r['sign'].rstrip('ab')
        signs.append({'id': r['sign'], 'img': img, 'letter': cur, 'source': source(r), 'type': r['type'],
                      'not': r.get('not') or '', 'alts': alts,
                      'ex': {x: example[x] for x in [cur] + alts if x in example and example[x] != img}})
    # sign groups (same sign, so same letter): members of each typed group
    groups = {}
    for r in rows:
        if r['type'] != 'X':
            groups.setdefault(r['type'], []).append(r['sign'])
    for sg in signs:
        sg['group'] = sg['type'] if sg['type'] in groups and len(groups[sg['type']]) > 1 else None
    data = {'signs': signs, 'groups': {k: v for k, v in groups.items() if len(v) > 1}}
    data['stamp'] = hashlib.sha1(json.dumps(data, ensure_ascii=False).encode()).hexdigest()[:8]
    out = OUTD / 'confidence'; out.mkdir(exist_ok=True)
    page = (HERE / 'red_1r_confidence_template.html').read_text(encoding='utf-8')
    (out / 'index.html').write_text(page.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False)), encoding='utf-8')
    print(out / 'index.html', len(signs), 'signs', sum(1 for s in signs if s['letter']), 'with a letter')


if __name__ == '__main__':
    main()
