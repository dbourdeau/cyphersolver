"""After raise_docs.py and apply_targets.py: one raise lowered after reading the folder, and the status lines,
tables and catalogue outcomes that name the old states."""
import subprocess
from common import *
RA = inp('raised.json'); D = inp('targets_done.json')
def note(no, new):
    t = D[no]['target']; old = D[no]['why']; s = rd(f'targets/{t}/NOTES.md'); assert s.count(old) == 1, (no, s.count(old)); wr(f'targets/{t}/NOTES.md', s.replace(old, new)); D[no]['why'] = new
# Lezhava 6912: provisional key, object and verb complements open -> read in part
t = 'lezhava1920no6912'; p = load(t); e = p['outcome']['texts'][0]; e['state'] = 'read in part'; p['outcome']['class'] = 'read in part'
e['reading_review'].update(grade='B', note='Connected sentences, but the order is provisional and the words that say who is supported and with what are open; kept at read in part for that reason although 17 of 20 words stand, STOP and the spelled number included.')
if not p['outcome'].get('gaps'): p['outcome']['gaps'] = [{'item': 'the object KAS and the kind of support', 'blocker': 'workable', 'detail': 'Three words in brackets; the folder leaves the fragment open.'}]
for d in p['documents']:
    if d['id'] == '6910': d['read'] = 'read in part'
save(t, p); RA['R0237'].update(state='read in part')
note('R0237', 'State raised from "decoded, not read" to "read in part": our own key gives 17 of the 20 words letter for letter ([ww1ciphers_6910.md](ww1ciphers_6910.md)), STOP and the spelled number included; the order is provisional and the words that say who is supported, and with what, are open, so it is not called read.')
s = rd('targets/kaspij1920/NOTES.md')
for doc, a, b in (('9562`', 'decoded, not read', 'read in part'), ('8530-14`', 'decoded, not read', 'read in part')):
    L = s.split('\n'); i = [i for i, l in enumerate(L) if l.startswith('| `' + doc) and f'| `{a}` |' in l]; print(doc, len(i))
    for j in i: L[j] = L[j].replace(f'| `{a}` |', f'| `{b}` (2 Jan 2027; `{a}` before, by the count in this row) |', 1)
    s = '\n'.join(L)
wr('targets/kaspij1920/NOTES.md', s)
# status lines
NEW = {'kwadrat1921rowne257': 'R0236', 'kaspij1920no1066': 'R0183'}
for t, no in NEW.items():
    r = RA[no]; s = rd(f'targets/{t}/NOTES.md'); L = s.split('\n'); i = next(i for i, l in enumerate(L) if l.startswith('Status: decoded, not read'))
    L[i] = f"Status: in progress. Read in part since {DAY}: {r['words'] - r['holes']} of the {r['words']} words of George Lasry's text stand on our own key ([{r['file']}]({r['file']})). Before: " + L[i][8:]; wr(f'targets/{t}/NOTES.md', '\n'.join(L))
s = rd('targets/kopp1920no409/NOTES.md'); wr('targets/kopp1920no409/NOTES.md', s.replace('Dispatch 409 and folio 838 are decoded, not read.', "Dispatch 409 is read in part since 2 January 2027 (25 of the 43 words of George Lasry's text stand on our own key); folio 838 is decoded, not read.", 1))
s = rd('targets/lezhava1920no6912/NOTES.md'); wr('targets/lezhava1920no6912/NOTES.md', s.replace('The document is **decoded, not read**.', "The document was **decoded, not read**; since 2 January 2027 it is **read in part**, with George Lasry's fuller text ([ww1ciphers_6910.md](ww1ciphers_6910.md)).", 1))
# kodst1920b status count
p = load('kodst1920b'); T = p['outcome']['texts']; c = lambda st: sum(x.get('state') == st for x in T); cw = sum(x['cipher_words'] for x in T); ho = sum(x['holes'] for x in T); print('kodst1920b', len(T), c('read'), c('read in part'), c('decoded, not read'), cw - ho, cw, round((cw - ho) / cw, 4), p['outcome'].get('fraction_read'))
raw = (ROOT / 'catalogue.json').read_bytes(); q = raw
for t in NEW: q = q.replace(f'attempted, open: decoded in part, not read (targets/{t})'.encode(), f'attempted, open: read in part (targets/{t})'.encode())
assert q != raw; (ROOT / 'catalogue.json').write_bytes(q)
out('raised.json', RA); out('targets_done.json', D)
p = load('kodst1920b'); o = p['outcome']; o['fraction_read'] = round((cw - ho) / cw, 3); save('kodst1920b', p)
s = rd('targets/kodst1920b/NOTES.md'); L = s.split('\n'); i = next(i for i, l in enumerate(L) if l.startswith('Status: read in part (3,903'))
L[i] = f"Status: read in part ({cw - ho:,} of {cw:,} words, {100 * (cw - ho) / cw:.1f}%, across {len(T)} dispatches: {c('read')} read, {c('read in part')} read in part, {c('decoded, not read')} decoded, not read). Counts of {DAY}, after George Lasry's texts of 6726 and 6790 were taken in (last section); `docs/_replay.py kodst1920b --check` finds no unmarked difference."; wr('targets/kodst1920b/NOTES.md', '\n'.join(L))

