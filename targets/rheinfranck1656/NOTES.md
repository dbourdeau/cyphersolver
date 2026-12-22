# rheinfranck1656: M. R. Rheinfranck (The Hague) to Resident Peder Charisius, 7 March and 4 April 1656 (catalogue #5502)

Status: not read (decoded, not read). Key recovered based on adjacent plaintext; key state partial.
The shift-per-word spelling alphabet (openers `6`, `33`, `34`) is recovered and mechanically decodes 9/9 contemporary glossed words on sibling leaf f444 (`48902534`) and 11/11 bare cipher words (101 numeric tokens) on f524 (`48902614`). Only 15 nomenclator codes are attested by the glosses on f444 (matching 4 of 14 code tokens on #5502 f522r-f523l and 1 of 43 code tokens on f524); the remaining 38 distinct nomenclator codes in #5502 and its 4 April postscript remain open pending the original key sheet ("die neue Ziffer").

## Archival Scope and Author Identification

- **Catalogue entry:** `#5502` (*Hague dispatch to the Resident, 7 March 1656, with unresolved numerical code groups*; signature previously noted as uncertain).
- **Archive:** Copenhagen, Rigsarkivet, Tyske Kancelli, Udenrigske Afdeling (TKUA), Speciel del, Nederlandene B.44 (1646-59), Arkivalieronline unit `261381`.
- **Author & Recipient (identified from f523r signature and f444 salutation):**
  - **Author:** **M. R. Rheinfranck** (*Mathaeus Rudolph Rheinfranck*, German Chancery secretary reporting from The Hague during Resident Peder Charisius's absence; signed `Hage den 7. Martij 1656. ... M. R. Rheinfranck` on image `523` right, API `48902613`).
  - **Recipient:** **Peder Charisius**, Danish Resident in The Hague (temporarily away; Rheinfranck routes his dispatches via *Hrn. Westerhoff* in Hamburg).
- **Documents transcribed and decoded here (both completely bare, zero contemporary glosses):**
  1. **`tkua_261381_f522r_f523l` (`#5502`, 7 March 1656):** images `522` right (API `48902612`, enclosing 5 numbered intelligence items, with cipher code `175;` in the final note) and `523` left (API `48902613`, 13 nomenclator code tokens across lines L03-L08; signed on `523` right). Total: **14 nomenclator tokens** (13 distinct; 4 tokens / 3 distinct codes decoded from f444 glosses: `54=Ambas:`, `91=Bever:` x2, `548=Pere`).
  2. **`tkua_261381_f524` (`Postscriptum vom 4. April 1656`):** image `524` (API `48902614`), immediately following `#5502` in the same bundle and same hand. Total: **11 bare spelled-out cipher words** (101 numeric tokens including openers, **11/11 = 100% decoded**) plus **43 nomenclator tokens** (31 distinct; 1 token decoded from f444 glosses: `526=Orlogschiff`).
- **Sibling crib witness (same unit, same hand):** image `444` right (API `48902534`), in which Rheinfranck explicitly announces the new cipher: *"Undt weil ich in demselben [mein juengstes packet vom 22. dieses], auch die neue Ziffer mit geschicket, glaube ich, Ewerer HochEdl: intention gemaess zu seyn, dass ich mich derselben dieses mahl undt ins kuenfftige, da es noetig gebrauchen moege."* Contemporary interlinear and marginal glosses on image `444` right decode 9 spelled-out words (all using opener `6;`) and 15 nomenclator codes (`44` to `785`), plus 4 letter-encoded numeric quantities (`q. pt.` = `48`, `a. mn.` = `24`, `a. qllll.` = `50000`, `a. plll.` = `4000`).

## Cryptographic System (`key.tsv`)

This is a **Danish Royal Chancery shift-per-word spelling cipher + alphabetical nomenclator**, belonging to the exact same structural family as Peder Vibe's 1651-1655 *"ny Alphabet"* (`targets/vibejuel1651/`):

1. **Shift-per-word spelling alphabet (`OPENER + BODY`):**
   - Base alphabet: 21 German letters `a b c d e f g h i k l m n o p q r s t u w` (1-based ranks `1..21`; `i=j`, `u=v`).
   - Each spelled-out word begins with an **opener** selecting a fixed additive shift `k`; every following body number `n` decodes to letter rank `n - k`:
     - **`6`** -> `k = 6` (`a=7 .. w=27`): verified on **9/9** contemporary glossed words on f444 (`directeurs`, `equipiren`, `brandenburg`, `furniret`, `werben`, `man`, `fond`, `winter`, `assistiren`) and **3/3** bare words on f524 (`briefe`, `wissen`, `mir`).
     - **`33`** -> `k = 4` (`a=5 .. w=25`): discovered on f524, decoding **7/7** bare German/Dutch words cleanly (`aufgehalten`, `scheepsmeter`, `eifer`, `ruckstand`, `notificiret`, `geltparat`, `auslaufen`).
     - **`34`** -> `k = 5` (`a=6 .. w=26`): discovered on f524, decoding **1/1** bare German word cleanly (`interesse`).
   - Note the historical cross-check on `scheepsmeter` (Dutch: "ship measurer"): on the clear right-hand page of `#5502` (`48902613` right), Rheinfranck reports explicitly about *"die bewusten schiffe alda mesen und brandtzeichnen zu lasen"* (having the ships measured and branded).
2. **Alphabetical German nomenclator (`44..795`):**
   - The 15 contemporary glosses on f444 confirm a strictly alphabetical one-part layout from A through T (`44 Adm.`, `54 Ambas:`, `91 Bever:`, `137 Churf.`, `154 Communication`, `348 Ihr Ho: M:`, `413 Kriegsvolck`, `526 Orlogschiff`, `548 Pere`, `670 Schweden`, `714 Sub:`, `716 Secors`, `743 Tract:`, `744 Tractaten`), followed by a supplementary/province section (`785 Holland`).
   - No unglossed nomenclator codes are guessed or inserted into `key.tsv`; all 38 unattested target codes remain explicitly marked `[?CODE]`.

## Verification and Statistical Check

- **Deterministic replay:** `python3 targets/rheinfranck1656/verify_replay.py` verifies 9/9 glossed words on f444 (`48902534`), 11/11 bare spelled-out words (101 tokens) + 1/43 nomenclator tokens on f524 (`48902614`), and 4/14 nomenclator tokens on f522r-f523l (`48902612-48902613`).
- **Statistical check (`docs/_validate.py` on `validation.tsv`):** tested on the 90 bare body-letter tokens of f524 (`48902614`) under `de-1640s`, coding each `(opener, number)` pair as an independent type (`33` types, `2.73` tokens/type). Reading score `-2.437` vs random keys `-5.749 +/- 0.542` (`max -4.36`, `z = 6.1`, `p = 0.005`, `n = 200`); shuffled refit `-2.483 +/- 0.08` (`z = 0.6`, verdict `underdetermined` because the generic validator treats all 33 `(opener, number)` pairs as unconstrained free parameters rather than a 3-parameter additive shift law). Reading score `-2.468` vs random keys `-5.678 +/- 0.513` (`max -4.306`, `z = 6.3`, `p = 0.005`, `n = 200`); shuffled refit `-2.597 +/- 0.139` (`z = 0.9`, verdict `underdetermined` because the generic validator treats all 34 `(opener, number)` pairs as unconstrained free parameters rather than a 3-parameter additive shift law). Because all 11 words of f524 were inspected during key discovery, no blind held-out score is claimed.

## Transcription doubts

Two independent AI reader sessions (Reader A and Reader B, with no access to `48902534` or the shift rule) transcribed `48902612`, `48902613`, and `48902614` blind from full-resolution Arkivalieronline crops (`155/157` numeric tokens agreed on first pass, `98.7%`). No human eye-check was performed.

- `3[3/5]7en` (f523l L07) - read: `337en`; checked: image, transcription; Reader A flagged `[3/5]` while Reader B read `337en` cleanly; full-zoom inspection confirms two open-left double-lobed `3`s (unlike the flat top-barred `5`s on the same page).
- `58[1/t/l/2]irung` (f524 L04) - read: `581irung`; checked: image, transcription; Reader A saw a single upright stroke linked into `i` (`58[1/t/l/2]irung`), Reader B read `58tirung`; recorded as `[581]irung` in `transcription_ps_1656_04_04.txt`, noting the third character is visually uncertain between digit `1` and letter `t`.
- `[21/U].` (f524 L07) - read: `21`; checked: image, decode, transcription; Reader A read capital `U.`, Reader B independently flagged `[21/U].` noting a narrow cursive `2` ligatured into `1`; under shift `k=4` (`33`), `21` decodes to `r`, completing Dutch `scheepsmeter` ("ship measurer", matching the clear-text ship-measuring business on f523r).
- `[crossed-out]` (f524 L05, between `300;` and `Verstanden,`) - read: illegible; checked: image, transcription; a short word of 3-4 characters heavily cancelled in dark ink.

## Remaining gaps

- 10 unglossed nomenclator codes in #5502 f522r-f523l (`119`, `175`, `193`, `250`, `337`, `467`, `500`, `566`, `662`, `702`) - blocker: needs-physical-access; only 15 codes are glossed on f444, and Rheinfranck's enclosed "neue Ziffer" key sheet is absent from Arkivalieronline unit `261381` (frames `415-633` checked).
- 30 unglossed nomenclator codes in f524 Postscriptum (`90`, `119`, `152`, `175`, `197`, `198`, `210`, `218`, `233`, `242`, `275`, `299`, `300`, `313`, `342`, `371`, `465`, `499`, `559`, `580`, `581`, `634`, `640`, `646`, `676`, `701`, `703`, `705`, `731`, `795`) - blocker: needs-physical-access; requires the original 1656 key sheet in Rigsarkivet TKUA Chiffernoegler or further glossed dispatches from Rheinfranck.
- 1 heavily crossed-out clear/cipher word on f524 L05 - blocker: illegible; overwritten with dense cancellation loops.

## Escalation

- [x] siblings: inspected Arkivalieronline unit `261381` frames `415-633` (219 full-size scans, covering April 1655 to the end of box B.44) plus 12 sampled spreads of sister unit `261383` (1657-1659); found the glossed opening letter f444 (`48902534`) and the bare 4 April 1656 postscript f524 (`48902614`), confirmed no other Rheinfranck cipher leaves or key sheet are present in frames `415-633`.
- [x] clear-pages: read surrounding clear German/Dutch prose of f444, f522r, f523l-r, and f524, establishing author (`M. R. Rheinfranck`), recipient (`Peder Charisius`), dispatch date (`7 March 1656` + `4 April 1656`), and historical context (Dutch naval preparations, ship-measuring, and States General embassies to Denmark and Sweden).
- [x] known-keys: compared against `targets/vibejuel1651/` (same Danish Royal Chancery shift-per-word opener+body design, different opener table and German vs Danish nomenclator), `targets/charisius1655/` (unit `261381` f441, different graphic-sign cipher), and the Dutch Estates key on `261381` f442-f443 (`48902532-48902533`, different key).
- [x] print: searched web and Danish archival bibliographies (*Danske Magazin*, TKUA finding aids) for printed editions of Mathaeus Rudolph Rheinfranck's 1656 Hague dispatches; none found.
- [x] key-rebuild: recovered all three shift-per-word openers (`6`, `33`, `34`) and all 15 glossed nomenclator entries from f444; remaining 38 nomenclator codes cannot be verified without the key sheet or more glossed letters.
- [x] retry: re-checked all doubtful digits at high zoom (`337en`, `581irung`, `21` in `scheepsmeter`).
- [ ] archives: physical or un-digitised Rigsarkivet TKUA *Chiffernoegler* volumes and unit `261381` frames `1-414` (1646-early 1655, predating the "neue Ziffer") were not inspected for a loose misfiled copy of Rheinfranck's key sheet.
