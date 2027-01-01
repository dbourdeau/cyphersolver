# charles1677 — notes

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (PR #1563), with Claude agents; lead: catalogue 454 (Daniel Bourdeau, Riksarkivet sweep).
Outcome (maintainer review, 9 Dec 2026, round 28): key recovered based on adjacent plaintext (the contemporary sheet);
read in part, 88 of 94 cipher words then, 87 of 93 (0.935) since 27 Dec 2026 (see Recount); every remaining hole is blocked from
outside (see Remaining gaps).

**Document.** Riksarkivet, Stockholm, Originaltraktater med främmande makter, Tyskland II (Kejsaren), Fredsfördrag med tillägg,
SE/RA/25.3/4/II/7/B, item b: full power of Charles XI for Bengt Oxenstierna and Johan Paulin Olivecrantz (spelt "Johannem Paulin Olive Krantz" in the
1677 power, "Johannis Paulin Olive Krantz" in 1676), Swedish plenipotentiaries at the congress of Nijmegen, "in castris Nostris
ad Nääs", 6 May 1677. Latin, 3 pages, sealed, signed *Carolus*, countersigned (hand not identified). Catalogue entry 454. Item a in the same folder is the clear full power of
12 April 1676 (Stockholm), which serves as a formula crib.

**Images.** Reproduction ordered from Riksarkivet by Brice Dudout, received 9 Dec 2026 (6 TIFF, 0001–0006: 0001 folder cover,
0002–0003 the 1676 power, 0004 left: a loose sheet; its date "6 Maij 1677" is in pencil, in a later hand (probably an archivist), not a date of the time; 0004 right and 0005: the 1677 power; 0006 back cover).
Original in the Swedish National Archives (Riksarkivet), SE/RA/25.3/4/II/7/B. No image is included in this tree.

**Cipher.** 444 numbered groups (1–3 figures, plus one written 1296) in nine passages inside the clear Latin, 169 distinct
groups (transcription_charles1677.tsv). Without the two groups 185.445 of P8a, which the sheet does not give, 442 groups and
168 distinct. The alignment, the validation and the group counts below are of 9 Dec 2026 and use 443: they took the clear
ampersand of P7 for a group 84. A syllabic nomenclator with homophones: single letters, two- and three-letter syllables (ss, st, chi, iu, idu, eui,
yri), many nulls. Large parts follow alphabetical order (200 m, 201 ma, 202 me, 203 mi, 204 mo, 207 n, 208 na, 209 ne, 210 ni,
211 no, 212 nu; 277 p, 278 pa, 279 pe, 283 po, 284 pr; 289 r, 290 ra, 291 re, 292 ri, 293 ro; 310 te, 311 ti, 312 to, 316 tu),
with homophones elsewhere in the range (e.g. a = 11, 42, 72, 137; e = 76, 110; u = 322, 342). No Swedish chancery key of the 1670s
is online (SE/RA/202 Chifferklaver not digitised), so the key was not checked against an archive key.

**Plaintext of the time.** The loose sheet (0004 left) gives the Latin of every passage, with the clear words of the document
underlined between them. The cipher follows the sheet letter by letter, including its odd spellings (Electi for Electum,
Wirtembarga Esitackae), except where noted in reading_charles1677.md (ac for et; the Lusatia/Marchia Sclavonica clause the sheet
skips; penitus; 185.445). Re-read on the image, the sheet's last line has "reducta speciali fœdere" (no -que); slip.txt and
slip_full.txt normalise it to "specialique", which is what the cipher has. The frozen validation files keep the normalised form.

**Method.** Transcription of the figures by an AI agent from full-resolution crops (sips), doubtful groups marked ?. Key built
by aligning the cipher on the sheet (scripts/em_align.py, scripts/em_full.py: dynamic programming with key costs and majority
re-estimation, starting from hand alignments of the opening lines). Pre-registered held-out test (validation/): table built on
v4.L01–L14 only; held-out = v5.L01–L02 and P2–P8 (156 groups, 222 letters of the sheet), chosen before any alignment
(HOLDOUT-CHOICE.md, RFC 3161 timestamp DigiCert 2026-12-09 07:01:53 GMT); PREREG frozen and timestamped 07:14:18 GMT; one run.
**Result: S = 0.581 (Levenshtein similarity), best of 200 shuffled keys 0.131 (mean 0.069); threshold 0.85 not met (FAIL).**
Cause: homophony; only 69 % of the held-out groups had been seen in training. Most misses are unseen groups; three training values were wrong or
incomplete in the held-out text (66 ca for c, 33 cri for c, 84 er for et; the last was the ampersand, not a key fault). The key does not pass the bar on its own. The class therefore
rests on the contemporary sheet: key recovered based on adjacent plaintext.

**Counts** (scripts/reading.py, alignment_full.tsv): 443 groups (P8a excluded); 345 groups carry a value seen at least twice, 63 a value seen
once, 28 nulls, 7 conflicts. Words: 44 sure, 39 probable, 4 restored, 6 unresolved, of 93.

**Prior art** (checked 9 Dec 2026): not on DECODE (search to run there: "Nijmegen", "Nimwegen", "Oxenstierna", "Olivecrantz",
"Karl XI"); no Cryptiana page; no Lasry item; no target or PR in this repository. Not checked: whether the 1677 power is
printed in clear in *Actes et mémoires des négociations de la paix de Nimègue* (1679–1680), and the copies in Bodleian, MS
Clarendon 110. Checked on 27 Dec 2026: Dumont, *Corps universel diplomatique* VII/1, prints with the Swedish–Imperial peace of
5 Feb 1679 the power of 12 April 1676, not this one.

**History.** In May 1677, at war with Denmark and Brandenburg and allied to France, Charles XI empowered his Nijmegen envoys to
treat with the Emperor and his allies. The cipher does not hide a plan for a separate peace: the same power says in clear that the
envoys may conclude "vel cum Omnibus conjunctim vel cum Singulis seorsim" (with all together or with each one separately; image
0005 right, AI reading). What is enciphered is every mention of the Emperor, with his full title, and the bases of the peace: the
laws of the Peace of Westphalia, Sweden's share and rights, and a special treaty to confirm it. The clear power of 12 April 1676
(0002–0003, AI reading, not checked by a person) names the Emperor in clear with a short title and has neither "solum", nor
Westphalia, nor a special treaty. "solum" (P2) is given by the sheet; with our key alone it is only probable.

validation/SHA256SUMS also covers em_align.py, align.py, slip.txt and slip_train.txt, which are in scripts/ (same bytes).

## Maintainer review (9 Dec 2026, round 28)

- key.tsv was applied to transcription_charles1677.tsv by an independent script: the output agrees with
  decryption_charles1677.txt line for line, and every passage builds its Latin clause in the clear frame.
- Read bar: the contributor's 0.98 counted the sheet's words plus the cipher's additions as read. Recounted here by words,
  with the holes the conventions require: the four words outside the sheet that rest on one group seen only once, valued
  from the printed style of Leopold I's title or from the order of the key (the second Superioris 353 up, Inferioris
  90 f, Sclavonicae 167 c, penitus 318 tu), P8a 185.445 (counted as one word, extent unknown) and the writer's slip in
  the first Superioris (179 for 279). 88 of 94 = 0.936: read in part. Words the sheet gives and the cipher spells letter
  for letter count as read even when a group occurs once: the sheet, not the key, is the evidence for them.
