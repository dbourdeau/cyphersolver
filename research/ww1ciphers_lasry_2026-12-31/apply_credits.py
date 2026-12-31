"""Part A and E (R001-R014, R489): credit order and names. Dates checked on both sides; see README.md."""
import json
from common import *
H = '## Credit order (31 December 2026)'
def do(rid, t, cs, note, prior=None, before=None):
    p = load(t)
    for c in cs: credit(p, c, before)
    if prior: p['conditions']['prior_solution'].update(prior)
    step(p, f'{LIST}, {rid}: {note}'); save(t, p); notes(t, H, f'{note} (request {rid} in `research/ww1ciphers_lasry_2026-12-31/`)')
Z1 = 'https://zenodo.org/records/25675310'; Z2 = 'https://zenodo.org/records/25700850'
do('R001', 'dominguez1915', [dict(who='prizmic', role='prior solution', date='2026-12-27', source=Z1, note='Reading published on Zenodo (record created 27 December 2026, 03:56 UTC), before issue #5472 of 30 December; on ww1ciphers.com m/3477 since 28 December.'),
   dict(who='johansson', role='transcription', date='2026-12', source=W + '3477', note='Earlier transcription, as stated on ww1ciphers.com.')],
   f'Mark Vladimir Prizmic read this telegram first: his paper is on Zenodo since 27 December 2026 ({Z1}), three days before issue #5472. Tarruck Wheeler\'s work here is a second, independent solution. Vincent Johansson had transcribed the telegram earlier ({W}3477).',
   dict(exists='online', found='after reading', used=False, where=f'Mark Vladimir Prizmic, Zenodo record 25675310, 27 December 2026 ({Z1}); on ww1ciphers.com m/3477 since 28 December 2026.'), 'tarruckwheeler')
do('R002', 'gaxiola1921', [dict(who='lasry', role='prior solution', date='2026-12-28', covers='no. 382', source=W + '4558', note='Reading of no. 382 on ww1ciphers.com, 28 December 2026, 13:44 +0200, before commit cf4a1a4bb9 of 29 December.')],
   f'George Lasry read no. 382 first: his reading is on ww1ciphers.com since 28 December 2026 ({W}4558), a day before Andrew Beling\'s here.',
   dict(where=load('gaxiola1921')['conditions']['prior_solution']['where'].replace('No prior transcription or reading of Gaxiola no. 382 (UNM 5824 pp. 47–48) was found.', f'George Lasry read Gaxiola no. 382 (UNM 5824 pp. 47–48) on 28 December 2026 ({W}4558); it was not known when no. 382 was read here on 29 December.')), 'ajbeling')
do('R005', 'lutovinov1921no370', [dict(who='oranchak', role='prior solution', date='2026-12', source=W + '15616', note='Partial reading, December 2026, as credited on ww1ciphers.com.'), dict(who='lasry', role='prior solution', date='2026-12-29', source=W + '15616', note='Extended the reading with the Russian table of Craig Vander Galien and column order 015, 29 December 2026, 17:25 UTC, before issue #5206 (21:33 UTC).')],
   f'David Oranchak read part of this radiogram in December 2026 and George Lasry extended it on 29 December 2026, 17:25 UTC ({W}15616). Vincent Johansson\'s issue #5206 followed at 21:33 UTC the same day.',
   dict(exists='online', found='after reading', used=False, where=f'ww1ciphers.com m/15616: David Oranchak, partial, December 2026; extended by George Lasry, 29 December 2026.'), 'johansson')
do('R006', 'lutovinov1921no406', [dict(who='oranchak', role='prior solution', date='2026-12', source=W + '15615', note='Reading of December 2026, as credited on ww1ciphers.com.'), dict(who='lasry', role='prior solution', date='2026-12-29', source=W + '15615', note='Reading with the Russian table of Craig Vander Galien and column order 073a, 29 December 2026, 13:31 UTC, before issue #5205 (21:33 UTC); he counts 86 of 86 groups read.')],
   f'David Oranchak and George Lasry read this radiogram first ({W}15615; 29 December 2026, 13:31 UTC). Vincent Johansson\'s issue #5205 followed at 21:33 UTC the same day. George Lasry counts 86 of 86 groups read; our measure counts words that come out exactly as sent, 32 of 48, so the state here stays read in part.',
   dict(exists='online', found='after reading', used=False, where='ww1ciphers.com m/15615: David Oranchak and George Lasry, December 2026.'), 'johansson')
