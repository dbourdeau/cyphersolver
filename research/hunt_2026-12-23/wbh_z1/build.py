"""Writes the lane's json files. python build.py (worktree root)"""
import json,sys
sys.exit("json files corrected by the second reader on 23 Dec 2026; do not rebuild")
D='research/hunt_2026-12-23/wbh_z1/'; sys.path.insert(0,D)
from transcriptions import T
from zarnica import K,dec
P='https://web.archive.org/web/20200705000000id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_%s.pdf#page=%d'
L=lambda f,p:P%(f,p)
def dump(n,o): open(D+n,'w',encoding='utf8',newline='\n').write(json.dumps(o,ensure_ascii=False,indent=1)+'\n')
open(D+'zarnica_key.tsv','w',encoding='utf8',newline='\n').write('pair\tvalue\n'+''.join(f'{k}\t{v}\n' for k,v in sorted(K.items())))
NC='Not checked: no network in this lane.'
tests=("Tests of 23 Dec 2026 (swet_test.py, key_tests.py): digits flat (chi-square 9.2, 9 df), pair index of coincidence 0.98 against a maximum of 1.19 for the same digits shuffled, so no plain pair table fits (Kaspij, Karabin, Kwadrat, Trud, NATISK, ATH, ZARNICA are not excluded one by one, but as a class). "
 "The held six-figure additives 128732, 237821 and 015243, all phases, both signs, give at most 1.12 (shuffled 1.20). The SWET indicators give no order number followed by a fitting length, and none of the SWET bank orders lifts the pair index (best 1.19, shuffled 1.33; the same script finds the right order of SWET 411 and 305 at 1.85 and 1.81). "
 "Not tried: Rossia columnar orders, the Sixteenth Army code, any wider transposition search.")
ready=[{
 "counted":True,"language":"Russian expected","region":"Central Europe","period":"1901-1950","access":"image","seen":"image","needs_archive_scan":"no","scored":"vetted",
 "source":"Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), fonds I.301.8, Second Department of the Polish High Command, radio and cipher files.",
 "links":[{"label":"CAW-WBH I.301.8.649 part 4, PDF p. 98","href":L('649_4',98)},{"label":"CAW-WBH I.301.8.649 part 4, PDF p. 99","href":L('649_4',99)}],
 "title":"MLAWA cipher radiogram, Chicherin to Mostovenko in Prague, no. 966, 23 November 1921",
 "year":1921,"date":"23 November (sent 01:40), received 24 November at 06:20; the year is not on the strip and is taken from the BULBA dispatch above it, dated 10 November 1921",
 "correspondents":"Georgy Chicherin (signature tchitcherin), Moscow, to Pavel Mostovenko, Russian representative in Prague; received by Cpl Olczak",
 "place":"Moscow to Prague; Polish intercept station",
 "shelfmark":"CAW-WBH, NDWP Division II, I.301.8.649, part 4, PDF pp. 98 (last two strips)-99 (radiogram 2895, no. 165 MLAWA)",
 "folio_note":"Teleprinter strips on a leaf numbered 485-486, in the folder labelled Bulba (p. 95). Heading 'prg v msk - nr 2895 w 114 23/11 1.40 representant russe mostowenko prague - nr 165 mlawa'. 101 fields with the position markers 00025, 00050 and 00075; closes '6400- nr 966 tchitcherin - gr. 111'. No gloss, worked figures or translation on pp. 94-101.",
 "cls":"B","importance":3,"solvability":2,"difficulty":4,
 "status":"Open as far as checked. One message; no gloss or translation on the sheets around it.",
 "why":"Chicherin's cipher wire to the Soviet mission in Prague, under a code word that no other entry carries.",
 "score_note":"The code word is read mlawa on the strip at 1,900 px (the m is that of mostowenko and msk); a garbled slawa cannot be excluded. The markers every 25 fields are also used by BULBA (12067), SWET and other Soviet diplomatic wires of 1921, so they do not show a common key. No five-figure group is shared with BULBA 709 or 710.",
 "verify":"Look for other MLAWA wires (Moscow-Prague, autumn 1921) in NARA M316 rolls 046-048 and in I.301.8.660-663; compare with Mostovenko's wire in 12100.",
 "vetting":{"date":"2026-12-23","by":"Claude Opus 5.6 swarm, lane wbh_z1","verdict":"open",
  "seen":{"kind":"scan","where":L('649_4',98),"extent":"649/4 pp. 94-100 at 1,300-1,900 px; all groups transcribed (transcriptions.py, mlawa2895).","cipher":"Opens 18312 37742 20743 10902 10332 29281 33502 88823 01167 64378; closes 60822 59241 60932 42448 52310 6400."},
  "prior_art":{"decode":"The repository copy of the DECODE harvest (research/catalogue_harvest/decode/) was grepped for 301.8 and CAW: no record.","tomokiyo":NC,"lasry":"Not checked beyond the repository (no network).","edition":NC,"literature":NC},
  "key_check":tests,
  "duplicates":"No catalogue entry names MLAWA as a code word. The message is not in the lists of nara_other or wbh_a (first and last groups searched).",
  "searches":[{"query":"known.py \"MLAWA\"","result":"only the unrelated German file at Mlawa (sweep_2026-12-08_next500_mlawa)"},{"query":"known.py \"I.301.8.649\" \"Mostovenko\" \"1921-11-23\"","result":"no hit for the shelfmark or date; Mostovenko only in 12100 and in edition notes of the SWET entries"},{"query":"wbh_d/lookup.py on the first six and last five groups","result":"one single-group hit (60932 in 11192, a German wire), chance"}]}}]
