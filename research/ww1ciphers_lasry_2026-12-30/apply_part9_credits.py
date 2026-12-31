"""Part 9 (and Part 4, swet1921no560): credit changes on SWET targets read here on 27-28 Dec 2026.
George Lasry's ww1ciphers commit times are as he states them (his site's history is not public);
our side (pull request and commit times) was checked with gh and git on 30 Dec 2026."""
from common import load, save, add_credit, add_step, append_notes, EMAIL

# target: (ww1 page, his commit + UTC time, our pull request + UTC creation time, what he read)
SINGLE = {
    'swet1921latin_apr26': ('https://www.ww1ciphers.com/m/9413', 'f17e5c9eb, 27 Dec 2026 09:30 UTC', 'pull request 4485, opened 27 Dec 2026 19:47 UTC', 'German reading of no. 291'),
    'swet1921no184': ('https://www.ww1ciphers.com/m/9460', 'f17e5c9eb, 27 Dec 2026 09:30 UTC', 'pull request 4484, opened 27 Dec 2026 19:47 UTC', 'reading of no. 184, fuller than the partial reading of 22 Dec'),
    'swet1921no315': ('https://www.ww1ciphers.com/m/9465', '545fb9430, 27 Dec 2026 10:16 UTC', 'pull request 4528, opened 27 Dec 2026 22:10 UTC', 'partial reading of no. 315 (his estimate: 97 of 173 groups)'),
    'swet1921no422': ('https://www.ww1ciphers.com/m/9546', 'f17e5c9eb, 27 Dec 2026 09:30 UTC', 'pull request 4492, opened 27 Dec 2026 20:19 UTC', 'reading of no. 422 (his estimate: 71 of 153 groups)'),
    'swet1921no725': ('https://www.ww1ciphers.com/m/9695', 'f17e5c9eb, 27 Dec 2026 09:30 UTC', 'pull request 4520, opened 27 Dec 2026 21:37 UTC', 'reading of no. 725'),
    'swet1921no400': ('https://www.ww1ciphers.com/m/9520', '32c07802e, 27 Dec 2026 12:23 UTC', 'pull request 4548, opened 27 Dec 2026 22:43 UTC', 'word-divided reading of the American copy of no. 400'),
}

for t, (url, his, ours, what) in SINGLE.items():
    p = load(t)
    add_credit(p, {'who': 'lasry', 'role': 'prior solution', 'date': '2026-12-27', 'source': url,
                   'note': f'{what[0].upper() + what[1:]} on the WWI Cipher Repository (ww1ciphers.com), site commit {his} as George Lasry gives it, before our {ours}. Not used in our reading. Credit added from {EMAIL}.'})
    ps = p['conditions']['prior_solution']
    ps['exists'] = 'partial' if t == 'swet1921no315' else 'online'
    if ps.get('found') in (None, 'not found', 'unknown'):
        ps['found'] = 'after reading'
    ps.setdefault('used', False)
    ps['where'] = (ps.get('where', '').rstrip('. ') + '. ' if ps.get('where') else '') + \
        f'George Lasry\'s {what} was on ww1ciphers.com ({url}) on 27 December 2026 (site commit {his}), before our {ours}; it was not used here.'
    p['outcome']['first_break'] = False
    for c in p['outcome']['credits']:
        if c['who'] == 'joaocpst-code' and 'first-ever decipherment' in c.get('note', ''):
            c['note'] = c['note'].replace('first-ever decipherment', 'decipherment on Cyphersolver (the first reading on this site; George Lasry\'s partial reading on ww1ciphers.com came earlier the same day)')
    mb = p['outcome'].get('method_basis', '')
    if mb.endswith('First reading of this message.'):
        p['outcome']['method_basis'] = mb.replace('First reading of this message.', 'First reading on this site; George Lasry\'s reading on ww1ciphers.com came earlier the same day.')
    add_step(p, f'Credit check after {EMAIL}: our {ours} confirmed with gh; his ww1ciphers reading ({his}) came first; credited as prior solution, first_break set to false.')
    save(t, p)
    append_notes(t, '## Earlier reading on ww1ciphers.com (credit, 30 December 2026)',
                 f'George Lasry\'s {what} was on the WWI Cipher Repository, {url}, on 27 December 2026 (site commit {his}, as he gives it), '
                 f'before our {ours}. It was not used here; he is credited as prior solution and this is not a first break. Source: {EMAIL}.')

