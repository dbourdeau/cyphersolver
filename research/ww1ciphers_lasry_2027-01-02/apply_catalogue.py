"""Catalogue entries: readings of messages no folder of ours reads, date and group corrections, and the links.
An entry his record reads becomes 'read elsewhere' with his credit line, not counted; under half read, or an entry with
further unread messages, stays open with a sentence. Writes catalogued.json."""
import collections
from common import *
sys.path.insert(0, str(ROOT / 'tools')); import ww1_sync as W1  # noqa: E402
R = req(); M = inp('matched.json'); V = inp('measure.json'); MARK = f"George Lasry's requests of {DAY}"; FOLDER = 'research/ww1ciphers_lasry_2027-01-02'
raw = (ROOT / 'catalogue.json').read_bytes(); data = json.loads(raw.decode('utf-8')); C = {e['id']: e for e in data['entries']}
MORE = {669, 12009, 12010, 12072}          # the entry has further messages that his record does not read
LABEL = 'WWI Cipher Repository (George Lasry)'
clean = lambda s: ' '.join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s).split()).rstrip('.')
done = collections.defaultdict(list)
stock = lambda s: bool(W1.STOCK.match(s)) and len(s) < 110      # the stock sentence alone; anything longer is kept
NOTE = {9039: ' His record gives a full German text and calls it deciphered; many of its words are supplied by him and stand in brackets.'}
EXTRA = {7081: f"Three pairs of letters are annotated on the first strips, as George Lasry's record shows ({W}{next(x['m'] for x in R if x['no'] == 'R0017')}; {MARK}, {FOLDER}); the two lines of this entry are unread.",
         10792: f"A word is proposed for each of the 96 groups, but the text does not form sentences, so the entry stays open: Modern decryption by George Lasry, December 2026; page addition found by Vincent Johansson, December 2026, on The WWI Cipher Repository ({W}{next(x['m'] for x in R if x['no'] == 'R0037')}; {MARK}, {FOLDER})."}
def link(e, m):
    L = e.setdefault('links', [])
    if any(l.get('href') == W + str(m) for l in L): return False
    L.append({'label': LABEL, 'href': W + str(m)}); return True
two = collections.Counter(i for x in R if x['kind'] == 'reading' for i in M[x['no']]['cat'])
for x in R:
    v = M[x['no']]
    if x['kind'] != 'reading' or not v['cat']: continue
    d = V[x['no']]; r = x['record']; ln = clean(r['decryption']); old = re.match('handwritten|contemporary', ln, re.I)
    q = re.search(r'(\d+) of (\d+) groups read', x['should'] + ' ' + x['reason'])
    if not d['groups_read'] and q and int(q[1]): d = {**d, 'groups_read': int(q[1]), 'groups': int(q[2])}      # his own count, where the record marks letters, not groups
    short = not d['groups_read'] and d['words'] < d['groups'] / 5      # only a heading or a line of a long message
    g = d['groups_read'] > 0; sh = d['groups_read'] / d['groups'] if g else d['his_share'] or 0
    cover = f" ({d['groups_read']} of {d['groups']} groups)" if g else f" (about {100 * (d['his_share'] or 0):.0f}% of the words of his text without brackets)"
    for i in v['cat']:
        e = C[i]; link(e, x['m']); u = W + str(x['m']); s0 = e.get('status') or ''
        if u in s0 and MARK in s0: done[x['no']].append(f'{i}: already done'); continue
        st = f'{ln}{cover}, on The WWI Cipher Repository ({u}; {MARK}, {FOLDER}).'
        own = v['folder'] and not v['folder'].startswith('pais') or e.get('outcome') and not e['outcome'].startswith('read elsewhere')
        if own or i in MORE:
            e['status'] = f"{s0} On The WWI Cipher Repository{', one message of this entry' if i in MORE else ''}: {ln}{cover} ({u}; {MARK}).".strip(); done[x['no']].append(f"{i}: status and link, {'the entry has further unread messages' if i in MORE else 'held by a target of ours'}")
        elif i in EXTRA or short: e['status'] = (EXTRA.get(i) or f"Only a line is read ({d['words']} words; the message has about {d['groups']} groups): {ln}, on The WWI Cipher Repository ({u}; {MARK}, {FOLDER}). The rest is open.") + ' Earlier: ' + s0; done[x['no']].append(f'{i}: ' + ('only a line or a few letters are read, stays open' if i != 10792 else 'values for all groups, but the text does not form sentences, stays open'))
        elif sh < .5 and not old: e['status'] = f'Read in part, less than half: {st} The rest is open.' + NOTE.get(i, '') + ('' if stock(s0) else ' Earlier: ' + s0); done[x['no']].append(f'{i}: under half read, stays open')
        else:
            part = r.get('status') == 'partial' or sh < .75
            e['status'] = (st + ' Earlier: ' + s0) if two[i] == 1 or MARK not in s0 else f'{st} {s0}'; e['counted'] = False
            if stock(s0): e['status'] = st
            e['outcome'] = W1.outcome_of(('Partial: ' if part and not old and not ln.lower().startswith('partial') else '') + ln)
            if old: e['outcome'] = "read elsewhere: a contemporary decryption on record, in George Lasry's WWI Cipher Repository (read from existing decipherment)"
            add = f"Read on George Lasry's WWI Cipher Repository ({MARK}). Not counted; the reading is his, or the named solver's, and is linked, not copied."
            if add not in (e.get('note') or ''): e['note'] = f"{e['note'].rstrip()} {add}" if e.get('note') else add
            done[x['no']].append(f"{i}: read elsewhere{', in part' if part and not old else ''}")