do('R007, R008', 'lygie1902', [dict(who='prizmic', role='prior solution', date='2026-12-27', source=Z2, note='Reading of the Lygie notices of Le Journal, 1902, on Zenodo (record created 28 December 2026, 00:05 UTC), before issue #5003 (29 December, 12:43 UTC); see ww1ciphers.com m/7118 and m/7122.')],
   f'Mark Vladimir Prizmic read the Lygie notices first: Zenodo, 27 December 2026 ({Z2}; {W}7118, {W}7122), before issue #5003 of 29 December. Bryce Adams\'s solution here is independent. The paper itself was not opened for this check; its date was.',
   dict(exists='online', found='after reading', used=False, where=f'Mark Vladimir Prizmic, Zenodo record 25700850, 27 December 2026 ({Z2}).'), 'bryceadams')
do('R009', 'moscow1920tchk', [dict(who='lasry', role='prior solution', date='2026-12-27', covers='sheet 1', source=W + '2433', note='Reading of sheet 1 (I.301.8.654/2 p. 51) on ww1ciphers.com, 27 December 2026, before issue #5398 of 30 December.')],
   f'George Lasry read sheet 1 first, on ww1ciphers.com, 27 December 2026 ({W}2433); Craig Vander Galien found it for this folder in issue #5398, 30 December.', None, 'johansson')
p = load('oddfellows1908')
for c in p['outcome']['credits']:
    if c['who'] == 'johansson': c.update(role='verification', date='2026-12-17', note=f'Independent later reading: ww1ciphers.com first published it on 17 December 2026, 15:15 UTC, after pull request #2591 (opened 11:03 UTC). Dates from George Lasry, 31 December 2026, who now credits William L. L. Williams V first ({W}10555).')
save('oddfellows1908', p)
do('R010', 'oddfellows1908', [], f'The order is now known: ww1ciphers.com published Vincent Johansson\'s reading on 17 December 2026, 15:15 UTC, four hours after pull request #2591 was opened (11:03 UTC). William L. L. Williams V was first, and the repository now says so ({W}10555). Vincent Johansson\'s is an independent later reading. This replaces "priority unknown" above and in PRIOR_ART.md.',
   dict(where=p['conditions']['prior_solution']['where'].split(' On 18 Dec 2026')[0] + f' A reading by Vincent Johansson was published there on 17 December 2026, 15:15 UTC, after this one ({W}10555).'))
C = json.loads(rd('contributors.json')); L = C['contributors']
for x in L:
    if x['id'] == 'joaocpst-code': x['name'] = 'João Costa'; x['aliases'] = ['joaocpst-code', 'Joao Costa']
if not any(x['id'] == 'prilep' for x in L):
    L.append(dict(id='prilep', name='Prilep', kind='person', url=W + '12177', note='Read the cables of Sidónio Pais, Berlin, 1915, with George Lasry on ww1ciphers.com, December 2026 (pais1915); named at George Lasry\'s request, 31 December 2026.'))
ind = len(re.match(r'\{\n( *)', rd('contributors.json'))[1]); wr('contributors.json', json.dumps(C, ensure_ascii=False, indent=ind) + '\n')
do('R011', 'pais1915', [dict(who='prilep', role='solution', date='2026-12', covers='ww1ciphers readings of catalogue 7440-7449', source=W + '12177', note='With George Lasry: the readings of the ten cables on ww1ciphers.com (catalogue 7440-7449).')],
   'The ww1ciphers.com readings of the ten cables, catalogue 7440 to 7449, are by Prilep and George Lasry together. Both are credited.')
do('R012', 'psriisg764_1910', [dict(who='dudout', role='solution', date='2026-12-28', covers='two partial keys; image 9 in part', source='https://github.com/dbourdeau/cyphersolver/pull/4793', note='Two partial keys and part of image 9, with Claude agents (PR #4793, 28 December 2026). The text of image 9 stays "decoded, not read".')],
   f'Brice Dudout is credited for the two partial keys and the partial reading of image 9 (PR #4793, 28 December 2026), as on ww1ciphers.com ({W}15759).')
do('R013', 'reyes1911', [dict(who='lasry', role='prior solution', date='2026-12-29', covers='t2', source=W + '255', note='Reading of the telegram of 12 January on ww1ciphers.com with Feng-Yi Wang\'s key, 29 December 2026, 02:04 UTC, before commit e2180fff2f (08:54 UTC).')],
   f'George Lasry read the telegram of 12 January first, on ww1ciphers.com, 29 December 2026, 02:04 UTC, with Feng-Yi Wang\'s key ({W}255); Andrew Beling\'s reading here followed at 08:54 UTC. George Lasry reads all 42 groups; the count here (26 of 31 words) keeps to figures that fit the key as written.', None, 'ajbeling')
do('R014', 'swet1921no448', [dict(who='bourdeau', role='prior solution', date='2026-12-22', source='https://github.com/dbourdeau/cyphersolver/commit/65e45eb546', note='First reading, in part, with the held column order 003r (research/hunt_2026-12-22/nara_other/held.json, frame 042-1260a).')],
   'Daniel Bourdeau read the message first in part, in the catalogue hunt of 22 December 2026 (commit 65e45eb546, frame 042-1260a). João Costa\'s fuller reading of 27 December follows.', None, 'joaocpst-code')