# swet1921: nos. 198, 379, 0437, 208, 424 -- order now known
P = load('swet1921')
known = {
    'no. 198': ('da5b292cc, 27 Dec 2026 10:37 UTC', 'commit 820e9146c9, 28 Dec 2026 23:24 -0600'),
    'no. 379': ('f17e5c9eb, 27 Dec 2026 09:30 UTC', 'commit 820e9146c9, 28 Dec 2026 23:24 -0600'),
    'the repeat of 17 June 1921 (sheet 0437)': ('f17e5c9eb, 27 Dec 2026 09:30 UTC', 'commit 820e9146c9, 28 Dec 2026 23:24 -0600'),
    'no. 208': ('32c07802e, 27 Dec 2026 12:23 UTC', 'commit 820e9146c9, 28 Dec 2026 23:24 -0600'),
    'no. 424': ('f17e5c9eb, 27 Dec 2026 09:30 UTC', 'commit 94f3ce210e, 28 Dec 2026 01:09 -0600'),
}
for c in P['outcome']['credits']:
    if c['who'] == 'lasry' and c.get('covers') in known:
        his, ours = known[c['covers']]
        c['date'] = '2026-12-27'
        c['note'] = (f'Reading on ww1ciphers.com, first there in site commit {his} (as George Lasry gives it), before our reading ({ours}). '
                     f'Seen here on 28 December 2026 after our reading was finished, and not used. Order settled from {EMAIL}.')
ps = P['conditions']['prior_solution']
ps['where'] = ps['where'].replace('an earlier or simultaneous proposed partial reading', 'an earlier partial reading')
add_step(P, f'Credit check after {EMAIL}: our commits 94f3ce210e (no. 424, 28 Dec 01:09 -0600) and 820e9146c9 (nos. 198, 379, 208, 0437, 28 Dec 23:24 -0600) come after his ww1ciphers commits of 27 Dec; the "which came first is not known" notes replaced.')
save('swet1921', P)
append_notes('swet1921', '## Order of the ww1ciphers readings (30 December 2026)',
             'George Lasry\'s ww1ciphers readings of nos. 198, 379, 208, 424 and the 17 June repeat (sheet 0437) came first: his site commits are of '
             '27 December 2026 (da5b292cc, f17e5c9eb, 32c07802e, as he gives them); ours are 94f3ce210e (no. 424, 28 Dec) and 820e9146c9 (the others, 28 Dec). '
             'They were not used here. Source: ' + EMAIL + '.')

# Part 4: swet1921no560 -- David Oranchak listed 6629 read in part on 21 Dec
p = load('swet1921no560')
add_credit(p, {'who': 'oranchak', 'role': 'prior solution', 'date': '2026-12-21',
               'source': 'https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen',
               'note': 'His SWET table (section 12, updated 21 December 2026) lists catalogue 6629 as read in part, with order "pool 018", before this target was added (25 December 2026). Credit added from ' + EMAIL + '.'})
ps = p['conditions']['prior_solution']
if ps.get('exists') == 'no':
    ps.update({'exists': 'partial', 'found': 'after reading', 'used': False})
ps['where'] = (ps.get('where', '').rstrip('. ') + '. ' if ps.get('where') else '') + \
    'David Oranchak listed 6629 as read in part (order pool 018) on 21 December 2026.'
add_step(p, f'Credit check after {EMAIL}: David Oranchak\'s partial reading of 21 Dec 2026 credited as prior solution.')
save('swet1921no560', p)
print('done')
