"""Parts B and C outside Kod St I and Slater: copy each record into targets/<t>/ww1ciphers_lasry.md, credit it, and state
in NOTES.md what was measured and why a reading state changed or not. Writes copied.json (request -> target, outcome)."""
import collections
from common import *
R = json.loads((HERE / 'records.json').read_text(encoding='utf-8')); M = json.loads((HERE / 'measure.json').read_text(encoding='utf-8'))
raised = json.loads((HERE / 'raised.json').read_text(encoding='utf-8'))
HOME = {'R424': 'swet1921', 'R426': 'kwadrat1921', 'R427': 'burja1921'}
UP = {'R003', 'R004', 'R018', 'R027', 'R054', 'R169', 'R172', 'R204', 'R205', 'R216'}
WHY = {
 'R022': 'George Lasry identifies the four-letter groups as the naval FVB (Funkspruchverkehrsbuch) under a letter substitution. We hold no copy of the FVB or of the substitution, so his groups cannot be replayed here; the identification is credited and the state is kept.',
 'R047': 'His text goes beyond the DJIM table as this folder holds it; the values he uses beyond it are not derived here. State kept.',
 'R053': 'Already read in part; his text does not mark which words were in clear, so the share is not recounted.',
 'R055': 'The table T-G-U-Z gives a garbled text on our transcription; he restores many letters. State kept.',
 'R056': 'A telegram this folder did not hold as a document (Bouillard to Jadot, catalogue 12351): his reading, copied here.',
 'R168': 'His 19 of 27 groups rest on the Stockholm Satzbuch variant of July 1918, which this folder does not hold; not replayed. State kept.',
 'R174': 'João Costa and George Lasry read about half of the groups; under the 60% needed for "read in part". The lccompany entry is no longer a "solution".',
 'R180': 'The French clear text is complete in his reading (18 words, tox5tox5 and George Lasry). It is copied; the class of the target is about its other pieces too and is kept.',
 'R183': 'Not measured: our decryption file and his text do not align word for word. Already read in part.',
 'R184': 'Short text (6 groups) on João Costa\'s table, first credited in this folder to Prilep and George Lasry; one group stays open. The target as a whole is not read.',
 'R188': 'Not measured by letters (Chinese); half of the characters stand without brackets in his text. State kept.',
 'R194': 'He counts a word as read from its alphabetical slot between two known neighbours. The read bar here counts a slot word only when the value itself is attested, so the state is kept.',
 'R170': 'All but one of his words come out of our decryption, but 13 of the 32 cipher words rest on values taken from the context of this same telegram, and 507 and 551 are open. Read in part is kept.',
 'R016': 'Already read in part; his text confirms 48 of 74 words on our key, no more than the folder counted.'}
WHY.update({'R023': WHY['R022'], 'R024': WHY['R022'], 'R025': WHY['R022'], 'R048': WHY['R047'], 'R049': WHY['R047'], 'R175': WHY['R174']})
pc = lambda x: f'{100 * x:.0f}%'
def why(r, t):
    i = r['id']; m = M.get(i, {})
    if i in UP: return 'State raised on this list: see the reading named in profile.json (words our key does not give letter for letter stay in brackets).'
    if i in WHY: return WHY[i]
    if r['type'].startswith('New'): return 'Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.'
    h, c = m.get('his_share'), m.get('conf_share'); st = m.get('state') or 'as it is'
    if h is None or c is None: return 'Not measured. State kept.'
    s = f'{pc(h)} of his words stand without brackets; our key on our transcription gives {pc(c)} letter for letter. '
    if t == 'colonias1916': return s + 'The other words rest on values our table marks uncertain, most of them seen once. State kept.'
    if (ROOT / f'targets/{t}/words.tsv').exists() and c >= .6: return s + 'This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.'
    if h < .6: return s + f'Under the 60% of sure words that "read in part" needs. State kept ({st}).' if st != 'read in part' else s + 'State kept (read in part).'
    if c < .6: return s + f'The rest depends on corrections or values we do not have from our own copy. State kept ({st}).'
    return s + f'State kept ({st}).'
