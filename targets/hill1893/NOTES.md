# hill1893: James J. Hill's coded cables of 15-17 January 1893 (catalogue leads 4699-4702)

## The documents

Four office copies in the James J. Hill Papers, Minnesota Historical Society (MNHS), finding aid 00698, selected
digitized items (public PDFs; images not committed, see `SOURCES.md`):

| Lead | MNHS file | Date | From → to | Copy |
|---|---|---|---|---|
| 4699 | 00698/pdf/6186.pdf (4 pp.) | 15 Jan 1893 | Hill → George Stephen ("Estevan", London) | typed office copy |
| 4700 | 00698/pdf/6193.pdf (2 pp.) | 16 Jan 1893 | Hill → Stephen | typed office copy, "Charge Great Northern Railway Co." |
| 4702 | 00698/pdf/6206.pdf (3 pp.) | 17 Jan 1893 | Hill → Stephen | handwritten office copy |
| 4701 | 00698/pdf/6202.pdf (1 p.) | 17 Jan 1893 | Hill (Benton, Mont.) → Marcus Daly (Helena) | typed office copy |

The MNHS inventory describes all four as "coded (not decoded)". They belong to the quarrel of January 1893 between
Hill's Great Northern and the Canadian Pacific of W. C. Van Horne over the Duluth & Winnipeg railroad ("D. and W.")
and the Soo line / South Shore western extension. Stephen (Lord Mount Stephen), Hill's partner and a founder of the
Canadian Pacific, had cabled that he had been told the D. & W. was a local mineral road. Hill answers that the
Duluth & Winnipeg was a road with no iron traffic, started to force the Great Northern to buy it; that Stephen's
people planned to extend it west to the Soo line; that Van Horne "has deceived you"; that Hill was told Van Horne was
paying half a million for half its stock; that Van Horne had already sold the Great Northern's Pacific business
behind its back; and that if the plan went on Hill would make the Canadian Pacific "pay most dearly". On the 17th he asks Stephen to wire him briefly if the matter cannot be arranged between
the companies. The telegram to Marcus Daly belongs to the Montana Senate fight of the same week: Hill has seen
Conrad's brother at Great Falls.

## The system

Robert Slater, *Telegraphic Code, to ensure secrecy in the transmission of telegrams*, fourth edition, New York,
American Code Company, 1890 (Library of Congress HE7675 .S6 1890, LCCN 24016418; archive.org
`slaterroberttele00unse`). The book says that all editions are printed from identical plates; the 1888 London printing
(archive.org `telegraphiccodet00slatuoft`) was used to cross-check the OCR. It is a numbered vocabulary of
24 000 English words plus 1 000 names (00001-25000), meant to be used with an added number, which is the system
Slater's introduction illustrates (Example I: add 5555, mod 25000).

