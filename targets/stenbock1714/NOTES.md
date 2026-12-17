# Magnus Stenbock (prisoner in Copenhagen) to Princess Ulrika Eleonora, 1714: a Swedish chancery nomenclator with period interlinear decipherment (Riksarkivet K 255, A0073659)

Status: in progress (key rebuilt from the period interlinear decipherment by the contributor and replayed here; the key
is the code of Stenbock's petition to Charles XII of [1 May] 1714 in `targets/stenbock1713`; no word count yet, because
the period decipherment is not aligned with the groups)

Stockholm, Riksarkivet, Kungliga arkiv, *Skrivelser till Ulrika Eleonora d.y. i kvart*, SE/RA/710003/02/007/d/2/K 255
(IIIF `https://lbiiif.riksarkivet.se/arkis!A0073659/manifest`, 313 images), images 168-209: letters of Field Marshal
Magnus Stenbock, prisoner of the Danes in Copenhagen, to Princess Ulrika Eleonora ("Stormächtigste Allernådigste
Princesse", "Edert Kongl. Höghet"), 1714 (dated in the letters, e.g. "Copenhagen d. 8. Februarij 1714" on 181,
"17. aprilis 1714" on 192 left), written in numbers with clear words mixed in. A period hand has written the
decipherment between the lines over almost all of it. French enclosures on 178 right - 180 and 207 right - 209. No images
are published here; link the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026**, with the Zenodo deposit
10.5281/zenodo.24869566 (CC BY 4.0). The data files are in `research/kvant_zenodo_2026-12-05/stenbock1714/` (corpus D:
cipher groups with the period decipherment as two AI readers transcribed it, adjudicated; locked plan v3; `resultat.json`
with the key; `slutrader.json`, the audit of 42 final-line blocks; `kodfamilj.json`; SHA-256 list). His report (PDF)
was downloaded from Zenodo to read on 11 Dec 2026 and not kept; his solver scripts were not downloaded or run. The target
folder was made on 11 Dec 2026 from an own replay of his files.

## What the contributor reports (his figures)

- Key from the period decipherment by IBM Model 1 word anchors (129) and a two-layer monotone Viterbi EM over 99 training
  pairs (10,565 groups): 338 fixed values (140 letter and syllable codes under 200, 198 word and name codes).
- Gate A, page 178 left (26 segments between clear words, never in training): similarity 0.6896 against 20 shuffled keys
  (max 0.1675). Gate B, page 192 right (376 groups): 0.7132 against max 0.2484. Both above his 0.60 bar (plan locked 4 Dec
  2026). His own hand readings of 176 right, 203 left and right: 13 of 161 words exact (0.081), mean similarity 0.294.
- The 42 blocks of groups under a ruled line at page ends, without decipherment over them, are text running on, not
  withheld passages: 28 of 42 match the end of the same page's decipherment at similarity 0.55 or more, and the other 14
  turned out the same on inspection. The clerk deciphered the letters in full.
- `kodfamilj.json`: 0 codes in common with his Bender 1712 key and 1 with K1710, "another code".

## Own replay (11 Dec 2026, `replay/replay_stenbock1714.py`, output `replay/replay.out`)

- **His gate B reproduced.** His key on his transcription of 192 right against the period decipherment of that page:
  similarity 0.7119 (his 0.7132; the difference is in the normalisation), 20 shuffled keys at most 0.2675; 356 of the 376
  groups have a value.
- **Word fit.** Over every Swedish page (training pages included, so a fit and not a held-out score), the key's decode
  aligned letter by letter with the period decipherment: of 5,904 decipherment words, 3,322 (0.563) have every letter
  matched and 4,125 (0.699) all but one letter or three quarters. 837 of the 5,904 words (0.142) carry his transcriber's
  `?`: the period hand is hard and the transcription of the decipherment is itself doubtful in places. Held-out pages:
  178 left 82 of 122 words, 192 right 83 of 157.
