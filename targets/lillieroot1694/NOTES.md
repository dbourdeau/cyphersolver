# Nils Lillieroot (The Hague) to Charles XI, December 1694: a bilingual syllabary-and-nomenclator on Queen Christina's pawned jewels (Riksarkivet K 99, A0073503)

Status: read (10 Dec 2026): 415 of 420 words (98.8%, measured), key recovered by Viktor Kvant from the writer's interlinear syllables; written up 10 Dec 2026.

Stockholm, Riksarkivet, Svenska drottningars arkivaliesamlingar (the IIIF manifest labels it Kungliga arkiv, Testaments- och
kvarlåtenskapshandlingar), SE/RA/710003/02/004/g/K 99 (image series A0073503; manifest
`https://lbiiif.riksarkivet.se/arkis!A0073503/manifest`, which answers without a login), images 00322L, 00322R, 00323L, 00323R
and 00324 (context: a clear receipt of 10/20 Sept 1695 at image 00347, signed Ridderhielm, Fleming and Horn). Envoy Nils Lillieroot
at The Hague to Charles XI: an inventory of 21 jewels (Dutch, items 1-21) on 322-324 and a Swedish dispatch on 323R about the
redemption of the jewels pawned in 1676 and the sealing of the packages. Not in the repository's catalogue, leads, targets or
sweep notes (grep for A0073503 and the shelfmark, 7 Dec 2026): a new find; no lead or catalogue entry was made, since the
target was read before one was due (Write-up, below). The page carries crops of 00322 and 00323 (Riksarkivet, Public Domain Mark).

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1376, 6 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24899813, CC BY 4.0) holding his key table, adjudicated transcription, decode of 323R, locked plan, figures and
solver. Files as downloaded on 7 Dec 2026 are in `contributor_kvant/` (the SHA-256 list is the one that came with the deposit and
also names the PDF report and the solver script, neither kept here; the solver was not run).

## What the contributor reports (his figures, not re-run)

Two readers, five pages, 1,252 tokens (A-B 0.9954, 7 adjudicated differences). Table of 208 rows (10 nulls: 1-3, 5-9, 15, 25, with 4 = a, read once a? by the writer (322R L21) and once a null (323L L15); no code 10; the highest letter or syllable code is 548; 38 letters, 122 syllables or short words, 38 Swedish word codes): 160 active
letter, syllable and short word values below 560 built from the Dutch items alone, nearly alphabetical (95.7% monotone under
400, 20 homophone groups); 38 Swedish word codes 596-2016 on 323R, alphabetical (98.2%). Held-out leaf 324: ratio 0.9463 against a
null maximum 0.3752; 183 of 196 groups seen in training, 178 exact. Dutch-to-Swedish transfer on 323R: 138 of 187 small groups
covered, ratio 0.5432 against a null maximum 0.2276.

## Checked here (own code, `replay/replay_heldout.py`, output `replay/replay_heldout.out`)

- Counts: 1,252 tokens over 27, 26, 22, 23 and 19 lines; 242 distinct groups in the transcription.
- The `tolkning` column of his transcription gives one unit (letter, syllable or short word) per cipher group on every Dutch line.
  These are written on the page by the writer himself over the groups (image 00322, line 1: `111 262 335 76 221 66 213 1 76 82
  293 64 234 28` over `Ee r st e li c k - E en Ro bij n Ba`; compared with the image here, it agrees). So the Dutch plaintext is
  on the page, interlinear, and the held-out test is a test of the table against the writer's own reading.
- Held-out test rebuilt from his transcription alone: a table of 161 groups taken from 322L, 322R and 323L gives 183 of 196 groups
  of leaf 324 a value (93.4%) and 178 of those the unit the writer wrote (97.3%). These are exactly his figures; the five
  misses are 342 (u / v, three times), 82 (en / n) and 322 (v / u), spelling alternatives, not wrong letters.
- The Swedish page 323R has a word-level gloss over part of its groups (`GLOS` lines in `contributor_kvant/avkodning_323R.txt`);
  his decode of it combines table and gloss. No word has been counted as sure, probable or hole, so the Swedish page is not
  claimed as read.