- Word for word: code word = vocabulary word at rank n(plain) + K, mod 25000. **K = 200** in the three cables to
  Stephen, **K = 400** in the telegram to Daly. Identification of Slater and of the offsets: Daniel Bourdeau's Gate-1
  vetting of 7 Dec 2026 (with Codex), which read connected clauses: the book identified from the MNHS card of
  23 May 1892 (Nichols sends Hill a copy of Slater's code), the offset 200 fixed from Hill's clear and coded cables
  of August 1895 (5137, 5140-5142).
- Clear words are mixed with the code words throughout (`cleartext_in_document: interspersed`).
- The name section is used like the rest: Asa = with, Louisa = your, Jane = you, Joshua = would, Jonathan =
  worthless, Caroline = year, Margaret = (Dul)uth, John = what, Hannah = will.
- An inflection is carried on the code word: dungeon**s** = dollar**s**, misprint**s** = mile**s**,
  submarine**s** = step**s**, misfall**s** = method**s**, intercommunion**s** = injur**ies**.
- Some proper names are spelt in two code words: cypress sufficed = Crook-ston, electrometer Margaret = Dul-uth,
  visitor ignite = Van Horn, decry apologue whereby = D and W; swindling = Sue (the Soo line).

## The key file

`slater1890_index.json` is an index rank → word built by `scripts/build_vocab.py` from the two archive.org OCR texts
(23 876 of the 25 000 ranks). It has gaps and some off-by-one stretches (e.g. 8634 is *Extending* on the page, the
OCR index had *extensibility*). `slater1890_patch.json` adds or corrects 63 ranks: 50 read on the page images
of the 1890 edition (archive.org, leaves n23-n262), 12 read from the raw OCR text where the parser had dropped them, and rank 1 (A, first word of the vocabulary)
(listed in `KEY.md`). The page images are not committed.

## The readings

| Document | Reading | Cipher words | Holes | Read share | State |
|---|---|---|---|---|---|
| 6186 (15 Jan) | `reading_6186.md` | 280 | 8 | 0.971 | read |
| 6193 (16 Jan) | `reading_6193.md` | 128 | 4 | 0.969 | read |
| 6206 (17 Jan, held-out) | `reading_6206.md` | 113 | 5 | 0.956 | read |
| 6202 (17 Jan, Daly) | `reading_6202.md` | 13 | 1 | 0.923 | read (short-text floor) |

Together 516 of 534 cipher words (0.966). `alignment_*.tsv` records, for every word of the transcription, whether it
was taken as clear or code, its rank and its value; `scripts/gen_decryption.py` rebuilds `decryption_*.txt` from it.

Each reading follows the key output (`decryption_*.txt`, line by line against `transcription_*.txt`). Cipher words
are inside ⟦ ⟧; a hole is `[...]` (a code word whose value gives no sense, one word) or `[?word]` (value supplied from
context or from a slip of the copyist, one word). The holes are listed under Remaining gaps.

## Held-out test

Pre-registered before the 17 January cable (6206) was transcribed: `verification/PREREG-6206.md`, SHA-256
6e571b11413518d96979fe4b8cf648ffd6183440a3c5448bdfc54be184324ad5, RFC 3161 timestamp from DigiCert,
2026-12-08 22:58:25 GMT (`verification/PREREG-6206.tsq`, `.tsr`). The rule was fixed on 6186 and 6193 only.
Measure (`scripts/measure.py`, single run, `verification/RESULTAT-6206.txt`): of 95 code-candidate words of 6206
(words absent from an independent English corpus, J. J. Hill, *Highways of Progress*, 1910, archive.org
`highwaysofprogre00hilluoft`), 85 decode at K = 200 to words of that corpus: **S = 0.895**; 200 random offsets
(seed 20261208): max 0.347, median 0.179. Bar: S ≥ 0.85 and S ≥ max + 0.30 = 0.647 → **pass**. The run used the OCR
index as frozen (`slater1890_index.json`, same SHA-256 as `sources/vocab.json` in the PREREG) and
`verification/vocab_patch_prereg.json`; the later page-image corrections were not used in it. This is a notice in
the contributor's own format, not a `tools/holdout` freeze on issue #1023. It confirms a key already fixed from the 1895
cables on a cable the contributor transcribed only after the rule was registered; the key was not fitted to 6206,
though the vetting had already tried short excerpts of it at 200 (`slater_1893_trials.md`, MNHS 6206 table).

## Transcription doubts

- `sparsley` (6206 p. 2 l. 14) - read: sparsley; checked: image, decode; the copyist's spelling of *Sparsely* (21344
  → 21144 *so*), "for so long a time".
- `Implores` (6206 p. 1 l. 15) - read: Implores; checked: image, decode; Implore 11337 gives *Idyl*, Implorer 11338
  gives *If*; read [?If] ("If I fail").
- `mastication` (6206 p. 1 l. 14) - read: mastication; checked: image, decode; gives *maker*; *masticating* (*make*)
  is used three lines above for the same phrase "make good"; read [?make].
- `viscious` (6186 p. 3 l. 9) - read: viscious; checked: image, decode; not in Slater; *vicious* gives *us*; read [?us].
- `Asa` (6193 p. 2 l. 1) - read: Asa; checked: image, decode; Asa = *with*; the sense wants *will*; read [?will].
- `overthrewcentennial`, `leavematter` (6193 p. 1 l. 21) - read: overthrew centennial, leave matter; checked: image, decode;
  typed without space on the copy, two words each (overthrew gives *or*, centennial *carry*; "leave matter"
  is clear).
- 6206 handwriting (whole copy) - read: as in `transcription_6206.txt`; checked: image, decode; every word was read
  once from the facsimile at 200 dpi before decoding (pre-registration) and no reading of the handwriting was changed
  after the decode; page 1 compared again with the facsimile in the maintainer review (9 Dec 2026), no difference.

## Verification 12 Dec 2026 (ajbeling, issue #1938)

