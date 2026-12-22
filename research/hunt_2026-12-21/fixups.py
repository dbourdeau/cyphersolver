"""Corrections found by the hunt: catalogue 11345, 568, 2023, 2475; leads 2489, 11379, 11380, 11382. Run once, before merge.py --write."""
import json, sys
sys.path.insert(0, 'docs')
import _check_catalogue as C
H = 'research/hunt_2026-12-21/'
cat, E = C.load(C.CAT, 'entries'); ld, L = C.load(C.LEADS, 'leads')
c = {e['id']: e for e in E}; l = {e['id']: e for e in L}
E.remove(c[11345])
md = open('CATALOGUE.md', encoding='utf8').read(); h = '## Read or resolved here, and removed\n\n'; assert md.count(h) == 1
md = md.replace(h, h + "- **11345 — José Yves Limantour (not Porfirio Díaz) to Bernardo Reyes, Mexico City, 7 December 1898 (CEHM-Carso, DLI.28.5406.1)**: "
 "not an unread cipher. Limantour's letter of 8 December 1898 (DLI.28.5409.1) says \"Anoche dirigí á Ud un mensaje cifrado que á la letra dice\" and gives "
 "the full text, because Reyes could not decipher the telegram; both scans opened 21 Dec 2026. Removed 21 Dec 2026. The pair gives a partial key for three other "
 "Limantour-Reyes telegrams (`research/hunt_2026-12-21/cehm/held.json`).\n")
open('CATALOGUE.md', 'w', encoding='utf8', newline='\n').write(md)
s = c[568]['shelfmark']; a = 'D 4 Nr. 7/6, 7/9, 7/12, 18/4, 23/4, 113/9'; assert a in s
c[568]['shelfmark'] = s.replace(a, 'E 8 B Nr. 7/6, 7/9, 7/12, 18/4, 23/4; D 4 Nr. 113/9')
c[568]['status'] += ' 21 Dec 2026: five shelfmarks corrected from D 4 to E 8 B against Arcinsys.'
c[2023]['verify'] += ' First check J. R. Dieterich, "Chiffrierte Briefe aus der Zeit des Regensburger Reichstags von 1641" (1891), not opened, for a printed reading.'
c[2475]['folio_note'] += ' Related scraps with short cipher passages (lead 2489, folded in 21 Dec 2026): ' + l[2489]['shelfmark'].replace('MNL OL, G 15, ', '') + '.'
def close(i, why): l[i].setdefault('vetting', {}).update(verdict='duplicate', closed=why, date='2026-12-21')
close(2489, 'Folded into catalogue 2475 (same French letters to Nathanael, 1708); folios added there.')
p = H + 'italy/ready.json'; r = json.load(open(p, encoding='utf8'))
t = next(e for e in r if 'Orsa' in e['title'] and 'Toledo' in e['title'])
t['title'] = "Giovanni Domenico dell'Orsa to Ottavio Farnese from the Spanish court: seven cipher letters, 1560-1561"
t['date'] = '1560 (one catalogued 24 January, one undated) to 3 May 1561'
t['shelfmark'] = 'Archivio di Stato di Napoli, Archivio Farnese (Archivio Farnesiano), 254.2, cc. 45-47, 142-143; 254.3, cc. 198-200; ' + t['shelfmark'].split('(Archivio Farnesiano), ')[1]
x = ' With leads 11379 (5 Nov 1560, 254.2, cc. 45-47), 11380 (catalogued 24 Jan 1560, Madrid, in a file of 1566-1569, 254.3, cc. 198-200) and 11382 (undated, 254.2, cc. 142-143).'
t['folio_note'] = t['folio_note'].replace('Four letters:', 'Seven letters. Four:') + x
t['vetting']['seen']['extent'] = t['folio_note']
json.dump(r, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
for i in (11379, 11380, 11382): close(i, "Folded into the hunt of 21 Dec 2026's entry for dell'Orsa's letters from the Spanish court.")
C.save(C.CAT, cat); C.save(C.LEADS, ld); print('done')