- **The same code as Stenbock's petition to Charles XII.** Brice Dudout's group-by-group reading of the petition
  "Stormäktigste Konung" ([1 May] 1714, Erlund's copy, `targets/stenbock1713/dudout/petition_groups.tsv`): of the 45 codes
  that are one sure word there and have a value in this key, 34 agree (764 och, 653 Konung, 618 jag/iag, 714 mig, 997
  til, 1008 tro, 1087 Görtz, ggg Swerige, 621 ifrån ...). Of the 11 that differ, three are spellings (618 iag, 1050 villia, 480 derav/deras); the
  others are this key's EM values (997 *tie* for *til*, 630 *ingen* for *in*, 504 *efter* for *eller*, letters 30, 63, 80,
  93, 175). The petition sits in `targets/stenbock1713` as a sibling of the Stenbock - Malmberg letters, which are in a
  different system (Erlund's symbol alphabet, Lit. F); by key, it belongs with this target. Not moved: it is Brice
  Dudout's contribution there.
- **K1710 is a sibling** (`targets/stade1710/key.tsv`, Charles XII's Bender chancery 1710): 216 shared codes, 149 agree;
  of the 62 word codes (300 and above), 45 agree. Most of the rest are in the syllable block 99-182, where K1710 has a
  consonant-vowel grid (168 sa, 169 se, 170 si, 171 so, 172 su) and this key has single letters (168 *s*, 169 *s*, 171
  *s*, 172 *s*): his EM let the long glossed words absorb the syllables. Dudout's petition reading has the same grid
  (proposed there, probable). So `kodfamilj.json` ("1 code in common, another code") is not reproduced: the three keys,
  and the Bender 1712 key (`targets/bender1712`), are one family of chancery nomenclators sharing word codes.
- **Images.** A0073659_00192 opened at modest size: the row ends of the left page (rows 1-4, "45.150.292.LL. / 618.916",
  "...79.550.170.36.303.261", "47.109. / 43.614.714.373", "44.79.31.1?9.86.232.356.73") and the row starts of the right page
  (rows 1-7) agree with corpus D; the signature "Magnus Sten[bock]" and "17. aprilis 1714" stand at the foot of the left
  page; the decipherment over the groups is in a separate small hand.

## Prior art

- The letters carry their own period decipherment (interlinear): the text was deciphered in 1714. Who deciphered (the
  Princess's chancery or Stenbock's own clerk) is not established.
- This repository: K 255 is not a target (it appears only in sweep unit lists). `targets/stenbock1713` holds the petition in
  the same code (above) and Erlund's decipherment of the Stenbock - Malmberg letters (different system). `research/leads.json`
  and `catalogue.json`: no entry for K 255.
- O. Malmström, *Magnus Stenbock i fångenskapen* (1901), quotes captivity letters (per `targets/stenbock1713`); not seen.
  Tomokiyo's cryptiana index: no Swedish 1714 entry. Lasry: not searched. DECODE: needs a login, not searched.

## Remaining gaps

- the strict word count: the period decipherment in corpus D is laid over the groups by position, not word by word, so
  no reading file can be counted yet - blocker: workable; align the decipherment with the groups page by page (as for the
  petition), mark the 837 doubtful decipherment words against the image, and count
- the syllable block 99-182 of the key: single letters from EM where the siblings have a consonant-vowel grid - blocker:
  workable; test the K1710 grid on the held-out pages
- the petition of [1 May] 1714 (in `targets/stenbock1713`) is in this key: whether it moves here, and whether this key
  raises its 60.4% of sure groups, is for its contributor - blocker: workable
- his held-out scores rest on his plan's date; not frozen in the repository - blocker: workable
- prior art: Malmström 1901, Loenbom, DECODE (login), Lasry - blocker: not-attempted

## Escalation

- [x] siblings: the petition in `targets/stenbock1713` found to be in this code; the Bender 1712 letters (`targets/bender1712`)
  and K1710 found to share its word codes.
- [x] clear-pages: the period interlinear decipherment is on the pages; the French enclosures were his cross-check.
- [x] known-keys: compared with Dudout's petition values and K1710 (above); not yet applied.
- [ ] print: not searched.
- [ ] key-rebuild: not done here.
- [ ] retry: after the alignment.

## Transcription doubts

- page 192, left row ends 1-4 and right row starts 1-7 - read: as in corpus D; checked: image (A0073659_00192 opened here,
  11 Dec 2026), decode; all agree; `1?9` (left row 4) stays doubtful on the image at this size
- the other doubtful groups (his `?` marks on the groups, 2-3% per page in his `sammanfattning.json`) and the 837 doubtful
  decipherment words - none checked here

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of the groups and of the period decipherment (two readers and
adjudication), the key, the held-out gates and the audit of the final-line blocks. The replay, the word fit and the
comparison with Brice Dudout's petition values and with K1710 were made here (Claude, AI agent, for the maintainer,
11 Dec 2026). Brice Dudout's petition reading (`targets/stenbock1713/dudout`) was used for the comparison only.
