"""Target folders: copies of his records, credits, dates, groups, notes, and docs/_ww1_links.json (the links to his records,
shown by the site under each document). Writes targets_done.json."""
import collections
from common import *
R = req(); X = {x['no']: x for x in R}; M = inp('matched.json'); V = inp('measure.json'); RA = inp('raised.json'); done = {}
pc = lambda v: f'{100 * v:.0f}%'; flat = lambda s: ' '.join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s or '').split()).rstrip('.'); HEAD = f"## Readings on ww1ciphers.com, from George Lasry's requests of {DAY}"
def why(x):
    k = x['no']; v = V[k]; r = RA.get(k); hs = v['his_share']
    if r and r['raised']: return f"State raised from \"{r['old']}\" to \"{r['state']}\": our own key gives {r['words'] - r['holes']} of the {r['words']} words letter for letter ([{r['file']}]({r['file']}))."
    if x['kind'] == 'missing_telegram': return 'Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.'
    s = f'{pc(hs)} of the words of his text stand without brackets. ' if hs is not None else 'His record gives no running text to count. '
    if v.get('conf_share') is not None: s += f"Our own key on our own transcription gives {pc(v['conf_share'])} letter for letter. "
    else: s += 'Not measured against our own text: there is none of this message, or it does not align. '
    return s + 'State kept' + (f": {r['why']}." if r else '.')
def block(x):
    r = x['record']; L = [f"## /m/{x['m']}: {r['title']}", '', f"- Record: {W}{x['m']}", f"- Date: {r['date']}"]
    if r.get('from') or r.get('to'): L.append(f"- From → to: {flat(r.get('from')) or '?'} → {flat(r.get('to')) or '?'}")
    L.append(f"- Archive reference: {flat(r['archive'])}" + (f" ([archive image]({r['sourceUrl']}))" if r.get('sourceUrl') else '')); L += [f"- Key: {flat(r['key'])}", f"- Credit: {flat(r['decryption'])}."]
    if r.get('status'): L.append(f"- State there: {r['status']}")
    gs = [g for g in r['groups'] if g[3] != 'en clair']
    c = lambda s: re.sub(r'\s+', ' ', s or '').replace('=', '≡').strip()
    if any(g[2] for g in gs): L.append('- Groups (cipher = reading): ' + ' '.join(f'{c(g[0])}={c(g[2]) or "?"}' for g in gs))
    else: L += ['- Transcription:', '', '```', r['transcription'].strip('\n'), '```', '']
    if r.get('german'): L.append(f"- Reading: {flat(r['german'])}")
    if r.get('english') and r['english'] != r.get('german'): L.append(f"- Translation: {flat(r['english'])}")
    return '\n'.join(L) + '\n'
by = collections.OrderedDict()
for x in R:
    t = M[x['no']]['folder']
    if 'record' in x and t and t not in ('slatercanada1900', 'kodst1920c'): by.setdefault(t, []).append(x)
for t, xs in by.items():
    f = f'targets/{t}/ww1ciphers_lasry.md'; mark = f'<!-- requests of {TODAY} -->'
    old = rd(f) if (ROOT / f).exists() else f"# George Lasry's readings on the WWI Cipher Repository: {t}\n"
    for x in xs: done[x['no']] = dict(target=t, doc=M[x['no']]['doc'], why=why(x))
    if mark in old: continue
    o = [mark, '', f'# From his requests of {DAY}', '', f"Copied from {LIST}. Each record below is as ww1ciphers.com publishes it; the", 'reading is by the person named in its credit line, and the page there is the authority. Counts are his.', '']
    wr(f, old.rstrip('\n') + '\n\n' + '\n'.join(o) + '\n' + '\n'.join(block(x) for x in xs))
    if not (ROOT / f'targets/{t}/profile.json').exists(): continue
    p = load(t); L = [x for x in xs if 'George Lasry' in x['record']['decryption']]
    if L: credit(p, {'who': 'lasry', 'role': 'solution', 'date': '2026-12', 'covers': 'ww1ciphers readings, requests of 2 Jan 2027', 'source': W + str(L[0]['m']), 'note': f"Fuller readings on the WWI Cipher Repository of {len(L)} message(s): " + '; '.join(f"m/{x['m']}: {flat(x['record']['decryption'])}" for x in L[:12]) + ('; and further ones' if len(L) > 12 else '') + '. Copied into ww1ciphers_lasry.md; our counts are not raised by them unless a document says so.'})
    step(p, f'{LIST}: {len(xs)} record(s) of this target copied into ww1ciphers_lasry.md with their credit lines and measured against our own decryption where we have one.'); save(t, p)
    notes(t, HEAD, 'His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.\n\n' + '\n'.join(f"- [{x['record']['title']}]({W}{x['m']}). {done[x['no']]['why']}" for x in xs))
