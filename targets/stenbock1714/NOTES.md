# Magnus Stenbock (prisoner in Copenhagen) to Princess Ulrika Eleonora, 1714: a Swedish chancery nomenclator with period interlinear decipherment (Riksarkivet K 255, A0073659)

Status: in progress (key rebuilt from the period interlinear decipherment by the contributor and replayed here; the key
is the code of Stenbock's petition to Charles XII of [1 May] 1714 in `targets/stenbock1713`; aligned word by word with the
period decipherment on 24 Dec 2026: 3,270 of 5,316 cipher words, 61.5%, so decoded, not read)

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

## Word count against the period decipherment (24 Dec 2026, `gloss_count/`)

The text is already known: a period hand deciphered it between the lines in 1714. This count asks how much of it the
key and Kvant's transcription give today. Rule, held-out test and one deviation: `gloss_count/PROTOCOL.md`.

- **Method.** Each group takes a stretch of the period text, in order. A word is read when its groups, each with a value
  supported by a sibling key or by words on two other pages of K 255, spell the period word (A), or spell another known word
  (K). One letter off, or a value without support, is probable and counts as a hole. Clear words are left out.
- **Held-out test, once.** Pages 178 left and 192 right, key built without them: 133 of 211 words (63.0%), against at most
  13.3% for 200 shuffled keys (mean 6.2%). The hashes are local, not posted before the measure.
- **Swedish letters, 12,580 groups, 5,316 period words:** 2,877 A + 393 K = **3,270 read (61.5%)**, 479 probable (9.0%),
  1,567 holes (29.5%). 568 groups fall outside any period word; at 2.3 groups a word that is about 245 more words, and the
  share would be near 59% (estimate). Page sides run from 33% (172 left) to 81% (193 left).
- **Deviation.** The frozen version gave 3,087 (58.1%); its alignment had run out of its band on five page sides. Only the
  band was widened, after that result was seen. Frozen files: `gloss_count/frozen/`, hashes in `FREEZE.sha256`.
- **Groups with a value:** 11,986 of 12,580 (95.3%). The key is nearly complete; the holes come mostly from elsewhere.
- **The transcription of the period hand is the weak side.** The README also counts a word that the plain text beside the
  cipher gives. Taking every period word without a `?` would add 1,514 words and give 90.0%. That figure is not
  claimed: words without a `?` are wrong in places. The clearest case is 39.63 or 73.97, *ey* ("not"): in 24 of 28 places the
  transcription has *nu* ("now"), 17 of them without a `?`, which turns the sense round.
- **Earlier figure.** The 5,904 words of the 11 Dec replay include the clear words and leave out image 168 (its rows carry no
  side letter), so the two totals do not compare.
- **Not done.** No image was opened (the Riksarkivet viewer is closed to AI agents). No sentences were built and nothing was
  translated. The French enclosures (178 right - 180, 207 right - 209) are not counted.

