# mazzini1859_lugano: Mazzini's cipher postscript of [Nov] 1859, Edizione Nazionale vol. 65 p. 216 (document v65p216)

Status: in progress (submitted by pull request for review; no write-up made here)

AI work (Claude, Anthropic), directed by Malcolm McBratney (Brisbane). The checks were done with AI tools and no person
checked each record by hand. A lead, not a claim of a full reading.

## Bottom line
- Vol. 65 (Epistolario XXXVIII) of the Edizione Nazionale of Mazzini's writings prints, at the end of a letter of late 1859
  (p. 216, "Indirizzi. se non li aveste."), a 76-token number cipher (14 line numerals + 62 letter positions) with no
  editors' reading.
- The system is Mazzini's verse book cipher: Roman numeral = line of a key poem, Arabic number = letter position in that
  line. The key is Dante, Inferno I lines 1-13. The key text is NOT our discovery: the editors' footnote on p. 192 of the
  same volume reports Valeggia's statement that the key of another 1859 letter "era nei primi otto versi dell'Inferno"
  (quoted in PRIOR_ART.md from the page image). What is ours: applying it to the bare p. 216 passage, the census that found
  it, and the tests below.
- First pass (figure of record, Gutenberg text of Inferno I as is): 33 of 62 letters read = 0.532, UNDER our own 65% line.
  On that measure the reading of record fails. Read: "Mariana Simoni [...] Zappa, Caterina Bro[...]".
- Secondary (key v1.1, two verses emended from the held-out passage, so not a test): 52 of 62 = 0.839: "Mariana Simoni,
  Luig[?ia] Zappa, Caterina Broggi, Maria Fraschi[?na] — [...] — tutti luga[?no] etc." The same names are printed in clear
  elsewhere in vol. 65 as addresses at Lugano.
- State filed: "decoded, not read" (profile.json), by our own 65% rule and because docs/_check_reading.py scores the
  reading 0.444 clean share, "not a reading". The maintainers may judge otherwise.

## The document
- Source: Scritti editi ed inediti di Giuseppe Mazzini (Edizione Nazionale), vol. 65 = Epistolario vol. XXXVIII (1859),
  Imola: Cooperativa tipografico-editrice P. Galeati, [1933 per the volume's OCR; INCOMPLETE: title-page year not read
  from the image], p. 216. Internet Archive item scrittieditiedin65mazz, leaf n231 (IMAGE_ACCESS.md).
- Letter from Giuseppe Mazzini, 1859, unnumbered end of a letter signed "Giuseppe"; the clear text mentions the meeting of
  30 October, D[olfi] and Bol[ogna]. Recipient not identified here [unverified].
- Clear words inside the passage: "tutti" and "etc." Dashes in the print divide the cipher into four words.

## System and key
- Verse book cipher, Mazzini's own description: vol. 65 p. 284 (two strophes of Manzoni's hymn; "martedì" = 1. 27. 5. 10. 9.
  4. 3. 18). The key line persists across words until a new Roman numeral.
- Key v1.0 (figure of record): key_v1_0_gutenberg1012.txt, Inferno I 1-13 as printed in Project Gutenberg ebook 1012
  (file lines 45-61 of the ebook text, sha256 568035b4...c0c1c6 of the downloaded file), letters only, accents stripped.
  key.tsv lists every cell with the tokens that use it.
