"""Part B outside Kod St I: documents whose measured state rises when George Lasry's reading is taken.
A word counts only when our own decryption file gives every letter of it; all other words are bracketed (other_merge.py).
Each text below was read as sentences before its state was changed."""
from common import *
from other_merge import merge, M, BY
from measure import sect
RAISE = {  # request: (state, cipher words, holes, remark); None = as measured by merge()
 'R018': ('read', 14, 2, 'Counted in code groups: the two groups of the place name are open. George Lasry reads Servia. The values rest on Roll 854 only.'),
 'R172': ('read', 6, 1, '70 = r was added to the table after its test, from this telegram.'),
 'R003': ('read', 8, 1, 'One wrong number: regrcsar for regresar.'),
 'R004': ('read', 4, 0, ''),
 'R027': None, 'R169': None, 'R204': None, 'R205': None, 'R216': None}
# Not raised although our letters give 60% or more of his words: these folders count words in their own words.tsv, where
# a word on a rare or probable cell is a hole, and their replay.py holds the profile to that count.
STRICT = ['R072', 'R178', 'R203', 'R045', 'R046', 'R062', 'R063', 'R064', 'R065', 'R068', 'R163', 'R176', 'R185', 'R196', 'R197', 'R198']
DOC = {'R003': ('lozano1908', 't2'), 'R004': ('lozano1908', 't3')}
if __name__ == '__main__':
    log = []
    for rid, v in RAISE.items():
        r = BY[rid]; t, doc = DOC.get(rid) or (M[rid]['target'], M[rid]['doc']); p = load(t); o = p['outcome']
        x = next(y for y in o['texts'] if y['doc'] == doc or (isinstance(y['doc'], list) and doc in y['doc']))
        if rid in DOC: M[rid].update(target=t, doc=doc)
        text, w, h = merge(rid); state = 'read in part'; rem = ''
        if v: state, w, h, rem = v
        ww = W + r['ww1'][0]; old = (x.get('state'), x.get('read_share')); d = 'ww1ciphers_lasry_texts'; (ROOT / f'targets/{t}/{d}').mkdir(exist_ok=True)
        name = re.sub(r'[^\w.-]+', '_', str(doc)); prev = x.get('reading') or x.get('decryption')
        wr(f'targets/{t}/{d}/{name}_reading.md', f'# {x.get("label") or doc}: George Lasry\'s reading, compared with our key\n\n{text}\n\n## Marks\n\nSource: {ww}, adopted at his request of 31 December 2026. [ ] = unread, supplied, or not given letter for letter by our own decryption file. {{ }} = in clear in the message. {rem}\n')
        en = sect(r['record'], 'English') or ''
        trans = f'targets/{t}/{d}/{name}_translation.md'
        if en: wr(trans, f'# {x.get("label") or doc}: English\n\n{en}\n\nGeorge Lasry\'s translation of his full text ({ww}). It also renders words that stand in square brackets in the reading.\n'); x['translation'] = trans.split('/', 2)[2]
        x.update(reading=f'{d}/{name}_reading.md', state=state, cipher_words=w, holes=h, read_share=round((w - h) / w, 3)); x.pop('reading_section', None)
        x['note'] = ((x.get('note') or '').replace(' Kept as decoded, not read pending maintainer reading_review.', '') + f' State and counts of 31 December 2026, after George Lasry\'s reading ({ww}) was compared with our decryption: before, {old[0]}, {old[1]}; the earlier reading stays in {prev}. {rem}').strip()
        if state == 'read' and (w - h) / w < .95: x['floor_used'] = True
        x['reading_review'] = dict(grade='B', by='Claude Opus 5.6 (AI agent, for the maintainers); not a person', date=TODAY, reader_kind='model', independent=False, note=f"Read as sentences: George Lasry's text with every word that our decryption does not give letter for letter in brackets; {w - h} of {w} stand. " + ('A list of names and addresses, not prose; the entries are whole.' if rid == 'R204' else 'The sense holds around the holes.'))
        for y in p['documents']:
            if y['id'] == doc: y['read'] = state
        save(t, p); log.append(dict(id=rid, target=t, doc=doc, before=old, state=state, words=w, holes=h, english=bool(en) or bool(x.get('translation')))); print(rid, t, doc, old, '->', state, f'{w-h}/{w}', 'EN' if en else 'no EN: ' + str(x.get('translation')))
    json.dump(log, open(HERE / 'raised.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