Files: `words.tsv` (every word, its groups, the key's text, the grade), `key_count.tsv` (value, source, pages),
`decryption.txt` (unedited output of the key).

## K1710 syllable-grid hybrid key (`key_k1710_hybrid.tsv`) and held-out replay (17–25 Dec 2026)

Split out from PR #2619 on top of main (`#3684`, `gloss_count/` preserved unchanged).

- **Syllable-block integration (`key_k1710_hybrid.tsv`, 516 entries, zero fitting on held-out `178V` or `192H`):** Replaces the EM single-letter truncations in `31-304` (e.g. `101 b -> bi`, `121 g -> gi`, `142 l -> lu`, `150 n -> ni`, `168-172 s -> sa/se/si/so/su`, `175 t -> ti`, `274 h -> lig`) with `targets/stade1710/key.tsv` (`K1710`), preserves attested Stenbock/Bender letters where K1710 carries `?51/?56/?58`, keeps `572 = god` (confirmed by period glosses and table order), and corrects 11 EM-truncated word stems from K1710 (`337 allt`, `531 fall`, `590 Hannover`, `591 Hans`, `596 Herr`, `597 Hertzog`, `655 Kriegs`, `718 mindre`, `950 stand`, `997 till`, `1026 ut`).
- **25 Dec 2026 audit from Brice Dudout's register-copy comparison (`bender1712` 217–220) and `stade1710` (#2510):** Updated 8 values in `key_k1710_hybrid.tsv` (already holding `217 = ande` and `968 = stund`): `280 vad -> nad`, `391 brug -> berg`, `455 conservan -> conserv`, `646 ord -> Carl`, `892 sä -> sätt`, `979 synnerst -> synnerhet`, `1015 befal -> twifwel`, `1049 wilkor -> wil`. Kept `135 = ki`, `136 = ko` (exact K1710 CV-grid `133..137 = ka..ku`) and `589 = hand` (confirmed by K1710 and 12 K 255 attestations including `175V handen`, `178V hand`).
- **Held-out gate lift (`verify_replay.py`, deterministic):**
  - **Gate A (`178V`, held out):** `141/146` groups in key; similarity `0.7923` (up from `0.7722` EM / `0.7839` pre-audit; 20 shuffled-key nulls max `0.4310`); `88/122 (72.1%)` exact word matches and `101/122 (82.8%)` near matches (up from `82` exact / `97` near; 28 gloss words carry transcriber `?`).
  - **Gate B (`192H`, held out):** `365/376` groups in key; similarity `0.7324` (up from `0.7119` EM / `0.7298` pre-audit; 20 shuffled-key nulls max `0.2521`); `86/157 (54.8%)` exact word matches and `120/157 (76.4%)` near matches (up from `83` exact / `109` near; 16 gloss words carry transcriber `?`).
  - **Word-level audit table (`count_heldout_178V_192H.tsv`):** All 279 words of held-out `178V` and `192H` reproduced byte-for-byte by `verify_replay.py`.
  - **What these word counts can show (maintainer note, PR #3923, 25 Dec 2026).** The exact and near counts include the words written in clear, which match under any key. On `178V` 100 shuffled keys still give 63 of 122 exact on average (highest 67; near, highest 76); on `192H` 9 of 157 (highest 21; near, highest 36). The key adds the difference, so 72.1% and 54.8% are not shares read by the key. The two pages have also been scored several times while the key was being improved, so they are no longer a fresh blind test. The stricter figure for this target stays the one in `gloss_count/` (133 of 211, 63.0%).
- **Full Swedish corpus word fit (training included):** `3,450 / 5,904` (`58.4%`, +128 exact words over old EM) exact and `4,315 / 5,904` (`73.1%`, +190 near words over old EM) near; `837` (`14.2%`) gloss words carry transcriber `?`.
- **Blind coverage on Stenbock's 1 May 1714 petition (`targets/stenbock1713/dudout/petition_groups.tsv`):** `1,113 / 1,175 (94.7%)` cipher groups covered completely blind, including `+438` groups previously marked non-`'S'` in `petition_groups.tsv`.

## Prior art

- The letters carry their own period decipherment (interlinear): the text was deciphered in 1714. Who deciphered (the
  Princess's chancery or Stenbock's own clerk) is not established.
- This repository: K 255 is not a target (it appears only in sweep unit lists). `targets/stenbock1713` holds the petition in
  the same code (above) and Erlund's decipherment of the Stenbock - Malmberg letters (different system). `research/leads.json`
  and `catalogue.json`: no entry for K 255.
- O. Malmström, *Magnus Stenbock i fångenskapen* (1901), quotes captivity letters (per `targets/stenbock1713`); not seen.
  Tomokiyo's cryptiana index: no Swedish 1714 entry. Lasry: not searched. DECODE: needs a login, not searched.

## Remaining gaps

- the 2,046 words not read (479 probable, 1,567 holes) - blocker: workable; read the key's text of `gloss_count/words.tsv` as
  sentences, then check the period hand on the images, first the words where key and period text differ without a `?`
- the images: a person has to open them in the Riksarkivet viewer - blocker: workable
- the French enclosures: not counted - blocker: workable
- the syllable block 99-182: addressed by both `gloss_count/key_count.tsv` (#3684) and `key_k1710_hybrid.tsv` (split from PR #2619); remaining gaps in the 2,046 unread words stem primarily from the period-hand transcription rather than the syllable block - blocker: workable
- the petition of [1 May] 1714 (in `targets/stenbock1713`) is in this key: whether it moves here, and whether this key
  raises its 60.4% of sure groups, is for its contributor - blocker: workable
- his held-out scores rest on his plan's date; not frozen in the repository - blocker: workable
- prior art: Malmström 1901, Loenbom, DECODE (login), Lasry - blocker: not-attempted

## Escalation

- [x] siblings: the petition in `targets/stenbock1713` found to be in this code; the Bender 1712 letters (`targets/bender1712`)
  and K1710 found to share its word codes.
- [x] clear-pages: the period interlinear decipherment is on the pages; the French enclosures were his cross-check.
- [x] known-keys: compared with Dudout's petition values and K1710 (above); applied on 24 Dec 2026 (K1710, Bender 1712, petition v3).
- [ ] print: not searched.
- [x] key-rebuild: 24 Dec 2026, sibling keys first, then values voted by the word alignment (`gloss_count/build_key.py`).
- [ ] retry: read the key's text as sentences and check the period hand on the images.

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

Word alignment and count of 24 Dec 2026: Brice Dudout, with Claude agents, on Kvant's transcription. The key joins Kvant's
values with K1710 (`targets/stade1710`), Bender 1712 (`targets/bender1712`, Kvant / Precatio) and the petition reading v3
(`targets/stenbock1713`, Precatio on Dudout's v2). Kvant put the K1710 grid on this target first, in PR #2619 (17 Dec 2026).