- How the key was identified: p. 192 words 1-2 ("moto", "in" per the editors' footnote) fit line 1 "Nel mezzo del cammin di
  nostra vita" (6/6 constraints; best window in the whole Commedia, 6 against a next best of 4). The editors' footnote then
  names the Inferno. The footnote says "primi otto versi"; p. 216 uses lines up to XIII.
- Key v1.1 (secondary): key_v1_1_emended_secondary.txt, two changes, listed in emendations_v1_1.md:
  1. Inferno I.5 "esta" -> "questa" (line grows from 30 to 32 letters).
  2. Inferno I.7 "Tant'" -> "Tanto" (26 to 27 letters).
  Both were inferred from the held-out p. 192 passage after the first pass, so the held-out score under v1.1 is not a test.
  Line 8 (p. 192 "Bologna" = VIII.14.1.21.3.8) fits no spelling tried and is left as is.

## Freeze, decode, files
- Transcriptions and key frozen and stamped before any scored decode: FREEZE_v1_0.md, timestamps/s4_keyfreeze (2026-12-11
  19:12:55 UTC). Decode stamped at 19:13:51 UTC (timestamps/s5_decode).
- Disclosures: (a) vol. 65 was seen in the census dry run, so p. 216 is not unseen data; (b) before the freeze the last four
  groups (V. 9. 2. 17. 6) were looked up under line 5 while checking line lengths (4 of 76 tokens glimpsed); (c)
  decryption_v65p216_v1_1_secondary.txt is not in the s6_emend manifest; its first stamp is the stamp of this folder
  (stamps/). It re-runs byte-identical from the frozen decoder (timestamps/s11_ledger_align/BARE_v1_1_rerun.txt).
- One decode: decryption_v65p216.txt (first pass, figure of record). Decoder: decode.py (standard library). Re-run on
  12 Dec 2026: all three outputs byte-identical to the stamped ones.

Reproduce:
```
python3 -I decode.py bare key_v1_0_gutenberg1012.txt transcription_v65p216.txt bigram_train_vol63.txt
python3 -I decode.py heldout key_v1_0_gutenberg1012.txt heldout/transcription_v65p192.tsv
python3 -I decode.py bare key_v1_1_emended_secondary.txt transcription_v65p216.txt bigram_train_vol63.txt
python3 -I scripts/ledger.py decode.py key_v1_0_gutenberg1012.txt key_v1_1_emended_secondary.txt transcription_v65p216.txt
python3 -I scripts/align_blind.py transcription_v65p216.txt heldout/transcription_v65p192.tsv timestamps/blindread/READING_blind.txt
```

## Per-letter figures (ledger_v65p216.tsv; S = first pass, E = emended key v1.1, N = no reading)
| word | groups | S | E | N |
|---|---|---|---|---|
| 1 marianasimoni[luig?]zappacaterinabro | 34 | 29 | 4 | 1 |
| 2 [ggimariafras]chi[ccv] | 18 | 4 | 11 | 3 |
| 3 itdrri | 6 | 0 | 0 | 6 |
| 4 (tutti) [luga] | 4 | 0 | 4 | 0 |
| total | 62 | 33 | 19 | 10 |

Arithmetic: 29+4+0+0 = 33; 4+11+0+4 = 19; 1+3+6+0 = 10; 33+19+10 = 62. First pass 33/62 = 0.532 (fails the 65% line).
Secondary 52/62 = 0.839 (not a test). Words: first pass 4/10 whole words, secondary 6/10.
The earlier summary (timestamps/s8_result/RESULT_v1_0.md) said "14 of 62 letters unread": that was 62 minus the 48 letters
used in the clear-name comparison, not a count of holes. The ledger above replaces it.

## Verification and controls
Verification steps for v65p216 (all AI; no person):
1. Held-out test of the key on p. 192 (heldout/): words 3-16 of the editors' reading, key built from words 1-2 only.
   60/86 letters = 0.698, over the 65% line. Key shuffles: 0/5,000 >= real at seed 20261112 (best 30/86) and 0/5,000 at
   seed 7 (best 31/86). Shuffled ciphertext: 0/5,000 at both seeds (best 46/86). Rank 1 in all four.
   (heldout/decryption_v65p192_controls.txt)
2. Bare decode p. 216, mean letter-bigram log10 probability (model trained on the OCR of vol. 63, bigram_train_vol63.txt):
   real -1.1517. Key shuffles >= real: 2/5,000 (seed 20261112), 1/5,000 (seed 7). Shuffled ciphertext >= real: 5/5,000
   and 0/5,000. Ranks 3, 2, 6, 1, each better than 99.8%, which meets the pre-set bar (beat >= 99% of each shuffle set at
   both seeds). It is not 0/5,000 in every set: the skill's stricter "0/5,000" line is NOT met for p. 216.
   (decryption_v65p216.txt)
3. Comparison with the names printed in clear in vol. 65 (made after the decode: a check, not a blind test): v1.0 36/48,
   v1.1 47/48 (compare_names_v1_0.txt).
4. Second transcription by an isolated agent from the page images only, no key or decode (timestamps/blindread/):
   p. 216 76/76 cipher tokens agree (78/78 counting "tutti" and "etc."), with 4 tokens marked doubtful by the second reader.
   p. 192 109/109 agree, but that reading is NOT blind: the editors' footnote with the plain text is on the same image.
   (alignment_blind_v1_0.txt)
No human check has been made (HUMAN_CHECK.md not written).

## Transcription doubts
- VII. (p. 216 printed line 4) - read: VII; checked: image (second reader), decode; middle stroke broken type; VII gives "maria" under v1.1, VI would not.
- 2· (p. 216 line 4 end) - read: 2.; checked: image (second reader); raised dot taken as a full stop.
- 1. 1.13. (p. 216 line 5) - read: 1. 1. 13.; checked: image (second reader), decode; set tight with no space; decodes "c v" where "na" is expected: possibly a mis-set group. Unresolved, kept as a hole.
- p. 192 doubts (I.16.1 first numeral, "15,16", "1,23", "11" vs II, "20" scratch): read as in heldout/transcription_v65p192.tsv; checked: image (second reader, not blind); all agree with the editors' reading where it decodes.
- VDLIII w01 `V. 9. 3. 17. 2` - read: leg[a]; checked: image (n341), decode; clean print; V.2 gives u, the word needs a (V.6); marked, not changed.
- VDLIII w05 `VII. 16. 16. 20. 18. I. 3. 8.` - read: [p]opolo; checked: image (n342), decode; clean print; the first 16 gives o, popolo needs 15; marked, not changed.
- VDLIII w11 `V. 9. 19. 9.` - read: hole; checked: image (n343), decode; gives lil, no word.
- VDLIII w14 `VIII. 15. 21. 17. 7. 4. 22. 23. 2.` - read: hole; checked: image (n346), decode; gives lierevia; libreria would need two changes; not read.

## Census (moved to research/mazzini_epistolario_census_2026-12/)
This census is not part of the target. It was moved to `research/mazzini_epistolario_census_2026-12/` (with the stage copies timestamps/s1_freeze and s2_census) by the maintainers; its 20 bare L-band Mazzini passages are leads, not part of this target. Paths below are relative to that folder.
Automated census of numeric cipher passages in the 57 Epistolario volumes on archive.org (method frozen before download:
census/DESIGN_v1_0.md, census/census.py, census/summarise.py). Figure of record (automated pass): 476 rows, 429 unique,
253 BARE (S 156, M 71, L 26), 8 NOTE, 168 INLINE (census/SUMMARY_auto_v1_0.txt). Positive controls 3/3
(census/CONTROLS_v1_0.md). AI review of the 26 L-band (40+ groups) BARE passages: 26/26 real cipher; after merges and
removals, 20 bare L-band Mazzini letters plus one non-Mazzini passage (census/REVIEW_L_BAND_v1_0.md, arithmetic there).
The M and S bands were not reviewed one by one; volumes not on archive.org are not covered.

## Key text from Mazzini's own Dante (William L. L. Williams V, 15 Dec 2026)

Google Gemini proposed replacing the Gutenberg text of Inferno I with a « 19th-century » text without naming an edition. We
looked instead for the edition Mazzini himself had: *La Commedia di Dante Allighieri illustrata da Ugo Foscolo*,
completed and published by Mazzini (Londra: P. Rolandi, 1842-43). Inferno I is in the volume on the Internet Archive as
`bub_gb_XUxSEmz49rkC` (PDF pp. 14-17, text pp. 1-4). Its lines 1-13 are in `key_v2_mazzini1842.txt`. They differ from
Gemini's text at I.4 (Ah), I.9 (ch' io v' ho), I.10 (I non so ben ridir, com' io v' entrai) and I.11 (in su quel punto).
None of these lines is used on p. 216. At I.7 the edition prints « Tanta e amara », but p. 216 does not use that letter.

- **Bare p. 216** (`decryption_v65p216_v2_mazzini1842.txt`): `marianasimoniluigtzappacaterinabro | ggimariafraschiccv |
  gnerri | (tutti) luga (etc.)`, 58 of 62 letters, matching Mariana Simoni, Luigi[a] Zappa, Caterina Broggi, Maria
  Fraschi[na], Gnerri, Luga[no]. « Gnerri » is the married name of Maria Fraschina (Atto Vannucci, *I martiri della libertà
  italiana*, 1880 printing, vol. III p. 111, in the section on the Milan imprisonments: « la Contessa Maria Fraschina,
  vedova Gnerri, di Cremona »; Internet Archive `imartiridellali00foregoog`, leaf n120 (file _0121); the index of the
  same volume lists « Fraschina Maria, Vedova Gnorri [OCR], III, 111 »; the clear address « all'ordine della Sig. Maria Fraschina Gnerri » is on vol. 65 p. 327, letter VDLIII,
  checked on the page image n342 on 17 Dec 2026; see « Sibling letter VDLIII » below). The edition was chosen for its
  provenance, not for the fit. It was the only printed edition opened for this step (besides the Gutenberg text of v1.0
  and Gemini's unnamed text); it was not chosen blind, because v1.1 had already shown which readings of lines 8 and 13
  fit p. 192 and p. 216.
- **Held-out p. 192** (`heldout/decryption_v65p192_v2_mazzini1842.txt`): 71 of 86 = 0.826 (v1.0 60/86). 0 of 5,000 key
  shuffles and 0 of 5,000 ciphertext shuffles at seeds 20261112 and 7.
- **Blind check** (sheet MF, `williams_blindcheck_20261215/`; key stored with its SHA-256 before the sheet went out):
  William L. L. Williams V read the boxed words on the 1842 page, 5/5. They were « Questa » (I.5), « rinova » (I.6),
  « Tanta » (I.7), « ch' ivi » (I.8) and « ch' io » (I.13). The other six items on the sheet are for fec1955.
- **Remaining misses.** V.5 gives t where Luigi or Luigia needs i or a. « 7. 1. 1.13. » gives ccv where Fraschina needs
  na. Unapplied lead: if the middle « 1. » stood for Roman I (line 1), the group would read I.1 = n, I.13 = a, so
  « fraschina » exactly. But on the scan of the 1933 print (archive.org scrittieditiedin65mazz, n231) that sign is a
  digit 1 (flagged top), unlike the Roman I. (serifed both sides) elsewhere on the page. Only Mazzini's autograph can
  settle it, so nothing is changed here.
- **State:** left as filed by the contributor, for the maintainers to judge (58/62 = 0.935 letters).

## Remaining gaps
- Letters 53-58 "itdrri" (XIII.26.29.17, VIII.5.7.21): unread under keys v1.0 and v1.1; key v2 (Mazzini's 1842 Dante) gives "gnerri", and the clear text of VDLIII p. 327 names « Maria Fraschina Gnerri » at Lugano. Open only for the figure of record (v1.0), which the maintainers decide.
- Letters 50-52 "ccv" (III.1.1.13): possibly a mis-set group in the print. Blocker: illegible (the autograph is needed).
- The edition of Dante: identified as Mazzini's own (Londra: Rolandi, 1842), key v2, checked blind on the page (sheet MF); it also reads VDLIII (below). v1.1 stays an inference.
- VDLIII w11 `V. 9. 19. 9.` (lil) and w14 (lierevia, two changes from "libreria"): not read. Blocker: needs-physical-access (the autograph in the Archivio di Stato di Firenze).
- Recipient of the letter not identified here.

## Escalation
- Done: key identified from the editors' note and tested on the held-out p. 192; blind second transcription of p. 216; clear-text names checked.
- Done 15 Dec 2026: a nineteenth-century printed Inferno, Mazzini's own 1842 edition (key v2), read blind on the page.
- Done 17 Dec 2026: siblings, the bare passages in letter VDLIII (vol. 65 pp. 326-331) decoded with key v2 unchanged, 12/16 words; its clear text names Maria Fraschina Gnerri (p. 327).
- Not done: the autographs (p. 216: not located; VDLIII: Archivio di Stato di Firenze); the other bare L-band passages.

## Prior art
PRIOR_ART.md: CLEAR as far as checked (DECODE 0 records for Mazzini and for Lugano, with a working positive control;
Cyphersolver 0 issues and 0 PRs on Mazzini). Gaps: HathiTrust and Google Books phrase searches, the Domus Mazziniana catalogue.

## Stamps
timestamps/<stage>/stamps/ hold each stage's MANIFEST.sha256, RFC 3161 replies (Sectigo: HTTP 200 each time; FreeTSA:
HTTP 500 each time, so its .tsr files were error bodies and were removed by the maintainers) and OpenTimestamps proofs (submitted, pending). stamps/ at the top
stamps this folder as filed. List in TIMESTAMPS.md.

## Sibling letter VDLIII (Claude Opus 5.5 for William L. L. Williams V, 17 Dec 2026)

Letter VDLIII, « Agli Amici di Toscana », [Lugano], 14 December [1859], vol. 65 pp. 326-331 (first printed by C. Cecchini,
Arch. Stor. Ital.; autograph in the Archivio di Stato di Firenze), has 16 cipher words in the same verse-index system. They
were transcribed from the page images (n341-n344, n346; transcription_v65p326.txt) and decoded with key v2 unchanged
(decryption_v65p326_v2_mazzini1842.txt). Nothing in the key was fitted to this letter.

- Read: 12 of 16 with nothing changed: lomb., bol., ven., roma, lug., gr., leg., fir., mazz., bert., schabelitz, zurich.
  Two more with one value marked: leg[a] (V.2 u for a) and [p]opolo (VII.16 o for p). Two not read: w11 lil, w14 lierevia.
- Clear-text proof of p. 216: beside w07 (LUG.) the letter says in clear « all'ordine della Sig. Maria Fraschina Gnerri »
  (p. 327, image n342). This is the woman whose name p. 216 gives as « maria fraschi[ccv] gnerri ... luga » under the
  same key, so the cipher reading of the address list is confirmed by Mazzini's own clear words.
- What it says: the League is spreading in Lombardy, Bologna and among the Venetians; the quarterly password from December
  is « popolo — Roma »; money goes to Lugano to the order of Maria Fraschina Gnerri; the League's first care is a Fund; a
  traveller passing through Florence may draw on it; Mazz[oni] can run the weekly bulletin; Mazzini's next letter goes to
  « Bert. », and replies go to Schabelitz in Zurich under cover to De Boni. Reading: reading_v65p326.md; English:
  translation_v65p326.md.
- Control: the 12 clean words come from a key fixed before this letter was opened; a word list was not used.
- Doubts: w01 `V. 9. 3. 17. 2` and w05 `VII. 16. 16. ...` are clean print; each has one number one off from the word the
  clear text needs. Not changed; marked.

### VDLIII word by word
- w01 `V. 9. 3. 17. 2` key legu: V.2 gives u where "lega" needs a (V.6); marked change [a].
- w05 `VII. 16. 16. 20. 18. I. 3. 8.` key oopolo: the first VII.16 gives o where "popolo" needs p (VII.15); marked change [p]. The password pair is "popolo — Roma".
- w07 `V. 9. 2. 17.` lug: the clear text beside it names "Maria Fraschina Gnerri", the name read on p. 216 under the same key.
- w11 `V. 9. 19. 9.` key lil: not read (a district bordering the Roman provinces is meant; no Tuscan name fits).
- w12 `I. 4. 13. 6. 7.` mazz.: probably Giuseppe Mazzoni of Prato, Tuscan democrat; the expansion is ours.
- w13 `VIII. 16. 17. 5. 6.` bert.: an address name; probably Bertani, not proved.
- w14 `VIII. 15. 21. 17. 7. 4. 22. 23. 2.` key lierevia: "libreria" would need VIII.16 for 17 and an r for 22, two changes; not read.
- w15, w16: Schabelitz — Zurich: J. Schabelitz, the Zürich publisher and bookseller of the exiles.