- The key was fitted to the passages it reads (there is no other text in this key), and the pre-registered held-out
  test failed (S 0.581, threshold 0.85; timestamps checked with `openssl ts`: 07:01:53 and 07:14:18 GMT). The class
  therefore rests on the sheet: key recovered based on adjacent plaintext.
- Prior art: catalogue 454 says not on DECODE and no decipherment noted; nothing in the repository. The printed
  *Actes et mémoires de la paix de Nimègue* and Dumont were not checked (contributor's note); a print of the power would
  give the clear text, not the key.
- No image is in the tree (a Riksarkivet reproduction ordered by Brice Dudout); the figures were not compared with
  the images here.
- English translation added (translation_charles1677.md); profile made valid (method and enum names).
- Statistical check (`docs/_validate.py`, la-letters model, validation.tsv from the alignment): pass (key -2.424 per
  letter, random keys at best -3.883, shuffled refits at best -2.527). It shows that the alignment is not chance; it
  does not replace the failed held-out test, because the key was fitted to the same text.

## Recount (27 Dec 2026)

- Down: Brice Dudout, given enlarged signs without the reading, saw a clear ampersand where the transcription had
  "84?" (P7, *partem & jura*). It is not a cipher group, so *et* leaves the count: 87 of 93. On the same sheet he read 316,
  not 318, in *penitus*; that word stays a hole. He answered 3 of 3 hidden controls correctly (16 Dec 2026, one reader; he also
  noted a stroke joined to the ampersand).
- *Superioris* and *Inferioris* of the Lusatia clause have period parallels in the same words and order
  (period_parallel.md). The contributor counts them as read: 89 of 93 = 0.957. The review of #4369 keeps them as holes, as in
  round 28: the prints settle what the clause says, but 353 and 90 stand once each and take their value from that same print,
  and the rule was written after the parallels were found. The count is 87 of 93 = 0.935, read in part.
- *Sclavonicae* has the same parallels but lacks a letter in the cipher, *penitus* has none, P8a is unread and the first
  *Superioris* is a writer's slip under a rebuilt key: with the two words above, six holes.
- `scripts/`, `validation/` and `validation.tsv` are left as they were on 9 Dec 2026. The failed held-out test stands.

## Count with the sheet (30 Dec 2026)

A second count beside the strict one, under the answer given on #4889: a word counts as read when it stands in a clear copy of
the same message. The strict count stays in `profile.json` until the maintainers decide.

| Count | Words read | Share |
|---|---|---|
| Strict, as in the profile | 87 of 93 | 0.935 |
| With the sheet | 88 of 93 | 0.946 |

Both are below 95 % (89 of 93). The rule was written and hashed before the count, but with the 87 of 93 and its six holes known.
Rule, script and word table: `evidence/count-2026-12-30/`.

- **Same message.** The sheet has the passages in the same order, with the clear words of the power underlined between them
  (*vel*, *vel*, *et Ejus*, *cum*, *tranquillitate*, *praesertim*, *reducenda*). It is not word for word the cipher: it has *et*
  for *ac*, and leaves out most of the Lusatia clause and *penitus*.
- **The word gained** is the first *Superioris*, spoilt by the slip 179 for 279. The sheet has "ac Superioris et Inferioris
  Silesiae" at that place.
- **Five holes stay:** the second *Superioris*, *Inferioris*, *Sclavonicae*, *penitus* and P8a. The sheet has none of them.
  Where the cipher has *Dominum Marchiae Sclavonicae* it has only *Schlavoniae*, which is another word.
- **`scripts/slip_full.txt` is not a transcription of the sheet**, although its first line says so. The contributor added the
  cipher's own *ac*, the Lusatia clause and *penitus* to it for the alignment (`slip_train.txt` has the first two). Only
  `slip.txt` follows the sheet, with *speciali* where it has *specialique*. Checked on the image by one AI reader.
- **Key alone:** `key.tsv` spells 83 of the 93 words letter for letter, 44 of them with values seen at least twice. Seven words of the
  strict 87 are not spelt in full by the key and rest on the sheet: *Carinthiae*, the *et* of *Esitackae*, *Imperii*,
  *consentanea*, *specialique*, *firmanda*, *stabiliendaque*. The statement above that the cipher spells the counted words
  letter for letter does not hold for them.
- **Seen on the way, not counted and not changed in the key:** the sheet writes *Blogoviae*, not *Burgoviae*. With 27 = b and
  223 = lo, line v4.L13 gives *b·lo·go·u·ia·e*, and v4.L11 *ha·b·s·bu·r·gi*. 223 then fits between 221 li and 224 lu, and the
  conflict on 27 goes. *Imperii* would lack its last i.

One AI reader; no person has checked this count.

## Transcription doubts

- 158 (v4.L05), first read 15θ - read: 158; checked: image (contributor, enlarged crop), decode (gives ge in Regem, as on the sheet); images not seen in the review.
- 208? (v5.L01, twice) - read: 208 (na); checked: image (contributor, marked ?), decode (Naonis, Salinarum, as on the sheet); images not seen in the review.
- v5.R03-05, sign read 84? before - read: &, an ampersand in clear; checked: image (reading sheet, 16 Dec 2026), decode (et jura, as on the sheet); settled.
- v5.R03-05, group of penitus read 318 before - read: 316 (tu); checked: image (same sheet), decode (between 312 to and 317 ty); settled.
- 1296? (v4.L11, written without a dot) - read: one group valued lan, probably two groups 129.6; checked: image (contributor, marked ?), decode (the lan of Landtgravium, as on the sheet); images not seen in the review.

## Remaining gaps

- The second Superioris (353) and Inferioris (90), outside the sheet (P1, v4.L13-14) - blocker: needs-physical-access; one group in each seen only once; the wording is settled by prints of 1676 and 1679 (period_parallel.md), the two values are not.
- Sclavonicae, outside the sheet (P1, v5.L01) - blocker: needs-physical-access; one group seen only once (167) and no a before the last e; the Swedish chancery key registers (Riksarkivet SE/RA/202, Chifferklaver) are not digitised.
- P7, penitus (316 tu, seen once) - blocker: needs-physical-access; not on the sheet; same key registers.
- P8a, 185.445 - blocker: needs-physical-access; not on the sheet, 445 occurs once; extent unknown.
- v4.L08, the first Superioris (179 for 279) - blocker: illegible; a writer's slip, clear on the image; the sheet gives the word.

## Escalation

- [x] siblings: item a of the same folder (the clear power of 12 April 1676) read as a formula crib; no other cipher in
  this key in the folder.
- [x] clear-pages: the loose sheet with the plaintext of every passage is the clear page, used.
- [x] known-keys: no Swedish chancery key of the 1670s is online (SE/RA/202 not digitised); none on DECODE.
- [x] print: Dumont VII/1 checked on 27 Dec 2026 (machine text): the power of 1677 is not with the peace of 5 Feb 1679, but
  the peace and the power of 1676 print the Lusatia clause (period_parallel.md). The *Actes et mémoires* were not opened.
- [x] key-rebuild: the key was rebuilt by EM alignment on the sheet; the partly alphabetical order supports 316 tu.
- [n/a] retry: no other text in this key survives here to give the single groups a second occurrence.
