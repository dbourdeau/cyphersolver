"""Builds key.tsv, transcription.txt, word_table.tsv, the decryptions and verification/check.txt from the data below."""
import collections, itertools, pathlib, random, re
T = pathlib.Path(__file__).resolve().parent.parent
MSG = {
 '526': ('f. 305, 13 May 1917, to the naval attache Sofia and the liaison officer, II Bulgarian Army',
   '59942 55670 59810 55818 54908 56671 59808 59815 54908 56671 59809 56456 55513'),
 '543': ('f. 292, received 15 May 1917, German General Staff officer with the II Bulgarian Army, no. 1126 (typed, mixed with clear)',
   '[erbitte ueberweisung kartenplans auf dem] 56671 59808 58343 59809 53471 55820 53670 56456 59334'),
 '553': ('f. 288, [16-18 May 1917], to the German General Staff officer, II Bulgarian Army',
   '56542 55847 56671 59808 53123 59811 58442'),
 '559': ('f. 287, 18 May 1917, to the naval attache Sofia, in answer to T. 1756',
   '55963 53804 52145 57655 58216 58712 56317 59451 53478 55289 5555 58793 55855 55986 59191 5555'),
 '560': ('f. 285, 19 May 1917, to the naval attache Sofia, in answer to T. 1765',
   '54403 57622 56542 54983 58442'),
 '565': ('f. 300, 16 May 1917, to the naval attache Sofia and the liaison officer, II Bulgarian Army',
   '52189 55819 55560 56543 5555 56603 52787 55963 52885 59429 52880 5555 58703 54197'),
 '572': ('f. 278, 20 May 1917, to the naval attache Sofia and the liaison officer, II Bulgarian Army',
   '54596 55111 58509 55431 55442 53478 55289 53598 55754 55897 52903 55186 58627 55912 56360 53172 52430 58897 '
   '54915 53441 58361 58774 58151 54908 52133 53172 58140 53965 57583 57648 58982 57182 52879 58442 5555'),
 'T1859': ('f. 269, 25 May 1917, from the naval attache Sofia (typed, mixed with clear)',
   '[sonderkommando 2951 g telegraphiert: meldung ueber] 52505 55513 55818 56671 59263 [hier nicht eingegangen punkt bitte '
   'meldung hierueber punkt wo sind die gemaesz telegramm 383 vom 13. roem 4. angeforderten] 59840 55818 52505 56456 55513 '
   '[worden fragezeichen = arnim]'),
 '595': ('f. 270, [25 May 1917], to the naval attache Sofia, in answer to T. 1859 (mixed with clear)',
   '54908 56671 59810 55281 56189 59263 55281 59944 55670 59802 55281 59945 59801 58149 55281 54880 59810 55818 56456 55560 5555 '
   '[Die gemaess Telegr. 383 vom 13. IV. angeforderten] 55818 55560 54880 59820 54908 56671 59808 58343 59809 5555 '
   '[(Gleichlautend an S. K. Tuerkei.) Kommando befindet sich auf Transport.]'),
}
S, P, H = 'sure', 'probable', 'proposed'
DIARY = 'diary f. 216 for no. 526'
KEY = {
 '52505': ('aus', S, 'T. 1859 with the file index, f. 268: "Wo sind nachbestellte 40 Minen ausgelegt?"'),
 '54908': ('im', S, DIARY), '55513': ('legen', S, DIARY + '; T. 1859 with the file index'),
 '55670': ('Mai', S, 'diary f. 215-217: mines laid on 12, 14 and 15 May'),
 '55818': ('Minen', S, DIARY + '; T. 1859 with the file index'),
 '56456': ('(past participle of the next verb)', S, 'aus + 56456 + legen = ausgelegt, T. 1859 with the file index'),
 '56671': ('Quadrat', S, DIARY),
 '54983': ('ist', S, 'file index f. 267 for no. 560: "Sperrplan ist unterwegs"'),
 '56542': ('Plan', S, 'file index f. 267 for no. 560'), '57622': ('Sperr', S, 'file index f. 267 for no. 560'),
 '58442': ('unterwegs', S, 'file index f. 267 for no. 560'),
 '5555': ('.', S, 'ends sentences'),
 '59942': ('12.', S, 'diary f. 215: square VIII mined in the evening of 12 May'),
 '59944': ('14.', S, 'diary f. 216: two runs of ten mines in square X on 14 May'),
 '59945': ('15.', S, 'diary f. 217: a third run of ten in square X on 15 May'),
 '58343': ('und', P, 'Quadrat 8 _ 9 in nos. 543 and 595'),
 '53123': ('bis', P, 'Quadrat 8 _ 11 in no. 553; alphabetical place'),
 '55847': ('mit', P, 'Plan _ Quadrat in no. 553; alphabetical place'),
 '54880': ('je', P, 'je 10 Minen, je 20 in no. 595; alphabetical place if I and J are one letter'),
 '55281': (',', P, 'the word Komma: four times between the parts of no. 595; alphabetical place'),
 '56189': ('nicht', H, 'no. 595 only, before 59263; alphabetical place; the sense is odd, since X and 10 are the same square'),
 '59263': ('X or zehn', P, 'T. 1859 asks about square _ and no. 595 answers with square 10; both words fit the alphabet'),
 '55560': ('liegen', P, 'no. 595, "die angeforderten Minen _ je 20 im Quadrat 8 und 9"; no. 565; alphabetical place'),
 '56543': ('planmaessig', P, 'no. 565, for which the diary f. 217 has "gemaess Plan"; next entry to Plan'),
 '52189': ('alle', P, 'no. 565, before Minen; alphabetical place'),
 '55819': ('Minen (plural or a compound)', P, 'next entry to Minen'),
 '53471': ('der', P, 'no. 543; alphabetical place'), '53670': ('ein', P, 'no. 543, with 59334: eingezeichnet; alphabetical place'),
 '59334': ('zeichnen', P, 'no. 543, after ein + participle; alphabetical place'),
 '55820': ('Minen- (a compound, perhaps Minensperre)', P, 'no. 543; two entries after Minen'),
 '55963': ('Motorboot', P, 'no. 559, answering a question about a motor boat; no. 565 of the days when boat 6 was for sale; alphabetical place; George Lasry reads nach for this group (issue #5283, from the clear copy), which the alphabet also allows (55912 Motor, 55986 naechster): not settled'),
 '58149': ('Treffen', H, 'no. 595; the diary f. 217 calls the ten mines of 15 May "III. Treffenteil"; alphabetical place'),
 '53478': ('des', H, 'no. 559; file index: "Weiterverwendung des Kommandos"'),
 '55289': ('Kommando', H, 'no. 559; file index: "Weiterverwendung des Kommandos"'),
 '58216': ('ueber', H, 'no. 559'), '58712': ('Verwendung', H, 'no. 559; file index'), '56317': ('oder', H, 'no. 559'),
 '59451': ('Zurueckziehung', H, 'no. 559'), '58793': ('voraussichtlich', H, 'no. 559'), '55855': ('Mitte', H, 'no. 559'),
 '55986': ('naechster', H, 'no. 559'), '59191': ('Woche', H, 'no. 559'),
 '55111': ('Kavalla', H, 'no. 572; file index: "Beschiessung Kavallas"'),
 '54915': ('in', H, 'no. 572; alphabetical place between im and ist'),
 '54596': ('Hafen', H, 'no. 572; George Lasry, issue #5283 (30 Dec 2026), from the clear copy of the Admiralty Staff (NARA RG 242, T1022, roll 765, frame 464); not checked by us; the alphabet allows it (between des and je)'),
 '55186': ('kein', H, 'no. 572, with 58627: kein Verlust; George Lasry, issue #5283 (30 Dec 2026), from the clear copy of the Admiralty Staff (NARA RG 242, T1022, roll 765, frame 464); not checked by us; the alphabet allows it (between Kavalla and Kommando)'),
 '58627': ('Verlust', H, 'no. 572, with 55186: kein Verlust; George Lasry, issue #5283 (30 Dec 2026), from the clear copy of the Admiralty Staff (NARA RG 242, T1022, roll 765, frame 464); not checked by us; the alphabet allows it (between unterwegs and Verwendung)'),
 '55912': ('Motor', H, 'no. 572; George Lasry, issue #5283 (30 Dec 2026), from the clear copy of the Admiralty Staff (NARA RG 242, T1022, roll 765, frame 464); not checked by us; the alphabet allows it (between Mitte and 55963)'),
 '53598': ('durch', H, 'no. 572; proposed by Tarruck Wheeler (issue #5283, diary of the Admiralty Staff, roll 459, frame 260, and alphabetical place); the reading of George Lasry agrees; not checked by us; the alphabet allows it (between der and ein)'),
 '55754': ('mehrere', H, 'no. 572; proposed by Tarruck Wheeler (issue #5283, diary of the Admiralty Staff, roll 459, frame 260, and alphabetical place); the reading of George Lasry agrees; not checked by us; the alphabet allows it (between Mai and Minen)'),
 '55897': ('Monitore', H, 'no. 572; proposed by Tarruck Wheeler (issue #5283, diary of the Admiralty Staff, roll 459, frame 260, and alphabetical place); the reading of George Lasry agrees; not checked by us; the alphabet allows it (between Mitte and Motor)'),
 '52903': ('beschossen', H, 'no. 572; proposed by Tarruck Wheeler (issue #5283, diary of the Admiralty Staff, roll 459, frame 260, and alphabetical place); the reading of George Lasry agrees; not checked by us; the alphabet allows it (between Bericht and bis)'),
 '52879': ('Bericht', H, 'no. 572; proposed by Tarruck Wheeler (issue #5283, diary of the Admiralty Staff, roll 459, frame 260, and alphabetical place); the reading of George Lasry agrees; not checked by us; the alphabet allows it (between aus and beschossen)'),
}
for n in range(0, 100):                      # numbers: 59800 + n
    g = str(59800 + n)
    how = {8: DIARY, 9: DIARY, 10: DIARY, 15: DIARY, 40: 'T. 1859 with the file index (40)',
           2: 'diary f. 216 (two runs on 14 May)', 1: 'diary f. 217 (one run on 15 May)'}.get(n)
    KEY[g] = (str(n), S if how else P, how or 'rule 59800 + n')
