# nara_242d: NARA RG 242, T1022 rolls 1700-2699 and the unfetched rolls of 1034-1699

22 December 2026, lane nara_242d (Claude Opus 5.6 swarm). Same route and fetcher as nara_242c: page OCR from
catalog.archives.gov (`/proxy/extractedText/<naId>`), one request every 5 s in all hosts' lanes (shared lock), stop
at the first 403/429; OCR first, then each hit viewed with its neighbours (OCR, and the image where noted) and a clear
text looked for. No request to ww1ciphers.com. Downloads were kept in the session scratchpad, images only for the
frames viewed.

## What the rolls hold

- **Rolls 1700-2699 are not 1914-1919 material.** They are Seekriegsleitung, Gruppe West/Nord/Süd, Admiral Ostland,
  attaché and Fleet Command files of 1935-1945 (plus some 1936-38 prewar files). Year counts per roll (1914-19 vs
  1939-45 in the OCR) found no roll where 1914-19 dominates except prewar files whose 1914-19 dates are references
  (rolls 1849, 1890-1903, 2032-2036, 2090, 2100, 2270-2291 are 1930s files; none is a WWI file).
- **Rolls 1034-1699 are the WWI Admiralstab files** (1914-1918), with some 19th-century Admiralität files (e.g.
  1362, 1873-74) and Reichsmarineamt budget files (1536-1565). All rolls with catalogue OCR were read: those not
  fetched by nara_242/nara_242b were fetched here. Six rolls in 1034-2699 have no OCR in the catalogue and were not
  read: 1491, 1999, 2176, 2196, 2197, 2380.