dump('ready.json',ready)
att=[
 {"id":12067,"title":"BULBA: a second message (no. 74/s, radio 709) and three more receptions of Rakovsky's no. 46","shelfmark":"CAW-WBH I.301.8.649, part 4, PDF pp. 96-98, 100","link":L('649_4',96),
  "evidence":"(a) New message, p. 96: radio 709 w 51, 13/11 18.40, 'moskwa kocubinskomu bulba', opens 22193 62512 99181 65628 43083, closes 98347 67095 81000, no. 74/s; received 14 November 1921. Same code word, day and station as no. 46, and it shares the group 07948 with it; the link rests on the code word. (b) Rakovsky to Chicherin no. 46, radio 710, received three more times (pp. 96 foot-97, 98, 100): opens 52984 45782 13703 96823 08297 as in 12067. These give a fuller text than the US copy. SWET indicators and orders, the held additives and pair tables were tested on both without result."},
 {"id":12066,"title":"VOLGA: four more messages, February to October 1921","shelfmark":"CAW-WBH I.301.8.649, part 5, PDF pp. 82, 85-88","link":L('649_5',82),
  "evidence":"All headed Wolga: (a) p. 82, Riga to Narkomindel no. 069, 8 February 1921, signed Salna, 182 groups, opens 02452 93794 22631; (b) p. 85, Riga to Chicherin no. 0657, 1 February 1921, signed Bronsky, 102 groups, opens 96255 32181 71507; (c) pp. 86-87, Moscow to Brodowski in Berlin, 5 October (year inferred), 'Wolga 237 14', opens 72556 49814 43719, 84 groups, interrupted; (d) p. 88, 'wolga 13282 ... wolga 13282 10 augusta 1921', 116 groups, the framing of 12066 (indicator repeated at the end). The code word joins them; no group is shared. (c) differs statistically (digits 8 and 1 far too frequent, pair index 1.83 against 1.66 for the best shuffle) and may be another key or a poor reception. A Bureau form on p. 83 says a treatment of the Wolga cipher was sent from Berlin; the treatment is not in the file. SWET orders, the held additives and pair tables gave nothing."},
 {"id":11189,"title":"German wire no. 452 to the Auswärtiges Amt, Berlin, 17 August (1921)","shelfmark":"CAW-WBH I.301.8.649, part 5, PDF p. 89","link":L('649_5',89),
  "evidence":"Pencil copy, 'w 92 17/8 ausw. Berlin nr. 452', opens 84638 06642 82813 70431 30501, closes 14708 16726 7774 4986. Three of its first four groups agree, to a digit or two, with Hilger's no. 5497 of c. 23 August 1921 (04455 84638 06653 82813 72431) in the GER_MOSCOW list, which belongs to 11189. The closings differ, so it is another message or part in the same code, not proved the same wire. Year from that parallel."}]
