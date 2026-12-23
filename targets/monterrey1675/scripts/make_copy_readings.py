"""Write reading/<letter>_copy_reading.md for 11 Sep and 9 Oct 1675 from copy_lines.tsv: each cipher line carries the
contemporary copy's words placed by the key v4 alignment. Letters the copy lost in the binding are read only where the
key v3 decode of the same groups gives them (list FILLED); otherwise the word is a hole («word»[...]). Words the
cipher has and the copy leaves out are added from the key v3 decode (EXTRA). Run from the target folder: python3 -I scripts/make_copy_readings.py reading"""
import csv, re, sys
FILLED = {  # copy word -> (reading, what the key v3 decode of the aligned groups gives)
    'l[e]': ('le', 'le'), '[del]': ('del', 'de l'), 'conoz[co]': ('conozco', 'co no (19) co: the last group co gives the lost letters'),
    'q[ue]': ('que', 'que'), 'to[dos]': ('todos', 'to do s'), 'ac]cidente': ('accidente', 'a c ci de n (te)'),
    'disposicio[n]': ('disposicion', 'di s po si ci on'), 'otr[o]': ('otro', 'o t / ro'), 'aqu[ella]': ('aquella', 'quel / la'),
    '[que]': ('que', 'que'), 'nuest[ras]': ('nuestras', 'nu es t ra s'), 'l[o]': ('lo', 'lo'), 'me[...]': ('menos', 'me no s'),
    'reduc[...].': ('reducto.', 're du to'), 'fuer[a]': ('fuera', 'uefu e ra'),
}
HOLES = {'logra[...]': 'ending lost in the binding of the copy; the cipher group after "lo g ra" is lost at the gutter',
         'monstru[...]': 'ending lost in the copy; key v3 gives "mo n s t (54) o si" + a group lost at the gutter',
         'intempestiu[o': 'last letter lost in the copy; the cipher group is lost at the gutter',
         'alboroto': 'the two readers of the copy differ (alboroto, alboroço; witnesses/README.md); key v3 gives "al uo ro" and code zo, not in key v3'}
EXTRA = {('0911', '128L6'): ('los animos', 'los animos en obseruar')}
rows = list(csv.reader(open('reading/copy_lines.tsv'), delimiter='\t'))[1:]
for let, title in (('0911', 'Monterrey to Villahermosa, Madrid, 11 September 1675 (Mss/2410 ff. 127r-128r)'),
                   ('1009', 'Monterrey to Villahermosa, Madrid, 9 October 1675 (Mss/2410 ff. 233r-234r)')):
    L = [f'# {let}: {title}: the cipher passages read from the contemporary copy', '',
         'Reading for the count, 20 Dec 2026, by an AI agent (Claude Opus 5.5). The words are those of the contemporary clear copy '
         '(11 Sep: Mss/2408 ff. 115r-116r, docket "Lo decifrado", the Duke\'s secretariat; 9 Oct: Mss/2410 ff. 221r-222r, unnamed '
         'copyist), as transcribed in `witnesses/`, placed on the lines of the signed cipher letter by the key v4 alignment '
         '(`scripts/copy_lines.py`). This is a reading from a decipherment of the time, not an independent solution. Letters the copy '
         'lost in the binding count only where key v3 (frozen 6 Dec 2026, never trained on the copies) gives them for the same groups; '
         'otherwise the word is a hole. Words the cipher has and the copy omits are read from key v3 (11 Sep 128L6 "en obseruar", which the copy leaves out). The copy\'s ç is written c and ò o here. Count: `scripts/count_reading.py`.', '',
         'Words completed from key v3: ' + '; '.join(f'{k} = {v[0]} ({v[1]})' for k, v in FILLED.items() if any(k in r[2].split() for r in rows if r[0] == let)) + '.', '']
    for r in rows:
        if r[0] != let: continue
        ws = []
        for w in r[2].split():
            if w in HOLES: ws.append(f'«{w.replace("[", "(").replace("]", ")")}»[hole: {HOLES[w]}]')
            elif w in FILLED: ws.append(FILLED[w][0])
            else: ws.append(w)
        line = ' '.join(ws).replace('ç', 'c').replace('ò', 'o')
        if (let, r[1]) in EXTRA:
            a, b = EXTRA[(let, r[1])]; line = line.replace(a, b)
        lid = re.match(r'(\d+[LR])(\d+)', r[1]); L.append(f'**{lid.group(1)} l{lid.group(2)}** {line}'); L.append('')
    open(f'{sys.argv[1]}/{let}_copy_reading.md', 'w').write('\n'.join(L))
print('ok')