# the 13 credit requests
CH = f'## Credit order ({DAY})'
def cr(t, no, txt, *cs, edit=None, before=None):
    p = load(t)
    if edit: edit(p)
    for c in cs: credit(p, c, before)
    step(p, f"Credits corrected at George Lasry's request of {DAY} ({', '.join(no)}): {txt}", 'verification'); save(t, p); notes(t, CH, f"At George Lasry's request ({', '.join(no)} of `research/ww1ciphers_lasry_2027-01-02/requests.md`): {txt}")
    for n in no: done[n] = dict(target=t, doc=M[n]['doc'], why='Credits corrected in profile.json and NOTES.md.')
S = lambda who, date, covers, m, note: {'who': who, 'role': 'solution', 'date': date, 'covers': covers, 'source': W + str(m) if isinstance(m, int) else m, 'note': note}
def ed(role):
    def g(p):
        for c in p['outcome']['credits']:
            if c['who'] == 'dudout' and c['role'] == 'transcription': c['role'] = role
    return g
cr('columbus1916', ['R0001', 'R0002', 'R0003', 'R0004', 'R0005'], 'Brice Dudout is credited with the solution of documents T0 to T3 (transcription, key and readings); Bernardo Montalvo is credited as an earlier solver of T3 (12 March 1916).',
   S('montalvo', '2026-12', 't3', 'https://zenodo.org/records/25595075', 'Reading of the telegram of 12 March 1916 in "Mexican cipher telegrams", version 4, December 2026.'), edit=ed('solution'), before=('dudout',))
cr('dresden1913', ['R0006'], 'Daniel Bourdeau is credited with the first solution of 13 December 2026 (key 720 and four groups); George Lasry read the other four groups.', S('bourdeau', '2026-12-13', 'key 720 and four groups', X['R0006']['m'], 'First solution, before George Lasry read the other four groups.'), before=('lasry',))
cr('funchal1905', ['R0007', 'R0008', 'R0009', 'R0010'], 'George Lasry is credited with the modern decryption of doc04, doc05, doc06 and doc16 in December 2026, before William L. L. Williams V read further groups of them from the printed code book.', S('lasry', '2026-12', 'doc04, doc05, doc06, doc16', X['R0007']['m'], 'Modern decryption of four telegrams on The WWI Cipher Repository; the remaining groups read from the printed code book by William L. L. Williams V.'), before=('williamsv', 'diogovalada'))
cr('kopp1920no385', ['R0011'], 'Vincent Johansson is credited with a solution of 26 December 2026: the third copy of the dispatch and its reading (issue #4291).', S('johansson', '2026-12-26', 'dispatch 385/395, third copy', 'https://github.com/dbourdeau/cyphersolver/issues/4291', 'Reading with the third copy; the ww1ciphers.com record credits Andrew Beling and Vincent Johansson.'))
cr('madero1910', ['R0012'], 'the letter of 15 December 1910 (catalogue 7281) was read by Tarruck Wheeler, and independently by George Lasry, in December 2026 with the card of the "clave de Dallas"; minimumnz identified the letter. The entry is closed.',
   S('tarruckwheeler', '2026-12', 'catalogue 7281', X['R0012']['m'], 'Read with the card of the "clave de Dallas"; letter identified by minimumnz.'), S('lasry', '2026-12', 'catalogue 7281', X['R0012']['m'], 'Independent reading.'))
cr('sofia1917', ['R0013'], 'Brice Dudout is credited with the solution of 23 December 2026 (proposed partial key of the code, most of five telegrams decoded, pull request #3384).', edit=ed('solution'))
# dates
def sub(f, a, b, need=1):
    s = rd(f); n = s.count(a); assert n >= need, (f, a, n); wr(f, s.replace(a, b))
t = 'colonias1916'; p = load(t)
for d in p['documents']:
    if d['id'] == '11685': d['date'] = '3 January 1917'
for e in p['outcome']['texts']:
    if e['doc'] == '11685': e['label'] = e['label'].replace('8 January 1917', '3 January 1917')
step(p, f'{LIST}: date of 11685 corrected to 3 January 1917 (the header reads "em 3"); five other readings of figures noted in the transcriptions (R0499 to R0503), not compared with the scans here.', 'verification'); save(t, p)
sub('targets/colonias1916/NOTES.md', 'Angola no. 5, 8 January 1917', 'Angola no. 5, 3 January 1917')
for f in (ROOT / 'targets/colonias1916').rglob('11685.*'):
    r = f.relative_to(ROOT).as_posix()
    if '8 January 1917' in rd(r): sub(r, '8 January 1917', '3 January 1917')