def flat(s): return ' '.join(s.split())
if __name__ == '__main__':
    by = collections.OrderedDict(); out = {}
    for r in R:
        if r['type'][:3] not in ('Mar', 'New') or 'Kod St' in r['key'] or 'Slater' in r['key'] or set(r['targets']) & {'kodst1920', 'kodst1920b'}: continue
        t = HOME.get(r['id']) or (r['targets'][0] if r['targets'] else None)
        if t: by.setdefault(t, []).append(r)
    HEAD = '## Readings on ww1ciphers.com, from George Lasry\'s requests of 31 December 2026'
    for t, rs in by.items():
        f = f'targets/{t}/ww1ciphers_lasry.md'; mark = f'<!-- requests of {TODAY} -->'
        old = rd(f) if (ROOT / f).exists() else f'# George Lasry\'s readings on the WWI Cipher Repository: {t}\n'
        if mark in old: continue
        o = [mark, '', '# From his requests of 31 December 2026', '', f'Copied at George Lasry\'s request from {LIST}. Each record below is as ww1ciphers.com publishes it; the',
             'reading is by the person named in its credit line, and the page there is the authority. Counts are his.', '']
        for r in rs: o += [re.sub(r'^#### ww1ciphers\.com record ', '## ', r['record'].strip(), count=1), '']
        wr(f, old.rstrip('\n') + '\n\n' + '\n'.join(o).rstrip() + '\n')
        p = load(t); L = [r for r in rs if 'Lasry' in r['credit'] and 'confirmed by George Lasry' not in r['credit']]
        lab = lambda ys: '; '.join(f"{y['title'].split(',  ')[0]} ({W}{y['ww1'][0]}): \"{flat(re.sub(r'\]\([^)]*\)', ']', y['credit'])).rstrip('.')}\"" for y in ys)
        if L: credit(p, {'who': 'lasry', 'role': 'solution', 'date': '2026-12', 'covers': 'ww1ciphers readings, requests of 31 Dec 2026', 'source': W + L[0]['ww1'][0],
                         'note': f'First or fuller readings on the WWI Cipher Repository of {len(L)} message(s): {lab(L)}. Copied into ww1ciphers_lasry.md; our counts are not raised by them unless a document says so.'})
        ids = {r['id'] for r in rs}
        extra = {'R254': ('dudout', 'solution', 'Joostens to Jadot, 29 May 1900 (image 531)'), 'R364': ('montalvo', 'solution', 'telegram of 9 February 1917 to Major Fernández'),
                 'R363': ('montalvo', 'solution', 'Luque, Ojinaga, 5 February telegram (PDF pp. 87 and 89)'), 'R424': ('oranchak', 'solution', 'Kopp to Chicherin, 4 July 1921 (m/2628)'),
                 'R227': ('prizmic', 'prior solution', 'DLI.40.7810, preliminary reading'), 'R228': ('dudout', 'solution', 'Elisa to González Garza, 20 May 1911: the shift, 12 Nov 2026')}
        for r in rs:
            if r['id'] in extra:
                w, role, cov = extra[r['id']]; credit(p, {'who': w, 'role': role, 'date': '2026-12', 'covers': cov, 'source': W + r['ww1'][0], 'note': flat(re.sub(r'\]\([^)]*\)', ']', r['credit']))})
        if 'R022' in ids: credit(p, {'who': 'lasry', 'role': 'identification', 'date': '2026-12-29', 'covers': 'code book', 'source': W + rs[0]['ww1'][0], 'note': 'Identified the four-letter groups as the German naval FVB (Funkspruchverkehrsbuch) under a letter substitution.'})
        if t == 'manuel1910':
            c = p['outcome']['credits']; i = next(i for i, x in enumerate(c) if x['who'] == 'lccompany' and x['role'] == 'solution'); c[i]['role'] = 'historical research'
            credit(p, {'who': 'joaocpst-code', 'role': 'solution', 'date': '2026-12-23', 'covers': 'm0021 and m0015, partial decoding', 'source': 'issue #3316', 'note': 'Partial decoding with his table of code values; further groups read by George Lasry.'})
        step(p, f'{LIST}: {len(rs)} record(s) of this target copied into ww1ciphers_lasry.md with their credit lines and measured against our own decryption where we have one.'); save(t, p)
        body = [f'His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.', '']
        for r in rs:
            w = why(r, t); out[r['id']] = dict(target=t, why=w)
            body.append(f"- [{r['title']}]({W}{r['ww1'][0]}) (his count: {r['read'].split(' (the reading')[0] or 'none given'}). {w}")
        notes(t, HEAD, '\n'.join(body))
    (HERE / 'copied.json').write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n'); print(len(by), len(out))