- Not checked: his sv-model and null figures, the alphabetical-monotonicity percentages, the 38 Swedish word codes, his
  transcription beyond the first line of 322L, and the bridge he draws to the 1676 cipher in `bonde1676` (Lillieroot co-signed)
  and to the 1712 field-chancery nomenclator. Not searched: DECODE, Tomokiyo, Lasry; the jewel affair in print (the redemption of
  1694, Texeira, Henriques) was not looked up for a printed copy of the inventory.

## Round 26 (8 Dec 2026): his comment of 7 Dec on issue #1376

He sends a word-divided Dutch reading and translation of leaf 00324 (items 17-21: 63 words, 56 sure from the table, 7
probable where the table had not seen a syllable) and of the Swedish dispatch 00323R (101 words, 95 sure, 4 probable, 2 holes).

- **00324 is read from the writer's own interlinear reading.** Every group on the leaf carries the writer's unit in his
  transcription, including the 7 syllables the table had not seen (`ing e le yt`, `ro os`, `wa er dy e` three times, `mi d de`,
  `ke tt ing`). By the 19 Nov rule those words are read from the plain text beside them: 63 of 63. The table's own decode,
  the held-out test, gives 56; both figures are true and answer different questions.
- **00323R.** The gloss (GLOS lines of his `avkodning_323R.txt`) has 110 word tokens, 5 faded (`[?]` on lines 12, 15 and 18), so
  about 95% of the words stand in the gloss; his count of 101 words with 6 holes and probables gives 94.1%. We looked at image
  00323 at full resolution for the faded words: over 1151 a word beginning with h ("han" fits), over 1152 "händels-" partly
  legible, over 1286 a word that looks like "kunde"; over 1203 and 1903 nothing legible. Our impression, not adopted.
- **Neighbouring images.** 00321 is a clear German inventory of the same jewels, items 20-40 (item 20, a pear-shaped pearl "mit
  dem golt 35 1/4 karat", as in the cipher's item 20; item 21, a gold chain "von 63 grossen und kleinen stücken", where the cipher
  writes `tsestig`, sixty). 00325 is a clear Swedish "Pro Memoria" dated 7/20 Dec 1694 valuing items 1-10. These are independent
  clear lists to check the Dutch items against.
- **The dispatch starts mid-sentence** ("åth dem lefwereras så förseglade ..."): its beginning was not found; until it is, the
  document is not complete.
- Still missing for a reading: items 1-16 (00322L-00323L) as words with a translation, and the 19 Nov count of 00323R in a
  reading file.

## Round 28 (9 Dec 2026): his comment of 9 Dec on issue #1376 and Zenodo v2

Zenodo **v2, 10.5281/zenodo.25002914** (9 Dec 2026, concept record 24899812) adds a word-by-word reading of 00323R and a README
with the Dutch items 1-16 and an archival index of K 99. The new files, checked against the deposit's SHA-256 list, are in
`contributor_kvant/v2_2026-12-09/`; the five transcription files, key, plan, result and decode of v2 are byte for byte those of
v1 already filed (PDF and solver not kept).

