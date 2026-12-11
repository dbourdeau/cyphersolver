# François van Aerssen to Johan van Oldenbarnevelt, Paris, 24 September and 30 October 1598

Status: in progress (maintainer review of 9 Dec 2026, round 27: the reading stands as read in part, but its gaps are still workable here; see « Remaining gaps » and « Escalation »).

Contributor's summary: read in part, with a 1598 key rebuilt from the contemporary decipherments of the same file and validated by a pre-registered
single measurement on reserved letters (S = 0.873, controls max 0.090, PASS; `key1598/MEASURE-1598.md`).
30 October: 116/166 cipher words certain (69.9%), 160/166 certain or probable (96.4%). 24 September: 19/22 certain, but too short
for the bar. The certainty rule is strict (see the reading files); most probable words hinge on a few homophones (k^ = pe/ri, 60 = u/us)
or on 1601 fallback values.

## Sources
- Nationaal Archief, 3.01.14 (Johan van Oldenbarnevelt), inv. 2016, 81 scans. The inventory title reads "1598 … september 3*, 11*,
  24 … oktober 2*, 9 (2 x), 20, 22, 30". An asterisk marks letters printed by Haak; the two letters here have none.
- 24 Sept.: scan 0046 holds five mixed lines; scan 0047 holds one code (21+). 30 Oct.: scan 0080 left (foot, plus a single 95 in
  mid-page), scan 0080 right (whole page) and scan 0081 (top nine lines); the letter is bound out of order (79-81, then 76-78).
  Images are linked, not reproduced:
  https://www.nationaalarchief.nl/onderzoeken/archief/3.01.14/invnr/%402016/file/NL-HaNA_3.01.14_2016_0080
- Identification, dating and first spot readings: Daniel Bourdeau, leads 4557 and 4558 (7 Dec. 2026).
- Key material: the contemporary decipherments of the letters of 7 June (list, scans 0007-0008), 14 July, 10 Aug. (and the worksheet,
  scan 0031), 11 Sept. and 9 Oct. 1598; test material: 13 and 19 June (list, scans 0015-0016). Map: `key1598/measure/CARTE-2016.tsv`.

## Transcription
Two passes by separate Claude agents; pass B did not see pass A. They agree on 457/463 tokens (98.7%) after notation mapping
(`transcription/agreement_A_B.txt`). Pass A was corrected from B in four places. Token files: `transcription/24sep1598_tokens.txt` and
`30oct1598_tokens.txt`; pass A with the 1601 values first applied: `transcription/pass_A_with_values.tsv`.

## Key
`key1598/KEY-1598.tsv`: 149 labels from 1,159 training pairs (majority value, alternatives attested ≥ 2), plus 50 labels falling back to
`../aerssen1601/key.tsv` (Feyseel Nur), marked `repli1601`. Same system as 1601 (syllabic nomenclator, numbers 1-109 with bars, crosses
and ticks, Latin and Greek signs); the 1598 values differ in part (e.g. 8 = la, 32 = va/ad, 60 = u/us, 34+ = Prince Maurice,
32+ = the States General, 42 = the Queen of England). Decode of both letters with the frozen key: `key1598/decode_1598.py`.
The first test of the unchanged 1601 key failed (scan 0031, S = 0.607): `measure/MEASURE.md`, kept as run.

## Reading
Files: `reading_30oct1598.md`, `reading_24sep1598.md`, English in `30oct1598_en.md` and `24sep1598_en.md`.
- 34+, unidentified before, is Prince Maurice (three training attestations; glossed "M." on 24 Sept.): Bouillon "attend [?advoeu] de
  M. le Prince Maurice" for his enterprises (30 Oct.) and he and Aerssen "attendons l'advis de M. le Prince Maurice" (24 Sept.).
