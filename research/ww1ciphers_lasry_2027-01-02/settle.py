"""After raise_docs.py and apply_targets.py: two raises taken back or lowered after reading the folders, and the status lines,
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
# Kaspij 8533-14: the folder keeps it outside its count (translation of the time)
t = 'kaspij1920'; base = json.loads(subprocess.run(['git', 'show', f'HEAD:targets/{t}/profile.json'], cwd=ROOT, capture_output=True).stdout.decode('utf-8')); p = load(t)
for L, B in ((p['outcome']['texts'], base['outcome']['texts']),):
    for i, e in enumerate(L):
        if e['doc'] == '8533-14': L[i] = next(b for b in B if b['doc'] == '8533-14')
for i, d in enumerate(p['documents']):
    if d['id'] == '8533-14': p['documents'][i] = next(b for b in base['documents'] if b['id'] == '8533-14')
save(t, p)
for f in ('ww1ciphers_8533-14.md', 'ww1ciphers_8533-14_en.md'): (ROOT / 'targets' / t / f).unlink(missing_ok=True)
RA['R0178'].update(raised=False, why='the folder keeps this copy outside its count, because a translation of the time exists')
note('R0178', 'Our own key on our own transcription gives 62% of his words letter for letter. State kept: the folder keeps this copy outside its count, because a translation of the time exists.')
s = rd('targets/kaspij1920/NOTES.md')
for doc, a, b in (('9546`', 'read in part', 'read'), ('9562`', 'decoded, not read', 'read in part'), ('8530-14`', 'decoded, not read', 'read in part')):
    L = s.split('\n'); i = [i for i, l in enumerate(L) if l.startswith('| `' + doc) and f'| `{a}` |' in l]; print(doc, len(i))
    for j in i: L[j] = L[j].replace(f'| `{a}` |', f'| `{b}` (2 Jan 2027; `{a}` before, by the count in this row) |', 1)
    s = '\n'.join(L)
wr('targets/kaspij1920/NOTES.md', s)
# status lines
NEW = {'kwadrat1921rowne257': 'R0236', 'kaspij1921no4op': 'R0192', 'kaspij1920no1066': 'R0183'}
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