- **00323R counted** (own code, `replay/count_323R.py`, output `.out`): the reading's groups are exactly the 241 groups of his
  transcription in order. 106 words: 101 sure, 3 probable (1151 "han", 1152/493 "händelse", 1286 "kunde": the gloss faded, the
  values from the code's alphabetical slot), 2 holes (1203, 1903). Sources: 63 table and gloss agree, 40 gloss only
  (nomenclator), 2 table only (89 "ey" under faded gloss, 1203). Probables count as holes: **101 of 106 = 95.3%**, just over the
  read bar. Not checked against the image here beyond the five faded words looked at in round 26.
- **Dutch items 1-16** (00322L-00323L): a running Dutch text and translation item by item in the README (for example item 1,
  "Eerstelick een Robijn Balais nae de forme van een tros druyven, dewelke met gout wegt twee oncen schaers"). Every group
  carries the writer's own syllable, so these words are read from the plain text on the page (as 00324 in round 26). Not yet
  compared item by item with the clear lists he indexes (`00315R-00316L` Dutch 1-40, `00320R-00321` German 1-40,
  `00325-00327L` Swedish Pro Memoria 1-40, `00327R-00329` signed Swedish fair copy), none opened here.
- **The opening of 00323R:** he looked through images 00305-00340 and did not find it; he thinks it is in Lillieroot's
  despatches of May/June 1695 (Diplomatica Hollandica), not searched by him or here.
- **Date and "Capitain Nummers":** image 00335R, by his reading, is a receipt signed at The Hague on 22 June 1695 by Gideon von
  Nummers citing the King's order of 8 May 1695 to receive the jewels sealed by Lillieroot, the appraiser Antoni Grill and the
  inspector Israel Carelsteen; so the dispatch on 00323R would date from May-June 1695, not December 1694. Not checked here
  (00335 not opened); the profile keeps December 1694 for the inventory and records the later date as his.

## What stays open

See Remaining gaps and the round 30 section below (10 Dec 2026), which supersedes the list that stood here.

## Round 30 (10 Dec 2026): his clear-list comparison (PR #1610), the receipt, prior art

File: `contributor_kvant/r29_2026-12-09/clear_lists_comparison.md` (with SHA256SUMS).

- **Items 1-21 against the clear lists (his comparison, not redone item by item here).** He finds all 21 items of the
  cipher inventory in the Dutch notarial list of 1694 on 00315R-00316L, often word for word, and in the German memorial
  (00320R-00321) and the two Swedish lists of 11/21 Dec 1694 (00325-00327L, Pro Memoria with values; 00327R-00329, fair
  copy signed by Lillieroot, Grill and Carelsteen). Item 21: the Dutch list has *sestigh* (60) as the cipher's *tsestig*,
  the German and Swedish lists 63, so the cipher follows the Dutch list. If his comparison holds, the Dutch items have a
  clear text in the volume besides the writer's own interlinear syllables.
- **Image 00335R opened here.** A receipt signed "Gideon von Nummers", dated at the foot "Haag d 22 Jun 1695", citing
  the King's letter "af d. 8 Maij" (twice), the seals of Lillieroot, Grill and Carelsteen, and listing the numbers
  "22, 23, 24, 25, 26, ... 39, 40". So Captain Nummers received items 22-40 in June 1695. 00323R asks for the King's
  orders in case "Capitain nummers" should arrive before them, so it was written after Nummers was named and before his
  receipt: between the inventory of December 1694 and June 1695. His dating to May-June 1695 is within that span; the
  exact date needs the opening leaf.
- **Prior art searched here (10 Dec 2026).** `research/archive_sweep_2026-10/known.py` on Lillieroot, A0073503, K 99,
  Nummers (repository ledgers, leads, the harvested DECODE records, Cryptoole): no hit beyond this folder and the Bonde
  entries of 1674-1678. Local copies of Lasry's GL.htm: no hit for Lillieroot or Christina. Web searches for the jewel
  redemption of 1694-1695 with Lillieroot, Grill and Carelsteen, and for "Lillieroot" on Tomokiyo's Cryptiana and DECODE:
  nothing. He reports the same (0 hits in DECODE, Tomokiyo, Lasry). No printed inventory of the redemption was found.
- **The opening leaf of 00323R.** The Riksarkivet search (sok.riksarkivet.se) answers 403 to this session's scripted
  requests, and the session has no browser, so Lillieroot's despatches of 1695 (Diplomatica Hollandica) were not
  searched; the next attempt should use Chrome (CLAUDE.md, archive sweeps blocked by a bot check).

The readings stand as in round 28 (00322-00324 read from the writer's syllables; 00323R 101 of 106, 95.3%). The target
stays **in progress** until the opening leaf has been looked for and the rest of K 99 checked for the same table.


## Round 32 (9 Dec 2026): Lillieroot's 1695 volumes are not digitized (PR #1636)

File: `contributor_kvant/r31_2026-12-09/hollandica_1695_digitization_check.md`.

- He lists Lillieroot's series in Diplomatica Hollandica, SE/RA/2109/I/24 (63 volumes, 1692-1703), with the 1695 volumes:
  166 *Brev till Kungl. Maj:t*, 180 and 181 *Koncept*, 196 *Registratur*, 225 *Kopieböcker*, and reports that none is
  digitized (Riksarkivet's linked data and IIIF collections).
- **Checked here:** the Riksarkivet IIIF collections answer for I/24 (`FclwksQqj4QMX5UCzIzhAB`), I/24/166
  (`0hXykzF3zCdLiCg6k8pV1G`, "166 Brev till Kungl. Maj:t", 1695), I/24/180 and I/24/181, each with an empty list of
  images. `data.riksarkivet.se` was refused by this session's network proxy, so his linked-data record was not seen;
  an empty IIIF collection is the archive's own published state, not a refusal here. So the opening leaf of 00323R,
  if it survives, is in a volume that can only be read in Stockholm: **blocker needs-physical-access**.
- Still open before a write-up: the rest of K 99 has not been paged for other passages in the same table (one key, one
  entry). That is work that can still be done online (K 99 is digitized, A0073503). The target stays **in progress**.

## Round 37 (10 Dec 2026): the rest of K 99, the clear lists item by item, 00323R against the image

- **K 99 paged (N22).** All 355 images of A0073503 were looked at on contact sheets from the Riksarkivet IIIF service.
  Cipher in this table occurs only on 00322-00324. The doubtful leaves were opened larger: 00339 is a clear Swedish
  receipt dated 10/20 Sept 1695 citing the King's letter of 8 May (Lillieroot, Grill, Carlsteen, Jacob Nunes Henriquez,
  items 1-21); 00347 a clear receipt of the same date signed J. Ridderhielm, Magnus Fleming (name not sure) and Arved Horn,
  listing the original documents 1-6; 00331 and 00354 faint clear notes, not cipher. No other passage in the table is in
  K 99. Other volumes of the collection are a separate sibling search, not part of this ciphertext.
- **Items 1-21 against the clear lists, redone here (N23).** The clear Dutch notarial list (00315R items 1-16, 00316L
  items 17-21) and the German memorial (00320R items 1-19; items 20-21 on 00321L, round 26) were read here. All 21 items
  are found and every number in the cipher agrees with the Dutch list. Items 9-21 follow the Dutch list nearly word for
  word, with spelling differences only (item 10 *sluytband* / *slot*; item 13 cipher *nat beyckt*, clear *nae t blyckt*;
  item 20 *derthig* / *dartigh*; item 21 *tsestig* / *sestigh*, 60). Items 1-8 have the same numbers but other wording,
  closer to the German memorial (item 1 the grapes, German *in form eines trauben*, Dutch *met tacken*; item 6 *gleich an
  grösse aber nicht an güte*; item 7 *länglichten birn*). In item 3 of the Dutch list *acht en* stands interlinear above
  *t ander* before *seventigh*, so the contributor's note that the Dutch list drops it is corrected: it is there, added
  above the line. The German memorial agrees on every number except item 2 (67 carats for 65), as he says. The two
  Swedish lists were not redone item by item (his comparison stands for them).
- **Names.** One comment on issue #1376 names the appraiser "Abraham Grill" (and Carelsteen as "Carlström"); his other files have Antoni Grill and Israel Carelsteen. Not checked against the signatures here; the page gives the names as his reading.
- **00323R against the image (N24).** The right page of image 00323 (IIIF region at 2400 px, enlarged here) was compared
  with his transcription line by line: 23 lines and 241 groups agree. The doubts are listed under Transcription doubts.
- **Count for the whole target** (from `texts/reading_dutch_items.txt` and `texts/reading_00323R.txt`): items 1-16 249
  words (his running Dutch text, README v2), items 17-21 65 words (word division made here; his count 63), 00323R 106
  words with 2 holes and 3 probables counted as holes (round 28, `replay/count_323R.py`): **415 of 420 words, 98.8%**. The Dutch words are read from the writer's own interlinear syllables and now
  also stand in an independent clear list in the same volume; the Swedish dispatch is read from table and gloss.

## Transcription doubts

- 33 (00323R L17) - read: 33 = c, in *olyckelig*; checked: image, decode, transcription; the second figure could be read 7, but 37 has no value in the table and 33 gives the word
- 5? (00323R L04, L08, L09) - read: null 5; checked: image, decode, transcription; tiny signs at word ends, the shape of 5 where legible, no value needed by the words around them
- small mark before 1618 (00323R L04) - read: not transcribed, taken as a struck or corrected group; checked: image, decode, transcription; 1618 + 498 give *quittera* without it
- struck group before 209 (00323R L07) - read: 209, the correction written above; checked: image, decode, transcription; the blotted group under it is not legible, 209 fits the word
- faded gloss over 1151, 1152/493, 1286 (00323R L12, L15, L18) - read: *han*, *händelse*, *kunde*, probable, counted as holes; checked: image, decode, transcription; values from the code's alphabetical slot, gloss partly legible
- 1203, 1903 (00323R L12, L15) - read: unread, holes; checked: image, decode, transcription; gloss over 1203 illegible, over 1903 the contributor reads 'tör' with a query, not adopted
- glosses over 201 (00322 item 6, L02) and 111 (L04) - read: ma and ee from the key; checked: image, decode, transcription (AI check of issue #1913, 11 Dec 2026); both glosses are blotted and one group of the item has no gloss, so the key supplies the value

## Write-up (10 Dec 2026)

The read bar is met: 415 of 420 words (98.8%), every document read, the open pieces illegible (five words of 00323R)
or blocked from outside (the opening leaf, in undigitized volumes). Files added for the write-up: `texts/` (key output
from `replay/make_texts.py`, readings, translations; items 17-21 word-divided and all of 00323R translated here) and
`validation.tsv` (the writer's syllables against the Dutch groups; `docs/_validate.py`: pass, z 11.3 over random keys,
5.8 over a key refitted to shuffled text, model nl-modern since the nl-1600 corpus has no local copy).
Page `docs/lillieroot1694.html`. The lead / catalogue entry is not made: the target is read, and the catalogue holds
open targets only.

## Remaining gaps

- The opening leaf of the dispatch whose cipher part is 00323R: not in K 99 images 00305-00340 (his search); Lillieroot's 1695 volumes in Diplomatica Hollandica (SE/RA/2109/I/24/166, 180, 181, 196, 225) are not digitized (his check; IIIF collections empty, checked here 9 Dec 2026) - blocker: needs-physical-access
- Two unread words on 00323R (1203 under an illegible gloss, 1903) and three read from alphabetical slots under faded gloss (1151, 1152/493, 1286) - blocker: illegible

## Escalation

- [x] siblings: K 99 paged in full (round 37), no other passage in the table; `bonde1676` (Lillieroot co-signed the 1676 Paris despatches) is a different table; Lillieroot's 1695 volumes are not digitized (round 32).
- [x] clear pages: the writer's syllable-by-syllable reading of the Dutch items is the plaintext used; the receipt at 00347 is clear text, not read for the key.
- [x] known keys: none found in the repository; the table occurs nowhere else in K 99 (all 355 images paged, round 37); `bonde1676` is a different table.
- [x] print: DECODE harvest, known.py, GL.htm, Cryptiana and web searched (round 30): no edition or reading found. Clear lists in the volume compared item by item by the contributor (PR #1610) and here for the Dutch and German lists (round 37): 21 of 21 items, every number agrees with the Dutch list.
- [x] retry: word division of 323R by the contributor, counted here (101 of 106, round 28); a held-out test on a later K 99 leaf not made.

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of five images, the table, the held-out test and the Dutch-to-Swedish
transfer. The writer's own interlinear syllables and gloss on the pages are the plaintext used.
