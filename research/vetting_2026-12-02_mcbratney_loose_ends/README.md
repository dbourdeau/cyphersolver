# Loose ends from the Code Breaking project (Malcolm McBratney), 2 Dec 2026: corrections to catalogue 2746, 496, 2554-2556, lead 1564 and the Villeroi 1577 credit

Corrections we found between 24 and 25 Nov 2026 and did not send at the time. They were checked again against
`main` on 2 Dec 2026 (upstream commit 2229511). Nothing in `catalogue.json` or `research/leads.json` is edited here:
the proposed field changes are in `catalogue_corrections.json`, for the maintainer to apply or not.

The checks were done with AI tools (Claude, by Anthropic) under Malcolm McBratney's direction, and no person checked
each record by hand. Tags: [sourced] = quoted or taken from the named source; [measured] = counted or seen on the
images by the AI agent; [derived] = our inference; [unverified] = not checked.

## 1. Catalogue 2746 (Danzay, BnF fr. 20140): a key is published and the volume holds period decipherments

The vetting block of 15 Nov 2026 says "No key in the volume or held" and that Tomokiyo "lists only the 1574 Danzay to
Henry III cipher ... fr. 20140 is not named". Both are wrong.

- [sourced] S. Tomokiyo, "Danzay's Ciphers: Ciphers of a French Diplomat with a Long Tenure", Cryptiana,
  https://cryptiana.web.fc2.com/code/danzay.htm (first posted 22 Feb 2026, last modified 26 Sept 2026; fetched again
  2 Dec 2026), section "An Earlier Cipher (1557)": "BnF fr.20140 includes ciphertext in four letters from Danzay in
  the reign of Henry II": f.16, 10 Jan 1557, to Henry II, "deciphered in separate sheets"; f.24, 10 Jan 1557, to the
  Cardinal of Lorraine, "deciphered in the margin"; f.30, 27 Jan 1557, to Henry II, "deciphered in the margin"; f.35,
  27 Jan 1557, to the Cardinal of Lorraine, "not deciphered" ("Ryan Turner provided his decipherment of this by using
  my reconstruction"). The page then prints "The reconstructed cipher".
- [sourced] Ryan Turner, NoAutopilot/cipher-lab on GitHub, `ciphers/fr20140-danzay-1557/AUDIT.md` (24 Sept 2026):
  f.35 read "with Tomokiyo's published 1557 Danzay key", 638 cipher tokens, about 23 of 37 lines continuous French;
  f.36r partly read.
- [measured] Gallica btv1b52521512h view 62 (f. 47) carries a contemporary marginal decipherment beside its cipher
  runs. Seen by our agent on 24 Nov 2026 at 1,500 px.
- [measured, by eye, not a decode] View 36 (f. 21) uses the signs of Tomokiyo's 1557 table and the same clear words
  he lists as nulls or plaintext ("pour", "le", "par", "quand").
- The 1574 cipher is a different, later one: [sourced] Sergey Ryabov, "Secrets of the Foreign Policy of the Last
  Valois in Northern Europe: The Diplomatic Cipher of Charles de Danzay", Quaestio Rossica 13, no. 4 (2025),
  pp. 1487-1508, doi:10.15826/qr.2025.4.1034 (pages from the Crossref record; the abstract says the cipher table is
  printed in the appendix). Ryabov rebuilt it from the letters of 14 Oct 1574 (BnF fr. 4736 f. 87) and 28 Feb 1578
  (BnF fr. 2812 f. 45) (Tomokiyo, same page, section "Danzay's Cipher (1574-1578)").

Suggested: the entry is a key-known, largely deciphered volume. It looks like "found already read" rather than an
open lead; we leave that call to the maintainer.

## 2. The Villeroi 1577 credit: Lasry, not Ryabov

- [sourced] Tomokiyo, "Unsolved Historical Ciphers", https://cryptiana.web.fc2.com/code/unsolved.htm (last modified
  29 Nov 2026), entry "Villeroi to Henry III (1577) Solved": "In 2022, George Lasry solved it". The entry just before
  it, "Danzay to Henry III (1574) Solved", says "In 2025, this was solved by Sergey Ryabov".
- [measured] On `main`, `research/catalogue_harvest/decode/excluded.json` (DECODE 2787) gives the reason "Villeroi to
  Henry III, 1577: solved by Sergey Ryabov", and `CATALOGUE.md` line 15 says "Villeroi 1577 by Ryabov". The two
  neighbouring entries on Tomokiyo's page seem to have been crossed. `research/cryptoole/triage_A.json` (item
  FR1577-2) already flags this; the two files have not been changed.
- Our own error, for the record: in our notes of 24 Nov we wrote this the other way round ("Lasry's 1574 Danzay key",
  and that the hub credited Lasry for Danzay 1574). The hub never said that.

## 3. Lead 1564 (Gosellini, 8 May 1555): already corrected; one extra test

The location (cc. 11-14, 8 May 1555, not cc. 7-10) was fixed on 1 Dec 2026 from Brice Dudout's issue #1125. We found
the same on 24 Nov 2026 and did not report it; Brice's report came first and is the one of record. One addition:

- [measured] We transcribed the digits of c. 12v and c. 13r on 24 Nov 2026 (`gosellini1564_cc12v-13r_digits.tsv`,
  sha256 6457ac2f..., frozen 11:06:01Z before the Muzio key was opened) and decoded them once with the Muzio household
  key (`targets/muzio1550/key.tsv`, unchanged): `gosellini1564_muzio_key_decode.txt`. 65 of 115 digits get a value
  (0, 1, 7 and 9 have none) and the output is not Italian. Shuffle control, the key's values dealt at random to the
  digits, Italian 4-gram score: 2,808 (seed 20261112) and 2,785 (seed 7) of 5,000 shuffles score as well as the real
  key or better. The Muzio key does not read it: another system.