done['R0492'] = dict(target=t, doc='11685', why='Date corrected.')
G = {'R0499': ('11748', '61447 (Viana) for 61427 and 17635 (exportar) for 17435'), 'R0500': ('11733', '31869 (parlamentário) for 31969'), 'R0501': ('11704', '9341 (idêntico) for 9343'), 'R0502': ('11704', 'one group 3150 (coronel) where this copy has 38508 36564 1394'), 'R0503': ('11708', '38493 (diz) for 28493')}
for k, (d, s) in G.items():
    f = f'targets/colonias1916/transcriptions/{d}.txt'; L = rd(f).split('\n'); ln = f"# George Lasry reads {s} ({W}{X[k]['m']}, 2 January 2027); not compared with the scan here, so the figures below are unchanged."
    if ln not in L: i = next(i for i, l in enumerate(L) if not l.startswith('#')); L.insert(i, ln); wr(f, '\n'.join(L))
    done[k] = dict(target=t, doc=d, why='His figures noted at the head of the transcription; not put into the text, because we have not compared the scan.')
def setdate(t, doc, new, no):
    p = load(t); d = next(d for d in p['documents'] if d['id'] == doc); old = d.get('date'); d['date'] = new
    step(p, f'{LIST} ({no}): date of {doc} corrected from "{old}" to "{new}".', 'verification'); save(t, p); notes(t, f"## Date corrected ({DAY})", f'{doc} is dated {new}, not "{old}": {X[no]["reason"].split(": ", 1)[-1]} (George Lasry, {no}; not compared with the scan here).'); done[no] = dict(target=t, doc=doc, why='Date corrected.')
p = load('moroz1922'); next(d for d in p['documents'] if d['id'] == '12174')['date'] = '15 February 1922, sent 17 February'
step(p, f'{LIST} (R0493): sending date of 12174 added, 17 February (heading "17/2 1525"); the text is dated 15 February.', 'verification'); save('moroz1922', p)
notes('moroz1922', f"## Date of no. 300 ({DAY})", 'George Lasry (R0493) asks for 17 February 1922: the heading reads "17/2 1525", sent 17 February at 15.25. The catalogue entry (12174) has the text dated Sevastopol 15 February and sent on 17-18 February. Both are given now; the scan was not looked at again.'); done['R0493'] = dict(target='moroz1922', doc='12174', why='Sending date 17 February added. 15 February stays as the date of the text, as in our catalogue entry; the scan was not looked at again.')
setdate('servin1923/diaz_letters_1921_1922', 'DCXXI.7.697.1', '15 December [1922]', 'R0494')
# links: one file, read by the site build
K = {'note': "Records of the WWI Cipher Repository (https://www.ww1ciphers.com/m/<number>) for the messages of our target folders, by document id ('' = the folder as a whole). From George Lasry's lists; links of catalogue entries stand in catalogue.json.", 'targets': {}, 'other': {}}
for x in R:
    v = M[x['no']]
    if x['kind'] == 'group' or x['kind'] == 'date' or (x['kind'] == 'missing_telegram' and v['folder'] in ('slatercanada1900', 'kodst1920c')): continue
    if v['folder']: L = K['targets'].setdefault(v['folder'], {}).setdefault(v['doc'] or '', [])
    elif not v['cat']: L = K['other'].setdefault(x['target'], [])
    else: continue
    if v['m'] not in L: L.append(v['m'])
for a in K['targets'].values():
    named = {n for d, b in a.items() if d for n in b}
    if '' in a: a[''] = [n for n in a[''] if n not in named]
    if a.get('') == []: del a['']
    for b in a.values(): b.sort()
K['targets'] = dict(sorted(K['targets'].items())); wr('docs/_ww1_links.json', json.dumps(K, ensure_ascii=False, indent=1) + '\n')
s = rd('targets/dallas1911/NOTES.md')
if 'R0012' not in s: notes('dallas1911', f"## Catalogue 7281 ({DAY})", "The letter of 15 December 1910 (catalogue 7281), listed above as decoded, not read, is recorded as read on The WWI Cipher Repository (" + W + str(X['R0012']['m']) + ") by Tarruck Wheeler, and independently by George Lasry, in December 2026 with the card of the \"clave de Dallas\"; minimumnz identified the letter (R0012). The catalogue entry is closed on that record. The reading itself was not in the list and was not checked here.")
out('targets_done.json', done); print(len(by), 'folders', len(done), 'requests;', sum(len(b) for a in K['targets'].values() for b in a.values()), 'document links,', sum(map(len, K['other'].values())), 'other')
