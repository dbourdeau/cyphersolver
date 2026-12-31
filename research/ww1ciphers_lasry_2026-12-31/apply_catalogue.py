"""Part D (catalogue entries), and the entries of targets whose reading changed on this list. An entry with no target of ours
becomes 'read elsewhere' with his credit line, not counted; less than half of the words read: stays open. An entry held by a
target of ours only gets a sentence and the link. Writes catalogued.json."""
import sys, collections
from common import *
from measure import words, running
sys.path.insert(0, str(ROOT / 'tools')); import ww1_sync as W1  # noqa: E402
MARK = "George Lasry's requests of 31 Dec 2026"; FOLDER = 'research/ww1ciphers_lasry_2026-12-31'
R = {r['id']: r for r in json.loads((HERE / 'records.json').read_text(encoding='utf-8'))}
raw = (ROOT / 'catalogue.json').read_bytes(); data = json.loads(raw.decode('utf-8')); cat = {e['id']: e for e in data['entries']}
# entries that a target of ours reads or decodes: sentence only (and an outcome where the entry had none)
OURS = {11216: ('', 'The reading is that of targets/berzin1921no515.'), 6928: ('', 'The reading is that of targets/sobol1921.'),
        12752: ('read in part (targets/cpa1920, document a0527)', 'Read by WAINUT, October 2026: document a0527 of targets/cpa1920.'),
        12356: ('', 'Held by targets/joostens1900 (Brice Dudout, PR #4260).'), 2647: ('', 'See targets/mabeyn1901.'),
        6632: ('', 'Our own count stays: decoded, not read (targets/kopp1920no594).'), 7000: ('', 'Our own count stays: decoded, not read (targets/natisk1920).'),
        6698: ('', 'Our own decode is in targets/kopp1920no453.'), 6793: ('', 'This is the Riga copy of the circular Ew. No. 5622/II (PDF pp. 13-14); a document of targets/kodst1920b.')}
EXTRA = {  # entries of raised or copied messages
 11491: ('attempted, open: read in part (targets/camargo1908)', 'Read in part, 33 of 39 cipher words: solved by Brice Dudout, confirmed by George Lasry (targets/camargo1908; https://www.ww1ciphers.com/m/{R027}).'),
 11492: ('attempted, open: read in part (targets/lozano1908)', 'Three of the four telegrams are read: table by Brice Dudout, read again by George Lasry (targets/lozano1908; https://www.ww1ciphers.com/m/{R172}).'),
 11849: ('attempted, open: read in part (targets/srslips1907)', 'The slips are read in part, 294 of 380 words: key and readings by Brice Dudout, further readings by George Lasry (targets/srslips1907; https://www.ww1ciphers.com/m/{R204}).'),
 7443: ('', 'George Lasry and Prilep read this fragment with the code table of João Costa, all but one of its groups (https://www.ww1ciphers.com/m/{R184}; copied in targets/pais1915/ww1ciphers_lasry.md).'),
 669: ('', 'Two German radiograms of the entry (24 May and 29 July 1921, Code 04455) are read by George Lasry (https://www.ww1ciphers.com/m/{R516}, https://www.ww1ciphers.com/m/{R517}; targets/code04455radio1921).'),
 1445: ('', 'One letter (2 November 1921) is read by George Lasry with the key of targets/mina1922 (https://www.ww1ciphers.com/m/{R519}).'),
 1468: ('', 'One telegram (Rubio Navarrete, Lampazos) is read by George Lasry with the list of targets/tellez1913 (https://www.ww1ciphers.com/m/{R520}).')}
clean = lambda s: ' '.join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s).split()).rstrip('.')
done = {}
def link(e, u):
    e.setdefault('links', [])
    if not any(l.get('href') == u for l in e['links']): e['links'].append({'label': 'WWI Cipher Repository (George Lasry, requests of 31 Dec 2026)', 'href': u})
for r in R.values():
    if not r['type'].startswith('Cat'): continue
    u = W + r['ww1'][0]; ln = clean(r['credit']); m = re.match(r'(\d+) of (\d+)', r['read']); x = words(running(r['record'])); ws = sum(s for _, s in x) / len(x) if x else 0
    sh = int(m[1]) / int(m[2]) if m else ws; cover = f' ({m[1]} of {m[2]} groups)' if m else f' (about {100 * ws:.0f}% of the words of his text without brackets)'
    done[r['id']] = 'no catalogue entry' if not r['catalogue'] else ''
    for i in map(int, r['catalogue']):
        e = cat[i]
        if MARK in (e.get('status') or ''): done[r['id']] = 'already done'; continue
        link(e, u); st = f'{ln}{cover}, first on The WWI Cipher Repository in December 2026 ({u}; {MARK}, {FOLDER}).'
        if i in OURS or (e.get('outcome') and not e['outcome'].startswith('read elsewhere')):      # held here: sentence only
            o, s = OURS.get(i, ('', '')); e['status'] = (e.get('status') or '').replace('Listed as undeciphered by the WWI Cipher Repository.', '').strip(); e['status'] = f'{e["status"]} {s} On The WWI Cipher Repository: {ln}{cover} ({u}; {MARK}).'.replace('  ', ' ').strip()
            if o: e['outcome'] = o
            done[r['id']] += f'{i}: status and link, held by a target; '
        elif (e.get('outcome') or '').startswith('read elsewhere'): done[r['id']] += f'{i}: already read elsewhere, link added; '
        elif sh < .5 and not re.match('contemporary', ln, re.I):
            e['status'] = f'Read in part, less than half: {st} The rest is open.' + ('' if W1.STOCK.match(e.get('status') or '') else ' Earlier: ' + (e.get('status') or '')); done[r['id']] += f'{i}: under half read, stays open; '
        else:
            e['status'] = st + ('' if W1.STOCK.match(e.get('status') or '') else ' Earlier: ' + (e.get('status') or '')); e['counted'] = False
            part = 'partially deciphered' in r['read'] or sh < .95 and not re.match('contemporary', ln, re.I)
            e['outcome'] = W1.outcome_of(('Partial: ' if part and not ln.lower().startswith('partial') else '') + ln)
            add = f"Read on George Lasry's WWI Cipher Repository ({MARK}). Not counted; the reading is his, or the named solver's, and is linked, not copied."
            e['note'] = f"{e['note'].rstrip()} {add}" if e.get('note') else add; done[r['id']] += f'{i}: read elsewhere{", in part" if part else ""}; '
for i, (o, s) in EXTRA.items():
    e = cat[i]
    if MARK in (e.get('status') or ''): continue
    for k in re.findall(r'\{(R\d+)\}', s): link(e, W + R[k]['ww1'][0]); s = s.replace('{' + k + '}', R[k]['ww1'][0])
    e['status'] = f'{(e.get("status") or "").rstrip()} {s[:-1]} ({MARK}).'.replace(') (George', '; George').strip()
    if o and not e.get('outcome'): e['outcome'] = o
text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
(ROOT / 'catalogue.json').write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw[:200] else text).encode('utf-8'))
(HERE / 'catalogued.json').write_text(json.dumps(done, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
print(collections.Counter(re.sub(r'\d+: ', '', v) for v in done.values()))