dump('attach.json',att)
txt=' / '.join(dec(K)).replace('|',' ')
cribs=[{"catalogue_id":9582,"page":"I.301.8.649 part 6, PDF p. 63; key from I.301.8.655 part 5, PDF p. 23",
 "why":"The typed Russian text, marked 'Zarnica No 8', has the same addressees (Stalin, Rakovsky, Mantsev, Dzerzhinsky, Chicherin), code word and date of 3 May as Odesa dispatch 3101. The match is confirmed by the key: a pair table taken only from the Bureau's interlinear on Zarnica no. 9 (655/5 p. 23) reads 9582, and the result shares 269 four-letter strings with the text of p. 63, against at most 16 for 1,000 tables with the same values shuffled (zarnica.py).",
 "summary":"9582 is deciphered with the Bureau's key; its own reading exists on 649/6 p. 63 (read from existing decipherment). System: two-digit groups for Russian syllables and letters, 85 as word space, sent in fives; table in zarnica_key.tsv (values read by me from one sheet, a few conflicts between the hand and the typing). Text: when prisoners of war were received, divisional chief of staff Fiyalkovsky, also garrison commander, ordered the town commandant to apologise to the French command for shore-battery fire on the French warship «Ля Скарпия» (name as in the Russian); accounts say the ship fired first; on 3 May at 3 p.m. it entered port to a guard of honour and the French anthem; the sender asks whether such an order is within the garrison commander's powers.",
 "decipherment_output":txt,"link":L('649_6',63)}]
dump('cribs.json',cribs)
held=[{"title":"Bureau plaintexts of nine other ZARNICA messages, Nikolaev, Moscow and Kharkov Chekas, 14 May to 17 July 1920","shelfmark":"CAW-WBH I.301.8.649, part 6, PDF pp. 60-62, 64-65, 67-72","link":L('649_6',60),
 "reason":"Typed Russian readings, no ciphertext on these pages; the ciphertexts seen are in 655/5 pp. 15-24 (glossed). No. 10 Moscow to Nikolaev, 23 June (Fokin); no. 9 Nikolaev to Ksenofontov, 29 May, a captured agent on Wrangel and Petlyura; no. 7 Menzhinsky to Gailis, 24 June; no. 6 Burov to Menzhinsky, 24 June; no. 5 Yenukidze to all provincial committees, 7 June; no. 4 to Zalutsky in Kharkov, 28 June; pp. 70-72 to Dzerzhinsky, Mantsev and Berzin. No open catalogue entry other than 9582 names ZARNICA."},
 {"title":"Bureau plaintexts of seven RESPUBLIKA messages, Moscow to Tashkent, March-April 1920","shelfmark":"CAW-WBH I.301.8.649, part 6, PDF pp. 50-57","link":L('649_6',50),
 "reason":"Typed Russian readings nos. 12-18, no ciphertext: Krestinsky 18 March (no. 713) and 9 March to Eliava; Politburo (Lenin) 24 March to Eliava and Rudzutak; Bokiy to the Turkestan Commission no. 119; Rudnyansky 12 March; Mashitsky on the Young Bukharans; Chicherin no. 1054 of 11 April to Eliava on foreign policy in Turkestan. The open Tashkent entries of the catalogue are of November 1920 to February 1921, so no crib was found."},
 {"title":"NATISK no. 11, Nikolaev to Moscow, 20 July 1920, minefields of the Sukhoi Liman","shelfmark":"CAW-WBH I.301.8.649, part 6, PDF pp. 58-59","link":L('649_6',58),"reason":"Typed Russian reading, no ciphertext on the page; known system."}]