- [measured] Our count is 115 digits; #1125 gives 123. Not reconciled. Our transcription also reads the clear word
  after passage P2 as "amalato" where #1125 quotes "ammazzato" [unverified: neither reading checked by a person].
- [derived] Flat digit counts (7 to 20 each) and repeats at even offsets (`76 40` opens three runs) suggest two-digit
  groups, about 57 of them: probably too short to solve without a key or a sibling, as #1125 says.

## 4. Catalogue 496 (HHStA RK Maximiliana 42-1-9-3, "H. Moronus"): fol. 451 is its clear text

Issue #175 (Brackx) records 42-1-9-2 as "clear Italian, not a cipher". It is that, and it is also the clear text of
the cipher 42-1-9-3. Nobody seems to have linked the two.

- [sourced] AIS 42-1-9-2 (https://www.archivinformationssystem.at/detail.aspx?ID=4697526): "Notiz betreffend die
  Überlassung von oberitalienischen Städten an Maximilian", ca. 1511-1513, Italian, fol. 451, fragmentary. AIS 42-1-9-3
  (ID=4697527): "Chiffriertes Schreiben des H. Moronus", undated, "In dorso Tagesdatierung zum 22. März", Latin,
  fol. 452, fully ciphered.
- [measured] Fol. 451 is a slip photographed lying on fol. 452 (cipher line 3 shows above its top edge), in the same
  italic hand as the cipher's cover words, with the same water stain. Our transcription of it, made before any
  alignment, is `moronus496_fol451_clear_tx.txt` (sha256 4df51556..., frozen 24 Nov 2026 09:33:35Z). It names Modena,
  Reggio, Parma, Piacenza, "la Ces. M.ta", "S. S.ta" and the Duke of Ferrara.
- [measured] Alignment: cipher lines 1-11 follow the slip word for word wherever both survive; place names stand as
  Latin cover words (silua = Modena, formosus = Regio, fallax = Parma, juxta = Piasenza, aget = Ces. M.ta). A key built
  from lines 1-11 and applied once to lines 12-15 gave held-out text agreeing with the slip on 49 of 58 judged
  positions (84.5%).
- Our reading did not pass our own bar, so we do not claim a reading: a separate judge scored the held-out lines
  34/58 = 58.6% (first pass, figure of record) and a declared second pass 36/59 = 61.0%, both under our 65% line;
  most of the loss is Latin cover words that occur only in the held-out lines.
- Corrections to the entry [measured on the AIS images, 24 Nov 2026]: one page of cipher, 15 lines (image 2 is the
  verso: show-through and the docket "22 Martij"), not "about 14 and 16 lines" on two pages; the plaintext is Italian,
  only the cover words are Latin; "H. Moronus" is a later pencil note at the foot, not a signature. The title "Latin
  letter ... to Maximilian I" therefore needs changing. Writer and addressee are not settled [unverified].

Suggested: record the pair (cipher fol. 452, clear fol. 451) in entry 496. Under the README categories a reading of it
would be "key recovered from adjacent plaintext", and the plaintext already exists on the slip.

## 5. Catalogue 2554-2556 (Capponi, MAP XLIII): the keys are in Gabbrielli's volume

- [sourced] ASF, Gabbrielli, key volume of the Dieci di Balìa, vol. 1 (1863-64), Ilardi microfilm reel 58, Yale
  Dataverse doi:10.60600/YU/XKVOWE (CC0). Frame 58-25 = key 21 ("Victorius filius Petri" [heading read by eye,
  unverified], 1486, filze 36-37); frame 58-28 = key 24 ("Capponius Petrus", 1486, filza 37). Same rows as
  `targets/florence1429/gabbrielli_vol1_headings.tsv`.
- [measured, by eye on a 500 dpi crop] Key 21 is the key of the glossed Capponi letters (docs 6 and 13) and of doc 8
  (entry 2554). We had rebuilt that key from the period glosses on docs 3 and 6 before we saw key 21 (decode of doc 8
  on 14 Nov 2026; key 21 first seen 25 Nov 2026). Of our 37 valued signs, 25 have the same shape and value in key 21,
  3 the same letter with a finer value on our side, 1 cannot be compared (blot on the film) and 8 are ours only:
  25 + 3 + 1 + 8 = 37, no contradiction. On doc 8, 4,573 of 5,029 read sign tokens (90.9%) get the same letter from
  both keys.
- Our doc 8 decode scored 54.3% strict (591/1,088) with a separate judge, under our 65% line, so it was never filed.
  Its method is "key recovered from adjacent plaintext"; the key itself is not new, it is Gabbrielli key 21.
- [measured, not judged] Docs 10 and 12 (entries 2555, 2556) with key 24: 2,210 of 2,980 tokens (74.2%) get a value
  and the output runs into Italian; 0 of 200 shuffled-value keys reach its 4-gram score. No separate judge, no held-out
  test: a fit, not a reading. Doc 14 (entry 2557) does not read with key 24 (36.2% covered) or key 22.
- We checked our own filings on `main` for "ciphertext-only" wording about Capponi: there is none. Our only Capponi
  filing is the b169 backfill sweep (`research/sweep_2026-11-13_b169_backfill/`), which promoted leads 2554-2557 and
  makes no reading claim.

Suggested: `vetting.key_held` for 2554 = Gabbrielli key 21 (frame 58-25); for 2555-2556 = probably key 24
(frame 58-28), untested by a judge.