e = C[7281]; w = next(x for x in R if x['no'] == 'R0012')
if MARK not in e['status']:
    e['status'] = f"Modern decryption by Tarruck Wheeler, December 2026, and independently by George Lasry, December 2026, with the card of the “clave de Dallas”; letter identified by minimumnz ({W}{w['m']}; {MARK}, {FOLDER}). Earlier: " + e['status']; e['counted'] = False
    e['outcome'] = "read elsewhere: a modern decryption by Tarruck Wheeler, in George Lasry's WWI Cipher Repository (read from existing decipherment)"; e['note'] = ((e.get('note') or '') + f" Read on George Lasry's WWI Cipher Repository ({MARK}). Not counted; linked, not copied.").strip(); link(e, w['m']); done['R0012'].append('7281: read elsewhere')
def fix(i, no, sent, **kw):
    e = C[i]
    for k, val in kw.items(): e[k] = val
    if sent not in e.get('folio_note', ''): e['folio_note'] = (e.get('folio_note', '').rstrip() + ' ' + sent).strip()
    done[no].append(f'{i}: corrected')
S = f'({MARK}; not compared with the scan here.)'
fix(11216, 'R0489', f'Dated 8 July 1921; 10 July is the date of the relay {S}', date='1921-07-08', title='Moscow to Brodowski in Berlin, wire 323, registry 4191/spe (8 July 1921, relayed 10 July)')
fix(10620, 'R0490', f'The closing reads "february seventh 1920", now taken as the date of the dispatch; 28 February is the transmission {S}', date='1920-02-07')
fix(6915, 'R0491', f'The date on the sheet is 11 Mart 1337 of the Rumi calendar, that is 24 March 1921 {S}', date='1921-03-24', title='Ali Fuad diplomatic cipher telegram 285, 24 March 1921 (11 Mart 1337)')
fix(6624, 'R0495', f'George Lasry reads the heading as radiogram no. 187, relay 113 w 144 ("nr 113 w 144 - berlin maassenstrasse neun lutowinov nr 187 swet"); we had no. 182, relay 13/144 {S}', title='Soviet cipher radiogram no. 187, Moscow to Berlin, 7 May 1921', shelfmark=C[6624]['shelfmark'].replace('original radiogram 182, relay pair 13/144', 'original radiogram 187, relay 113 w 144'), verify=C[6624]['verify'].replace('original radio serial 182 under relay pair 13/144', 'original radio serial 187 under relay 113 w 144'))
fix(12023, 'R0496', f'George Lasry reads 38919 for 98919, 92030 for 92090 and 5369 for 5969, and a closing "wa": in this hand 9 goes below the line, 3 does not {S}')
fix(12027, 'R0497', f'George Lasry reads the seventh group as 67400 {S}')
C[10620]['folio_note'] = C[10620]['folio_note'].replace(' Use the transmission date, leaving the conflicting dispatch date unresolved.', '')
C[6624]['vetting']['seen']['extent'] = C[6624]['vetting']['seen']['extent'].replace('original serial 182, relay pair 13/144', 'original serial 187, relay 113 w 144 (corrected 2 Jan 2027, George Lasry)')
t = C[7069]; J = json.dumps(t, ensure_ascii=False).replace('20222', '20229').replace('and 449', 'and 448'); t.clear(); t.update(json.loads(J)); fix(7069, 'R0498', f'The reference numbers are corrected from 20222 and 449 {S}')
n = 0
for x in R:
    if x['kind'] in ('link', 'credit', 'reading', 'date', 'group'):
        for i in M[x['no']]['cat']:
            if link(C[i], x['m']): n += 1
            if x['kind'] == 'link': done[x['no']].append(f'{i}: link added')
text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
(ROOT / 'catalogue.json').write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw[:200] else text).encode('utf-8'))
out('catalogued.json', done); print('links', n, collections.Counter(re.sub(r'\d+: ', '', s) for v in done.values() for s in v))