- 30 Oct.: Monsieur de [?Balagny], who held the principality of [Cambray], was "à plat [?oublié] dans le traicté" (Vervins). He asks
  whether the States would own an attempt to surprise and defend a place, made with the King's tacit permission. Aerssen answers
  that the States are "tant desnuez" that they cannot "seconder de forces que des moiens", distrusts Balagny ("plus pour nous tromper
  et [?descouvrir] [?noz] [?desseins]") and hopes to "[?engager] le Roy [?par] [?connivence]".
- Open: 107' (contextually Cambrai), the start of passage ii, codes 62, 56, 57 and 2 62 (mm).

## Not the 1607 system
targets/aerssens1607 (Aerssen to Villeroy, 1607) is a homophonic letter cipher with a two-digit nomenclator (54 que, 22 la). Here
54 = so and 22 = i. The 1607 key does not apply.

## Prior work searched
- Haak, RGP 80: these two letters are not asterisked in the inventory title.
- Vreede, Lettres et négociations (1846): two archive.org OCR scans searched; no 24 Sept. or 30 Oct. letter.
- Repository targets and pull requests, searched 9 Dec. 2026: only aerssen1601 (#22) and aerssens1607 (#1441).
- Van Deventer II: not checked by us. The vetting reports only 29 May 1598 there.

## Scripts
The scripts are kept as they were run in the contributor's working folder, so their relative paths differ from this tree.
- `key1598/build_key.py`, `key1598/mesure_1598.py`, `key1598/decode_1598.py`: key build, frozen measurement, decode.
- `scripts/decode.py`, `scripts/compare_ab.py`, `scripts/count_reading.py`, `scripts/posthoc_0031.py`, `measure/mesure_0031.py`:
  first round (1601 key), kept as run.

## Maintainer review (9 Dec 2026, round 27: PR #1543)

- Re-checked here: the RFC 3161 tokens `RESERVATION-1598-digicert.tsr` (8 Dec 2026 23:31:41 GMT) and `PREREG-1598-digicert.tsr` (23:53:25 GMT), status granted (chain not re-verified); `PREREG-1598.sha256` and `RESERVATION.sha256` verify. The files frozen in `PREREG-1598.md` match their hashes (key, alias table, scripts, three training files, map, the 1601 key), **except the two agent instructions** `measure/CONSIGNE-ENTRAINEMENT.md` and `measure/CONSIGNE-TRANSCRIPTION-RESERVEE.md`, whose private paths were replaced by « <local path removed> » after freezing; this was not declared. The result file is not timestamped; « one run » rests on the contributor's record. The test was not run with `tools/holdout`.
- Recount of the reading files (cipher words inside ⟦⟧, `[?word]` and `[?]` and `[word]` counted as holes): 30 Oct. about 120 sure of 172 (0.70; the contributor's 116/166 splits elided words differently), 24 Sept. 20 of 23 (three holes: over the short-text floor of two). Both letters stay read in part.
- `decryption_30oct1598.txt` and `decryption_24sep1598.txt` added: the frozen key applied to the token files, unedited (425 and 38 tokens; 3 and 2 tokens without a value; 19 and 0 values from the 1601 fallback).
- **Relation to `aerssen1601`.** Same correspondence and same nomenclator: of the 107 labels that both the 1598 key (own values, not fallback) and Feyseel Nur's 1601 key carry, 65 have the same value, most of the rest give the 1598 value among the 1601 alternatives or differ in spelling only (`leroi` / `le Roy`), and about ten conflict (15^ ce/re, 38^ fe/fo, 53 go/vi, 56 t/to, 65 dho/su, T ne/lo, alpha les/ia, beta sa/ia, 9^ po/bo, 10 leroi/g). This looks like one key, read with errors or slightly revised between 1598 and 1601, not two systems. **Decision (maintainer coordinator, 9 Dec 2026, round 27): kept as its own folder, a linked 1598 issue of the `aerssen1601` nomenclator, not merged**: the roughly ten conflicting labels point to a re-issue or revision between 1598 and 1601, and neither folder is finished. To be revisited if a write-up of either needs it. `aerssens1607` (to Villeroy) is another cipher.
- Credit: Daniel Bourdeau's leads 4557 and 4558 predate the folder and no reading of these letters was known before them, so his credit is `new cipher` (was `identification`).
- Leads 4557 and 4558 are already withdrawn from the open count (`research/leads.json`) and are not in `catalogue.json`; nothing to remove.

## Remaining gaps

- 30 Oct. homophones k^ (pe/ri), 60 (u/us), 8 (la/f) and the words that depend on them - blocker: open-codes; the decipherment list for this letter (references a…ss) is not in inv. 2016, but more training pairs can still separate the values (see Escalation).
- 30 Oct. code 107' (Cambrai by context), the start of passage ii, codes 62, 56, 57 and passage mm - blocker: open-codes; not attested in the 1598 training pairs.
- Words resting on the 50 labels that fall back to the 1601 key - blocker: not-attempted; the reserved June letters (burnt as a test, now usable as training) and the letters printed by Haak (3 and 11 Sept., 2 Oct. 1598, asterisked in the inventory) can attest them.
- 24 Sept.: three holes in 23 cipher words - blocker: open-codes.

## Escalation

- [ ] siblings: the 1598 letters of inv. 2016 were mapped; the reserved letters of 13 and 19 June can now enter the training (a key extended after its test needs a new held-out passage); letters of 20 and 22 Oct. 1598 not examined for cipher; inv. 2017 (1599) not opened.
- [x] clear-pages: the contemporary interlinear glosses and lists of 7 June, 14 July, 10 Aug., 11 Sept. and 9 Oct. 1598 were used as training.
- [x] known-keys: Feyseel Nur's 1601 key (`aerssen1601`) tested unchanged on scan 0031 (S = 0.607, failed) and used as fallback; the 1607 key (`aerssens1607`) is another cipher.
- [ ] print: Haak RGP 80 prints the letters of 3 and 11 Sept. and 2 Oct. 1598; their printed texts were deliberately not used, and would give known plaintext for more labels. Van Deventer II not checked.
- [x] key-rebuild: 1598 key rebuilt from 1 159 token-piece pairs, frozen and tested once on reserved letters (S = 0.873, PASS).
- [ ] retry: re-run the open words of both letters with a key extended by the June letters and Haak's texts.

## Transcription doubts

- `lscript^` / `lscript` (30 Oct.) - read: lscript; checked: two passes (B blind), pass A corrected from B; image not re-checked here.
- `lscript` / `e`, two places (30 Oct.) - read: as pass A after reconciliation; checked: two passes, decode; image not re-checked here.
- `57` / `57^` (30 Oct.) - read: as reconciled; 57 is one of the open codes; checked: two passes; image not re-checked here.
- `8^` / `9^` (30 Oct.) - read: as reconciled; checked: two passes, decode; image not re-checked here.
- `55` / `55^` (30 Oct.) - read: as reconciled; checked: two passes; image not re-checked here.
- The Nationaal Archief images were not reachable from the maintainer's session (9 Dec 2026), so none of these was checked on the image by the maintainer; `transcription/agreement_A_B.txt` lists the six disagreements of the two passes.