for t, a, b in (('evora1913', 'Solved by joaocpst-code (issue #3318)', 'Solved by João Costa (joaocpst-code, issue #3318)'),): sub(f'targets/{t}/NOTES.md', (a, b))
# pages: links and credit lines only
sub('docs/dominguez1915.html', ('  <dt>Credit</dt><dd>Tarruck Wheeler, with Claude (Anthropic) (<a href="https://github.com/dbourdeau/cyphersolver/issues/5472" rel="noopener">#5472</a>).</dd>',
  f'  <dt>Credit</dt><dd>First read by Mark Vladimir Prizmic (<a href="{Z1}" rel="noopener">Zenodo, 27 December 2026</a>; <a href="{W}3477" rel="noopener">WWI Cipher Repository</a>). The solution on this page is a second, independent one: Tarruck Wheeler, with Claude (Anthropic) (<a href="https://github.com/dbourdeau/cyphersolver/issues/5472" rel="noopener">#5472</a>).</dd>'),
  ('<li>Tarruck Wheeler, issue <a href=', f'<li>Mark Vladimir Prizmic, <a href="{Z1}" rel="noopener">Zenodo record 25675310</a>, 27 December 2026: the first reading. Not opened for this page.</li>\n<li>Tarruck Wheeler, issue <a href='))
sub('docs/gaxiola1921.html', ('For no. 382 no earlier reading is known.</dd>', f'No. 382: George Lasry read it first, on 28 December 2026 (<a href="{W}4558" rel="noopener">WWI Cipher Repository</a>).</dd>'))
sub('docs/oddfellows1908.html', ('Vincent Johansson published the same reading on the WWI Cipher Repository (December 2026); which was done first cannot be told from the dates.</dd>',
  f'Vincent Johansson published the same reading independently on the <a href="{W}10555" rel="noopener">WWI Cipher Repository</a> later the same day, 17 December 2026.</dd>'),
  ('Whether Johansson&rsquo;s work was done before that, or independently of it, cannot be told from the dates, so no priority is claimed; he is credited for his decryption.', 'George Lasry, who runs the repository, has since given the time of Johansson&rsquo;s entry: 17 December 2026, 15:15 UTC, four hours later. The repository now credits Williams first.'),
  ('it gives a month, not a day, and no earlier copy of the entry is archived.', 'it gave a month, not a day.'),
  ('(seen here 18 December 2026; order against this reading unknown)', '(published 17 December 2026, 15:15 UTC, after this reading)'))
sub('docs/reyes1911.html', ('Andrew Beling, with AI agents: the telegram of 12 January (<a href="https://github.com/dbourdeau/cyphersolver/pull/4975" rel="noopener">PR #4975</a>). Bernardo',
  f'The telegram of 12 January: George Lasry first, with that key (<a href="{W}255" rel="noopener">WWI Cipher Repository</a>, 29 December 2026), then Andrew Beling, with AI agents, on the same day (<a href="https://github.com/dbourdeau/cyphersolver/pull/4975" rel="noopener">PR #4975</a>). Bernardo'))
sub('docs/evora1913.html', ('rel="noopener">joaocpst-code</a>, with an AI model', 'rel="noopener">João Costa</a>, with an AI model'))
# ledger rows
s = rd('results.json')
for a, b in (('two-digit numbers for letters, the last figure fixed for a letter. Ask General Villaseñor', 'an independent second solution; Mark Vladimir Prizmic read it first (Zenodo 25675310, 27 Dec 2026). Two-digit numbers for letters, the last figure fixed for a letter. Ask General Villaseñor'),
             ("and by 18 Dec carried the same reading by Vincent Johansson (December 2026); which came first cannot be told.", "and carried the same reading by Vincent Johansson from 17 Dec 2026, 15:15 UTC, four hours after PR #2591."),
             ('The telegram of 12 January, added by Andrew Beling on 29 December 2026, explains', 'The telegram of 12 January, read first by George Lasry (ww1ciphers.com) and then by Andrew Beling, both on 29 December 2026, explains'),
             ('No. 382 has no earlier known reading; pencil', 'George Lasry read no. 382 first (ww1ciphers.com, 28 December 2026); pencil')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
wr('results.json', s)
f = 'targets/oddfellows1908/PRIOR_ART.md'; wr(f, rd(f).rstrip('\n') + f'\n\n**31 December 2026:** the order is settled. ww1ciphers.com published Vincent Johansson\'s reading on 17 December 2026, 15:15 UTC, after pull request #2591 was opened (11:03 UTC); George Lasry gave the time and now credits William L. L. Williams V first ({W}10555).\n')