AI agents compared the whole telegram 6202 (20 words, 13 code words) with the MNHS PDF and recomputed seven code values from the Slater OCR (K = 400): 3502 capaciously -> 3102 brother; 15839 paillasse -> 15439 of (the word "of" is in the patch file, not the index); 17962 purveyance -> 17562 promises; 7745 eldest -> 7345 done; 3830 centenarian -> 3430 can; 2535 biter -> 2135 be; 24435 bosphorus -> 24035 conrad. All agree with `alignment_6202.tsv` (not independent of the index). One difference: the typed copy has *pailasse* (one l), where our transcription has *paillasse*. The value does not change; we keep the spelling the scripts look up and record the typist's spelling in the transcription header. No person checked the images.

## Remaining gaps

- 6186: `render` (→ *regeneracy*) in "Sir [...] Cameron"; `outbidding`, `approximately` (not Slater words) in
  "as [...] of its [...]"; `parleyings` (→ *owe*) in "twelve [...] seven hundred thousand dollars"; `metal` (→ *matter*)
  in "offered to [...] for much less"; `buckle` (→ *brawling*) in "was told by [...]"; `Alice` (→ *Yankee*) in
  "This [?Yankee] will prevent my visit"; `viscious` (see doubts).
- 6193: `hamarum` (not a Slater word) in "any effort of [...] in London"; `vortex` (→ *vehemence*) in "giving in
  writing [...] reasons"; `scorching` (→ *Sand*) before McDonald & Co.
- 6206: `mastication` [?make], `Implores` [?If] (see doubts); `sparsley` [?so] (the copyist's spelling of *sparsely*,
  not a Slater word as written); `occultation` (→ *not*) twice where the sense wants *no*, [?no] in "conscious of
  [?no] wrong" and "and [?no] action". The last three were marked in the maintainer review of 9 Dec 2026.
- 6202: `nosbig` (not a Slater word; a name?) in "[...] will be over in morning".
- The time word of 6202 that the lead mentions is *nicely* → *morning*.
- Not collated: Hill's outgoing letterpress books and Stephen's papers (a clear copy may exist); MNHS subject file
  20.F.2.3 (undated telegraph codes, not online); Heather Gilbert, *Awakening Continent* (1965).

## Escalation

- [x] siblings: the other Hill cables of 1893-1897 in 00698 were used for the key (the August 1895 clear/code pairs
  5137, 5140-5142 fix K = 200; `research/sweep_2026-12-07_500_mnhs_hill/1895_pair_trials.md`).
- [x] clear-pages: none of the four copies carries a decode; the MNHS inventory says "coded (not decoded)".
- [x] known-keys: Slater 1890 with K = 200 (Stephen) and K = 400 (Daly); the other offset gives scattered words on
  each document.
- [x] print: archive.org full-text searches on read phrases; Pyle and Malone checked by date in the vetting.
- [x] key-rebuild: the OCR index corrected on the page images (63 ranks, `slater1890_patch.json`).
- [x] retry: every open code word re-looked up in the patched index; the holes left are words that are not Slater
  words as written, or whose value gives no sense.

## Maintainer review (9 Dec 2026, round 27)

Every code word of the four alignments was looked up again in the index plus patch: all values agree with the
alignment (inflections apart). `paying` is its own entry, 16139 (seen on the LoC page image, with pay 16137), so it
gives *parallel* directly: added to the patch and to `decryption_6186.txt`, which had *paragon+ing*. Also seen on the
images: fascinated 8834, utensil 23191. In 6206, `sparsley` (→ *so*) and `occultation` twice (→ *not*, read *no*) were
unmarked context values: now `[?so]` and `[?no]`, holes. 6206 is 108/113 (0.956); the four together 516/534 (0.966).
The RFC 3161 token of `PREREG-6206.md` was checked with openssl: the hash matches, 2026-12-08 22:58:25 GMT. The
held-out test confirms a key already fixed from the 1895 cables on a cable the contributor transcribed only after the
rule was registered; the key was not fitted to 6206, though the vetting had already tried short excerpts of it at 200. Class: read after matching with key from external sources (the published codebook and an offset found from
Hill's own 1895 clear/code pairs).

## Prior work

- Daniel Bourdeau (with Codex), Gate-1 vetting of leads 4699-4702, 7 Dec 2026: Slater 1890, −200 / −400, connected
  clauses on each document (`research/sweep_2026-12-07_500_mnhs_hill/slater_1893_trials.md`).
- MNHS inventory: "coded (not decoded)" for all four. No published decipherment found (archive.org full-text searches
  on read phrases; Pyle and Malone checked by date in the vetting).