def groups(s): return re.findall(r'\b\d{4,5}\b', re.sub(r'\[.*?\]', '', s))
used = {g for _, s in MSG.values() for g in groups(s)}
def w(name, lines): (T / name).write_text('\n'.join(lines) + '\n', encoding='utf-8')
w('key.tsv', ['# sure = a clear of the time gives it; probable = context and alphabetical place; proposed = one context only, or weaker',
  'group\tvalue\tlevel\tevidence'] + ['\t'.join((g, *KEY[g])) for g in sorted(used & KEY.keys(), key=int)])
w('transcription.txt', ['# Code groups as written; [..] = words in clear in the original. NARA RG 242, T1022, roll 278.'] +
  [x for k, (h, s) in MSG.items() for x in ('', f'## {k}: {h}', s)])
tab, tot = ['piece\tn\tgroup\tvalue\tlevel'], {}
for k, (h, s) in MSG.items():
    out, c, n = [], collections.Counter(), 0
    for t in re.findall(r'\[.*?\]|\d{4,5}', s):
        if t[0] == '[': out.append(t); continue
        n += 1; v, l, _ = KEY.get(t, ('', 'open', ''))
        c[l] += 1; tab.append(f'{k}\t{n}\t{t}\t{v}\t{l}')
        out.append({S: v, P: v + '?', H: v + '??'}.get(l, f'<{t}>'))
    tot[k] = c
    w(f'texts/decryption_{k}.txt', [f'# {k}, group by group. ? probable, ?? proposed, <group> open, [..] clear in the original', ' '.join(out)])
w('word_table.tsv', tab)
rep = ['groups per message: total, sure, probable, proposed, open']
for k, c in list(tot.items()) + [('all', sum(tot.values(), collections.Counter()))]:
    rep.append('\t'.join([k, str(sum(c.values()))] + [str(c[x]) for x in (S, P, H, 'open')]))
W = {'aus': '52505', 'im': '54908', 'ist': '54983', 'legen': '55513', 'mai': '55670', 'minen': '55818', 'plan': '56542',
     'quadrat': '56671', 'sperr': '57622', 'unterwegs': '58442'}
def tau(v):
    p = [(a < b) - (a > b) for a, b in itertools.combinations(v, 2)]; return sum(p) / len(p)
v = [int(W[x]) for x in sorted(W)]; rng = random.Random(1917); hit = 0
for _ in range(20000):
    u = v[:]; rng.shuffle(u); hit += tau(u) >= tau(v)
rep += ['', f'alphabetical order of the {len(W)} words given by a clear of the time: tau = {tau(v):.2f}; '
        f'random orders reaching it: {hit} of 20000', 'words: ' + ', '.join(f'{x} {W[x]}' for x in sorted(W))]
w('verification/check.txt', rep); print('\n'.join(rep))