dump('held.json',held)
M=[("mlawa2895","MLAWA (ready)","649/4 pp. 98-99"),("bulba709","BULBA, 12067","649/4 p. 96"),("bulba710","BULBA, 12067 (more receptions of no. 46)","649/4 pp. 96-98, 100"),("volga069","VOLGA, 12066","649/5 p. 82"),("volga0657","VOLGA, 12066","649/5 p. 85"),("volga5oct","VOLGA, 12066","649/5 pp. 86-87"),("volga_aug","VOLGA, 12066","649/5 p. 88"),("ausw_berlin452","German code, 11189","649/5 p. 89")]
assert {m[0] for m in M}==set(T)
dump('messages.json',[{"key":k,"group":g,"where":"I.301.8."+w,"groups":len(T[k].split()),"text":T[k]} for k,g,w in M])
open(D+'README.md','w',encoding='utf8',newline='\n').write("""# wbh_z1: CAW-WBH I.301.8.649/2, /4, /5, /6, 650/2, 654/3, 661/1-4

All ten parts were paged whole on 24-page sheets, 1,159 pages, 23 Dec 2026; suspects at full size. No network.

| Part | Pages | Content |
|---|---|---|
| 649/2 | 1-130 | Typed Polish translations, Dnieper flotilla, Feb-May 1920 |
| 649/4 | 1-130 | Translations; **pp. 94-100 BULBA and MLAWA** |
| 649/5 | 1-130 | Translations; **pp. 80-89 VOLGA and a German wire**; pp. 90-116 Russian orders |
| 649/6 | 1-73 | Translations; **pp. 50-72 Russian plaintexts** (RESPUBLIKA, NATISK, ZARNICA) |
| 650/2 | 1-117 | NATISK traffic, July-Aug 1920, nearly all glossed; p. 23 is 12177 |
| 654/3 | 1-141 | Border-commission telegrams in clear, June-July 1922 |
| 661/1 | 1-140 | NATISK traffic, July 1920, glossed |
| 661/2 | 1-140 | pp. 1-43 the same; pp. 44-140 translations |
| 661/3, 661/4 | 1-70, 1-88 | Translations, XIV and XVI Armies |

650/2, 654/3 and 661/1-4 are not new: wbh_c and wbh_d had paged them.

## Results

- **9582 (ZARNICA) is deciphered.** The Bureau's reading is on 649/6 p. 63, and its key can be taken from the interlinear on 655/5 p. 23. `zarnica.py` applies that table, fitted to nothing in 9582, and tests it against p. 63. Key: `zarnica_key.tsv`. The share of words read was not measured.
- One new system, MLAWA (`ready.json`), one message.
- `attach.json`: one new BULBA message and three receptions (12067), four VOLGA messages (12066), one German wire (11189).
- `held.json`: Bureau plaintexts without ciphertext.

## Tests

`swet_test.py`: SWET indicators and bank orders on all eight texts, negative; the control finds the right order for SWET 411 and 305 but not for the short 207. `key_tests.py`: pair index, held six-figure additives, digit counts. `scan85.py`: ZARNICA's word space on the groups quoted in the I.301.8 entries, no second ZARNICA text. Only quoted groups were seen, not whole messages.

## Not done

- The translations in 649 and 661 carry sender, date and system but no call sign, so they could not be matched to open field radiograms (6955-7001) from the headings. Most were read at contact-sheet size only.
- Rossia columnar orders and the Sixteenth Army code were not run on MLAWA, BULBA or VOLGA.
- Links use the capture-address pattern of the neighbouring lanes. They were not opened.
- DECODE was searched in the repository copy only. Tomokiyo, the editions and the literature were not checked.
""")
