"""Targets whose class changes with apply_raise.py, and huerta1920 document 5830-p2-obregon (R054)."""
from common import *
def cls(t, frac, src, status, **kw):
    p = load(t); o = p['outcome']; o['class'] = 'read in part'; o['fraction_read'] = frac; o['fraction_read_unit'] = 'words'; o['fraction_read_method'] = 'measured'; o['fraction_read_source'] = src; o.update(kw)
    if o.get('notes'): o['notes'] = re.sub(r'^(Decoded, not read: no reading_review\.|Key reconstruction only\.)', 'Until 31 December 2026: ' + r'\1', o['notes'])
    save(t, p); n = rd(f'targets/{t}/NOTES.md'); line = 'Status: in progress (' + status + ' The write-up on the site is still to be made.)'
    n = re.sub(r'^Status:[^\n]*$', lambda m: line + '\n\nUntil 31 December 2026: ' + m[0][7:].strip(), n, count=1, flags=re.M) if re.search(r'^Status:', n, re.M) else n.replace('\n', '\n\n' + line + '\n', 1)
    wr(f'targets/{t}/NOTES.md', n)
L = 'state changed on 31 December 2026 after a comparison with George Lasry\'s reading.'
cls('lozano1908', .889, '16 of 18 cipher words in the three telegrams read (t2 7 of 8, t3 4 of 4, t4 5 of 6), a word with any wrong number being a hole. t1 is decoded, not read (2 of 5) and not counted.',
    'read in part: three of the four telegrams read under the short-text floor, 16 of 18 cipher words; t1, 2 of 5, is decoded, not read. The held-out test of 22 December failed its own bar (3 of 6 words) and still stands as such; what changed the state is that the regular table gives plain sentences in three telegrams. ' + L[0].upper() + L[1:],
    method='key recovered from ciphertext-only', contribution=['transcription', 'key recovered'],
    method_basis='An annealing run on a table model printed "recibi orden de" in t2; the rest of a regular three-row table was worked out by hand from that phrase (Brice Dudout, with Claude agents, 22 December 2026). George Lasry read all four telegrams again with the same table. The held-out test on t4 failed its bar (3 of 6 words strictly, with 70 = r still missing).')
p = load('lozano1908')
for c in p['outcome']['credits']:
    if c['who'] == 'dudout': c.update(role='solution', note='Transcription, table and readings, with Claude agents, 22 December 2026. The held-out test failed its bar.')
save('lozano1908', p)
cls('camargo1908', .846, '33 of 39 cipher words: each letter from the key, with no wrong number (words with one wrong or missing number are holes).', 'read in part: 33 of 39 cipher words. The held-out test of 22 December missed its criterion. ' + L[0].upper() + L[1:])
p = load('camargo1908')
for c in p['outcome']['credits']:
    if c['who'] == 'dudout': c.update(role='solution', note='Transcription, key and reading, with Claude agents, December 2026; confirmed by George Lasry on ww1ciphers.com.')
save('camargo1908', p)
cls('lezhava1920no7796', .833, '20 of 24 words come out letter for letter in decryption.txt.', 'read in part: 20 of 24 words. ' + L[0].upper() + L[1:])
cls('srslips1907', .774, '294 of 380 words of the slips come out letter for letter in our decryption; a list of names, addresses and passwords, not prose.', 'read in part: 294 of 380 words of a list of names, addresses and passwords. ' + L[0].upper() + L[1:])
cls('sudan1913', .75, '18 of 24 cipher words come out letter for letter; the clerk\'s clear copy supplies the rest and is not counted.', 'read in part: 18 of 24 cipher words by the key alone; the clerk\'s clear copy gives the whole. ' + L[0].upper() + L[1:])
p = load('huerta1920')
for y in p['documents']:
    if y['id'] == '5830-p2-obregon': y['read'] = 'read'
save('huerta1920', p)