- Hits in 1034-1699 were mostly code groups mixed with clear words in decoded copies or drafts (e.g. 1240, 1390
  f. 462, 1453 f. 221, 1476 ff. 280-283, 1611 f. 77: Sonderverband, Oct 1917), intercepted English F.T. quoted in
  clear in the Admiralstab bulletins (1654), signal logs of Coronel (1472 ff. 210-211: 'Telegramm ist nicht zu
  entziffern', no groups given) and statistics tables. None of these was entered: the codes are the German naval
  code books, the groups stand in otherwise clear text, and most were read in OCR only.
- The WWII files carry many keyed teleprints (Schlüssel M Offizier/Stab four-letter groups, five-letter W-Nachrichten,
  Army-key slips), but the sampled ones have their clear text or decipherment strip filed with them. They are in
  `held.json` as families, sampled; not every sheet was checked.

## Records (ready.json)

1. `stnazaire_ml_1942`: two British naval messages in four-letter groups (23 and 63 groups) captured with a motor
   launch's papers in the St Nazaire raid, roll 1782 ff. 579-580; both images viewed; no German decipherment in the
   file (ff. 540-620 read).
2. `gbms_1940`: British merchant-ship traffic in four-letter groups: the GBMS broadcast of 24 Feb 1940 (roll 1817
   f. 65, image viewed; f. 64: B-Dienst says the system is known but not solved) and a ship-to-Admiralty message of
   11 June 1941 copied by the Italian steamer Ida (roll 2391 ff. 80, 811; OCR only). Same table not established.
3. `engl_ft_bda_1918`: 'Englischer F.T. Auszug' of 27 Apr 1918, 14 four-letter groups (GZUD PNOR ... TMIQ), roll
   1298 f. 867 (Befehlshaber der Aufklärungsschiffe); no German decipherment beside it. 1914-1919 procedure of the
   brief followed (stored lists, domain-limited web search); the site's deciphered lists were not consulted.
4. `admiralitaet_spain_1874`: figure telegram of Stosch (Kaiserliche Admiralität) to the captain of SMS Friedrich
   Carl at Malaga, certified copy of 15 Jan 1874, about 190 figures, roll 1362 f. 122 (image viewed). No decipherment
   found in ff. 110-130 (OCR; handwritten pages read poorly). The same file has a telegram of the same period with
   its decipherment in hand (f. 60, 8 Nov 1873, 34 four-figure groups; held), which can serve as a crib.

`attach.json` is empty: nothing of the systems staged in nara_242/ready.json was found in these rolls.

## Held (held.json)

Clear text on the same or a neighbouring frame: Robinson to Skl 30 Dec 1940 (1799), Gruppe Süd 25 Mar 1944 (1766),
Germania 15 Nov 1940 (1880), Japanese submarine 4 Aug 1942 (1801), AMTS to Sofia 18 May 1944 (1905), Helene
blind broadcasts Dec 1939 (2080), MNKA 7778 Feb 1944 (2096), the Lech compromise of 13 July 1942 (2111, clear only
in part), W-Nachrichten 1939-40 (2118), Wartenfels 1942 (2125), Gruppe Nord KTB teleprints (2170-2199), Kanalinseln
1942 (2277), HSU 55 1941 (2471), Gruppe West to AOK 7 1940 (2432-2446), naval attaché Rome 1937-38 (2583),
Admiral Ostland 1943-44 (2626, 2648), Cattaro telegram Feb 1918 (1076), five-figure stretches in Black Sea
reports of June 1918 (1241), Malaga consul to Stosch 8 Nov 1873 (1362 f. 60, deciphered above the groups),
Mittelmeerdivision telegram of Aug 1918 'nicht zu entziffern' at the Fleet, clear on f. 234 (1387).

### Note for the second reader of nara_242c

Roll 1880 f. 453 (OKW to the naval attaché Lisbon, 15 Nov 1940) carries the same groups as nara_242c message
`nara242c-034` (roll 4090, record `germania_fahrbefehl_194111`). That message is therefore of November **1940**, not
1941, and its clear text is on roll 1880: f. 458 (OKW 2718 of 10 Nov 1940, Ziffer 4) and f. 457 (Skl, 14 Nov 1940,
'Verschlüsselter F.T. an Tankschiff Germania'). nara_242c was not edited from this lane.

## Seen and not entered

- Roll 2178 f. 485 (26 Sep 1940) and roll 2195 f. 593 (MKSS 059 of 9 May, 'Offizier Fritz'): keyed sheets, no clear
  found in the neighbours' OCR; not entered (Schlüssel M Offizier traffic; images not viewed).
- Roll 2368 f. 393 (annex to KTB 'Domino', 25 Jan 1943): about 20 five-letter groups 'nicht auszumachen', sender not
  identified; OCR only; not entered.
- Roll 1075 f. 1109 (16 Oct 1918): a Tripoli telegram 'weder hier noch in Konstantinopel zu entziffern', but only its
  first and last three groups are quoted; too short.
- Roll 2111 f. 283 and other Funktagebuch extracts: call-up traffic, with the messages cut ('usw.').
- Roll 1433 ff. 707-709 (Tripoli, Aug 1918) and roll 1390 f. 462 (Sevastopol, 21 June 1918): telegrams with code
  groups inside clear text; OCR only; not entered.
- Roll 1473 f. 613 (1917): British convoy call signs (bshe, ceed ...), a list, not a message.

## Not checked

Not checked: the keyed WWII teleprint families were sampled, not checked sheet by sheet. Not checked: the
handwritten pages of roll 1362 (ff. 110-130) were read in OCR only, so a decipherment of the January 1874 telegram
there may have been missed. Not checked: the six rolls without catalogue OCR listed above.

## Second reader, 22 Dec 2026

Every frame of the four records was viewed (roll 1782 ff. 579-580; roll 1817 f. 65; roll 2391 f. 80; roll 1298 f. 867;
roll 1362 ff. 116-126 and 60-61). Searches were rerun: pairs_d.py over all adjacent group pairs and a digit-run search
(catalogue, leads, DECODE dumps, every research JSON outside this lane), wbh_d/lookup.py, known.py, a grep of
ww1.json, and web searches (one limited to ww1ciphers.com). None found a hit. Results are in `verified.json`.

- **A reading found by this hunt, 1874:** `admiralitaet_spain_1874` is moved to `held.json`. The captain's report of
  14 Jan 1874 (roll 1362 f. 118, copy f. 120) deciphers the telegram of 12 Jan from code number 6856 to the end: the
  ship is to join the squadron at Gibraltar and prepare for a practice cruise of some weeks, with written orders to come
  on the 20th by the Southampton post. The first 20 figures could not be read on board. The Nov 1873 telegram (f. 60)
  shares no code group with them, so it does not read them. One web look for prior publication found nothing.
- `gbms_1940` is split. The GBMS broadcast of Feb 1940 stays. The ship-to-Admiralty message of June 1941 (roll 2391
  f. 80, now viewed) is the new record `balingkar_admiralty_1941`: the direction, year and form differ, and no common
  table is shown. No printed or captured British table that reads them is on these rolls. The Chariot orders on roll
  1782 (f. 742) name SYKO cards and the Small Ships Signal Code for the motor launches, but neither is filmed.
- One correction in St Nazaire: group 39 of nara242d-002 reads RNLU.
- The 1918 record follows the BRIEF. The site's deciphered lists were not consulted.
- Germania (roll 1880 f. 453): confirmed group by group against nara_242c message 034, which is moved to nara_242c's
  `held.json`.