o['fraction_read_source'] = f'{cw - ho:,} of {cw:,} words stand ({ho:,} holes), outcome.texts, 2 January 2027.'
for g in o.get('gaps') or []:
    for k in g:
        if isinstance(g[k], str): g[k] = g[k].replace('2,913', f'{ho:,}').replace('2913', str(ho))
save('kodst1920b', p)
for t, a, b in (('kaspij1920no1066', '12 bracketed words', None), ('kwadrat1921rowne257', '53 bracketed words', None)):
    p = load(t); h = p['outcome']['texts'][0]['holes']; js = json.dumps(p['outcome'].get('gaps'), ensure_ascii=False); assert a in js, (t, js); p['outcome']['gaps'] = json.loads(js.replace(a, f'{h} bracketed words')); save(t, p)
p = load('kaspij1920'); T = [e for e in p['outcome']['texts'] if e.get('state') in ('read', 'read in part')]; w = sum(e['cipher_words'] for e in T); h = sum(e['holes'] for e in T)
p['outcome'].update(fraction_read=round((w - h) / w, 3), fraction_read_source='Words that stand in the texts read in part: ' + '; '.join(f"{e['doc']} {e['cipher_words'] - e['holes']}/{e['cipher_words']}" for e in T) + f' (2 January 2027; {len(T)} texts).')
if 'method_basis' in p['outcome']: p['outcome']['method_basis'] = p['outcome']['method_basis'].rstrip() + f' Since 2 January 2027 {len(T)} texts are read in part.'
save('kaspij1920', p)
def put(f, a, b):
    s = rd(f); assert s.count(a) >= 1, (f, a); wr(f, s.replace(a, b, 1))
SINCE = ' (read in part since 2 January 2027, with the fuller text in `{}`)'
for t, fs, fn in (('chicherin1920no8870', ('NOTES.md', 'WRITEUP.md'), 'ww1ciphers_6699.md'), ('lezhava1920no6912', ('WRITEUP.md',), 'ww1ciphers_6910.md'), ('kaspij1920no1066', ('translation.md',), 'ww1ciphers_cat11287.md'), ('kwadrat1921rowne257', ('translation.md',), 'ww1ciphers_cat8526.md')):
    for f in fs:
        s = rd(f'targets/{t}/{f}'); m = re.search(r'(\*\*|`)?[Dd]ecoded, not read(\*\*|`)?', s); assert m, (t, f); wr(f'targets/{t}/{f}', s[:m.end()] + SINCE.format(fn) + s[m.end():])
# state column of the two copy folders, from the profiles
for t in ('slatercanada1900', 'kodst1920c'):
    st = {e['doc']: e['state'] for e in load(t)['outcome']['texts']}; L = rd(f'targets/{t}/NOTES.md').split('\n'); n = 0
    for i, l in enumerate(L):
        m = re.match(r'\| \[(m\d+)\]', l)
        if m and m[1] in st:
            q = re.sub(r'\| (read|read in part|decoded, not read|not read) \|', f'| {st[m[1]]} |', l, count=1); n += q != l; L[i] = q
    wr(f'targets/{t}/NOTES.md', '\n'.join(L)); print(t, 'rows brought up to date', n)
# the other two dates, in labels, tables and headings
put('targets/servin1923/diaz_letters_1921_1922/NOTES.md', 'DCXXI.7.697.1.0001.jpg) | 16 December [year not on the page] |', 'DCXXI.7.697.1.0001.jpg) | 15 December [1922] |')
for f in ('profile.json', 'texts/DCXXI.7.697.1_reading.md', 'texts/DCXXI.7.697.1_translation.md'): put(f'targets/servin1923/diaz_letters_1921_1922/{f}', '16 December [year not on the page]', '15 December [1922]')
