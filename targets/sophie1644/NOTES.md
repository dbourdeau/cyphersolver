# Landgravine Sophie Eleonore of Hesse-Darmstadt to Landgrave Ludwig VI (`HStAD, D 4, 245/1`, `1649`)

Status: in progress. Layer 2 (the inline letter cipher, 37 words in four letters) is read with a one-to-one key rebuilt by Luca Müller with Claude (issue #2097, 13 Dec 2026); Layer 1 (107 graphic person signs, 17 types after the corrections of 14 Dec 2026) is unread, and no key sheet has been found. First transcription, symbol atlas and archival key hunt by `impossiblebearclaw` (11 Dec 2026). `outcome.class: "read in part"` in `profile.json`.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue `#2028` (`sophie1644`).

## Layer 2: the inline letter cipher (key rebuilt 13 Dec 2026, issue #2097)
Luca Müller (`luca43`), working with Claude (he names the model Fable 5.2), re-read the Layer-2 words from the frames and rebuilt the key from the ciphertext. The first transcription's Layer-2 tokens differ from the frames in nearly every word (for example frame 015 line 5 reads `ukz wgk zu wgſ ek ...` where the first transcription has `uer Wgk u Wß dk ...`), which is why PR #2027's control study on those tokens found no one-to-one substitution. The Layer-2 tokens in `cipher_tokens.txt` and `transcription.txt` are now the contributor's readings of the frames (`letter_cipher.tsv`); the graphic signs and the clear Kurrent text are unchanged.

The key is a one-to-one substitution in Latin letters, 18 letters (`decode_layer2.py` replays it):

```
plain    a b c d e g h i l m n o r s t u/v w y
cipher   g l d z i b c e f h k m y s t u   w ÿ
```
Not attested: plain f, k, p, q, x, z. Shape: e and i change places; s, t, u, w, y stand for themselves; a>g>b>l>f, o>m>h>c>d>z, n>k and r>y run in chains. No key sheet was used.

Reading (letter, frame; clear Kurrent context in square brackets is the contributor's provisional reading):
- L03, 20 Feb 1649, frame 015, lines 5-7: `ukz wgk zu wgſ ek uiytyguik sdcyielst. sm. fib iek. wibik wgs zu hey hik edc zyguss kedct, ſtiz liÿ zey` = und wan du was in vertrauen schreibst so leg ein wegen was du mir men ich drauss nicht sted bey dir (21 words).
- L04, 22 Feb 1649, frame 021 p.2: `zik ciuygt sdcwiy` = den heurat schwer; `luffik` = bullen; `weyzikliyb` = Wirdenberg (5 words).
- L02, 7 Feb 1649, frame 020: `ciyyk` = herrn, `lKuziK` = bnuden (perhaps bruder), `keykliyb` = Nirnberg (3 words; an unread sign `ɔ` stands between the first two).
- L05, 30 Jul 1649, frame 023 p.2: `wgſ zes ciyy ug-tiy ilik ek buzik cuhmy` = was dis herr va-ter eben in guden humor (8 words).
- L01 (frame 016) has no letter cipher.
- Counts: 37 words, 160 letters, all with a value (`decode_layer2.py`). The spelling is Saxon (d for t: guden, sted, Wirdenberg; i for u-umlaut: Nirnberg).

Evidence: one 18-letter table reads all 37 words as German with no exception, two place names that read in no other way, long words that fit their sentences (vertrauen, schreibst, va-ter across a line break). The weak letters are m and o (humor, so, mir, men), l (leg, bullen) and y (bey). Doubtful words: `hik` = men (letters clear, sense not), `luffik` = bullen (buhlen?), `lKuziK` = bnuden (the clear text asks for bruder; r should be y: slip or second form). The method for the key is recorded as the contributor states it ("from the ciphertext alone"); he also read the clear German around the cipher, and whether that fixed any of m, o, l, y before the words fitted was asked in the issue (open).

## Second sign check and six corrections (issue #2284, 14 Dec 2026)
Jason Yao (`yao`, issue #2284, one reader of unstated kind; the maintainers' review treated it as one AI reader's check) compared frames 015, 016, 020, 021 and 023 with the files at 400-800% after PR #2248, and screened all 5 frames of `HStAD, D 4, Nr. 245/3` (1654 correspondence; his report: clear Kurrent, no cipher, no key sheet) and the boundary frames 001-002 and 020-021 of `D 4, Nr. 245/2` (clear Kurrent, no key). Those screenings were not repeated by us. He reports Luca Müller's 18-letter key confirmed at sign level, and the 2-shaped glyph inside the cipher words to be a tailed Latin z (= d), not the numeral 2. His replay script and crops are attached to the issue, not held here (the Arcinsys scans stay outside the repository; `frames.tsv` carries the URLs and hashes).

Six discrepancies between the files and the scans, applied on 14 Dec 2026 to `transcription.txt`, `cipher_tokens.txt`, `SIGN-MAP.tsv`, `reading.md`, `translation.md` and `letter_cipher.tsv`:
- D1 (L03, frame 015 l. 7): after `zey` stands `;i`, the sign 8 (SYM_14, +1 token), `grüßt` (or `wünscht`), SYM_09 and `beide E. Lbd., befehle E. Lbd. in Gottes schutz`; the first transcription had `{Trost} SYM_09 {[beide] [gute] [tochter] ...}`. Probable; crop not opened by us.
- D2 (L04, frame 021 l. 5): the sign before `luffik` is the abbreviation `dz` (das), not SYM_13 (-1 token); the clear text after it is read `woll erkant`. Crop opened by the maintainers' reviewer: a Kurrent `dz` is visible. This closes the open point of 13 Dec on that sign.
- D3 (L04, frame 021 l. 7-8): a standalone capital F right of the seal ring is the subject of `hatt ein duell`, and line 8 has `h: v.` (Herrn von) before `weyzikliyb`. The F is a new sign, SYM_17 (+1 token). Crop opened by the reviewer: F and `h: v.` are clear. The contributor also reads `gehalten, hatt den gestochen` for our bracketed `[gehalten] [hatt] [der] [gestech]`: not applied, not checked.
- D4 (L02, frame 020_L l. 9): the same capital F stands after `keykliyb` (SYM_17, second attestation); it is the "bold F-shaped sign" left unread on 13 Dec, and not a letter of the word. Crop not opened by us.
- D5 (L05, frame 023 p. 2 l. 3-4): the Kurrent words before `wgſ,` are `ist hir bey.`, not `ist [vieles]`. Crop not opened by us.
- D6 (L02, frame 020_R last lines): the cipher word is written `lKuziK.` with a full stop. He reads `ɔ lKuziK` as `[ɔ] Brudern` with the second K an anticipation of the final K for y; the word has 6 signs, so the form that fits is `bruden`, not `brudern`. Probable only; the sign `ɔ` stays unread (he suggests a marginal bracket or a reversed SYM_10 hook). Crop not opened by us.

Counts after the changes (`python docs/_check_profile.py --measure cipher_tokens.txt`): 145 tokens, 52 distinct; 107 graphic tokens in 17 types (SYM_13 8, SYM_14 6, SYM_17 2). `decode_layer2.py` is unchanged and gives the same 37 words, 160 letters, no unknown sign; `verify_2028.py` passes. The Layer-2 reading does not change. These are one reader's sign-level changes made with the decipherment in view; no person has checked them, and they change the token inventory of the unread Layer 1 only.

Verification: the review of issue #2097 (13 Dec 2026, an AI agent for the maintainers, not a person) hashed frames 015, 020, 021, 023 against `frames.tsv`, applied the key to every word and found German in all 37, and saw frame 015 lines 5-6 on the image. A second reading of the frames by a person is still owed. Signs on 020, 021 and 023 were not read at sign level by that reviewer; the check of issue #2284 above did so (one reader; two of its six crops opened by us).

## Source
- **Repository & Shelfmark:** Hessisches Staatsarchiv Darmstadt (`HStAD`), Bestand `D 4` (*Großherzoglich-Hessisches Haus- und Familienarchiv*), `Nr. 245/1`, *Briefe der Landgräfin Sophie Eleonore, Gemahlin Georgs II., an ihren Sohn Ludwig VI. (220 Briefe)*, `1644-1670`.
- **Arcinsys Hessen:** `https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails.action?archivalDescriptionId=2406030` (`233` digital frames live at `https://digitalisate-he.arcinsys.de/hstad/d_4/245--1/hstad_d_4_nr_245--1_001.jpg` to `_233.jpg`; `_234.jpg` returns HTTP `404`).
- **Scope transcribed:** All `13` core microfilm spreads (`015-027`, ~`3500x2693` px, rotated upright as `*_L` / `*_R`), plus boundary leaves `001-005` and `028-030` (`frames.tsv`).

## Archival sweep and key hunt
- **`HStAD, D 4, 245/1` boundaries (`001-005`, `028-030`):** Directly inspected via contact sheet; all boundary leaves are folded Early New High German Kurrent letters with black wax seals and dorsal addresses. No cover key sheet (*Personenschlüssel*), flyleaf, or contemporary interlinear gloss appears in `001-005` or `015-030`.
- **`HStAD, D 4, 141/2` (`6` frames, *Alphabete und Chiffren einer Geheimschrift*, Georg II-Friedrich `1651-1658`):** All `6` frames downloaded and inspected. Frames `001-004` hold Cardinal Landgrave Friedrich's `1652` monoalphabetic graphic-sign letter alphabet with *Otiosa* (nulls); frames `005-006` hold a `1658` DUX-style letter cipher with 3-digit numerical nomenclator (`823`, `873`, etc.). Neither matches Sophie Eleonore's `1649` *Personenverschlüsselung* + inline letter-cipher system.
- **`HStAD, D 4, 239/1` (`257/257` frames, *Blätter mit Auflösung von Chiffren*, Landgraf Ludwig VI.):** All `257` frames downloaded and visually screened across `11` 5x5 contact-sheet grids (`001-257`). Frames `010-011` hold a `1640-1641` French diplomatic nomenclator (Torstenson, Cardinal-Infante Ferdinand, *la veuve de Cassel*) with `9` sovereign graphic signs that do not match Sophie Eleonore's `1649` family cipher; the rest of `239/1` holds architectural plans, printed pamphlets, financial ledgers, and Ludwig VI's *Annotationes* (`200-257`). Exhaustively checked (`257/257`): no key for `D 4, 245/1`.
- **Extended `HStAD, D 4, 245/1` screening (`006-014` and `031-080`):** `59` additional frames downloaded and visually screened across `3` contact sheets; all are ordinary folded Kurrent letters with no key sheet or dense Layer-2 letter-cipher blocks.
- **Cross-archive & literature search:** Arcinsys Hessen / Archivportal-D records for `D 4 Nr. 189-197` (Sophie Eleonore), `D 4 Nr. 245/2-3` (`21` and `5` frames live), `D 4 Nr. 254/3-258` (Ludwig VI), `HStA Dresden Loc. 08285/18` (`1639-40`, not digitised), DECODE, Cryptiana, Lasry `GL.htm`, HistoCrypt, and Cryptologia yielded no prior edition or key for `D 4, 245/1`.

## Chronological letter register (spreads `015-027`)
Microfilm spreads `015-027` all date from **1649**, written by Sophie Eleonore in Darmstadt to Ludwig VI during his stay at Gottorp (*a Gottorff*, 1649-1650 courtship of Maria Elisabeth of Holstein-Gottorp). Five letters carry embedded cipher:
- **`L01` (`22 Jan 1649`, `016_L`):** `14` graphic symbols (`SYM_02`, `SYM_06`, `SYM_08`, `SYM_09`, `SYM_10`, `SYM_11`, `SYM_12`, `SYM_14`, `SYM_16`); `0` letter-cipher words. War news (Swedish/French clash, Turenne, Erbach) and family matters.
- **`L02` (`7 Feb 1649`, `020_R` bottom & `020_L`):** `33` graphic symbols + `4` inline letter-cipher words (`eizpk I ckazik`, `Kggkltgbf`). Ludwig's recovery, court correspondence, `[?SYM_04]` travelling to Strasbourg, Gotha postscript.
- **`L03` (`20 Feb 1649`, `015_L`):** `25` graphic symbols + `20` inline letter-cipher words (`uer Wgk u Wß ... zgzji8`). Gronau/Marshal letter, Darmstadt wedding invitation, `[?SYM_12]` illness, Homburg journey.
- **`L04` (`22 Feb 1649`, `021_L`):** `21` graphic symbols (including heart `SYM_16`) + `4` inline letter-cipher words (`zisk ciaggt sgcwig`, `Wdgriklig`). Reports a duel with Herr `[?Wdgriklig]` and family reactions.
- **`L05` (`30 Jul 1649`, `023_L`):** `12` graphic symbols + `8` inline letter-cipher words (`Wgh zds cggug 41q ilik dk bazik cahmg`). Household news, masked correspondence, prince captured on the Lower Rhine.
- **Clear letters in `015-027`:** `017_L` (`5 Jan 1649`), `018_L` (undated), `019_L` (verso fold), `022_L` (`31 Aug 1649`), `023_R` (`5 Jan 1649`), `024_L`/`027_L` (blank), `025_L`/`026_L` (duplicate shot of `8 Jan 1649`).

## Canonical graphic-symbol inventory and prosopographical constraints (`SIGN-MAP.tsv`)
Across `L01-L05`, `107` graphic-symbol occurrences (`105` before the corrections of 14 Dec 2026) group conservatively into `17` canonical types (`SYM_01..SYM_17`; SYM_17 is the capital F, 2x in `L02, L04`; per-letter counts in the register above are from 11 Dec and not recounted), alongside `36` inline letter-cipher words (`141` total enciphered tokens, `50` distinct types in `cipher_tokens.txt`). Key morphosyntactic constraints:
- **`SYM_06` (triple bar `≡`, `2x` in `L01`):** Feminine singular person (`SYM_06 hatt ihre tochter`).
- **`SYM_02` (triple cross `+++`, `9x` in `L01, L02, L04, L05`):** Attributive/dignitary title or person (`des SYM_02 herrn`, `an SYM_02`, `gegen SYM_02`).
- **`SYM_01` (open square `□`, `6x` in `L02, L05`):** Active correspondent (`SYM_01 schreibt an SYM_10`, `SYM_01 hatt sehr große lust`).
- **`SYM_04` (asterisk `*`, `3x` in `L02, L03`):** Mobile person (`SYM_04 ist nach Straßburg gefahren`, `SYM_04 wird nun balt reisen`).
- **`SYM_07` (`B`, `11x`), `SYM_08` (`V/£`, `10x`), `SYM_09` (`T`, `12x`), `SYM_10` (`6/c`, `15x`), `SYM_13` (`S/d`, `9x`):** High-frequency court actors appearing as subjects of personal verbs and objects of `an`/`mit`.
- **`SYM_16` (heart `♡` / `VV`, `2x` in `L01, L04`):** Personal actor (`SYM_16 ist auch nicht hier`).

## Transcription doubts
- `SYM_10` (`L01-L05`, looped `6` vs curved `c`) - read: `SYM_10`; checked: image (`015_L`, `020_L`, `021_L`), decode (n/a - no key), transcription; merged conservatively as one curved-hook class pending archival key confirmation.
- `SYM_16` (`L01` `016_L` `VV` vs `L04` `021_L` heart `♡`) - read: `SYM_16`; checked: image (`016_L`, `021_L`), decode (n/a - no key), transcription; may represent two distinct low-frequency signs.
- `L03` (`015_L` right, letter cipher, 21 words) - read: `ukz wgk zu wgſ ek uiytyguik sdcyielst. sm. fib iek. wibik wgs zu hey hik edc zyguss kedct, ſtiz liÿ zey` (the first transcription `uer Wgk u Wß dk ...` was replaced on 13 Dec 2026 by the contributor's reading of the frame; the two differ in almost every word); checked: image (`015_L` lines 5-6 seen by the 13 Dec review, later signs small at that scale), decode (`decode_layer2.py`: German in all 21 words), transcription (the contributor's, not independent); doubts left: the 4th sign of `zyguss` (closed u), the comma-like stroke and dotted minim after `zey` (not read).
- `L02` (`020`: `ciyyk ɔ lKuziK`, `keykliyb`), `L04` (`021`: `zik ciuygt sdcwiy`, `luffik`, `weyzikliyb`) and `L05` (`023`: `wgſ zes ciyy ug-tiy ilik ek buzik cuhmy`) - read: as given here, replacing the first transcription (`eizpk I ckazik`, `Kggkltgbf`, `zisk ciaggt sgcwig`, `Wdgriklig`, `Wgh zds cggug 41q ...`); checked: image (frames hashed, signs not read at sign level by the review), decode (`decode_layer2.py`: German in every word, `lKuziK` = bnuden against the clear text's bruder), transcription (the contributor's, not independent); doubts left: `lKuziK` (second K a slip for y, probable, D6) and the sign `ɔ` before it (unread). The F after `keykliyb` (SYM_17, D4) and the `dz` before `luffik` (D2) were resolved on 14 Dec 2026 by the sign check of issue #2284 (see its section above).

## Remaining gaps
- Archival key (*Personenschlüssel* and letter-cipher table) for Sophie Eleonore's `1649` correspondence (`HStAD, D 4, 245/1`) - blocker: no-key-material; not present in `D 4, 245/1` (`001-080`), `D 4, 141/2` (`6/6`), or `D 4, 239/1` (`257/257`, exhaustively checked).
- Layer-2 inline letter cipher: read (37 words, 160 letters, key above). Open inside it: the unread sign `ɔ`, the sense of `men`, `bullen` and `bnuden`, and a person's check of the frames and of the six corrections of 14 Dec 2026 (blocker: workable). The 1644 chancery key of `targets/cobe1644` (catalogue 1635) does not fit (review of PR #1846); the new key is a different one-to-one table.
- Layer-1 person signs (`107` tokens, `17` types, `SYM_01..SYM_17`) - blocker: workable; not attacked with the new key. They are a nomenclator for people, not letters; the clear German around each sign and the prosopography (`SIGN-MAP.tsv`) are the material, and the letters now give some anchors (names and places read in Layer 2: Nirnberg, Wirdenberg, a duel, Homburg, Gottorp). No key sheet exists in the files checked.
- Remaining `153` frames (`081-233`) of `HStAD, D 4, 245/1` - blocker: workable; online on Arcinsys Hessen (`001-080` already screened).
- `HStA Dresden, Loc. 08285/18` (Saxon copy of Hesse-Darmstadt cipher alphabet, `1639-40`) and Ludwig VI's outgoing replies / court diaries - blocker: needs-physical-access; not digitised online.

## Escalation
- [x] siblings: exhaustively screened `HStAD, D 4, 239/1` (`257/257` frames), `D 4, 141/2` (`6/6` frames), and `D 4, 245/1` (`001-080`, `80` frames), plus verified availability of `D 4, 245/2` (`21` frames) and `D 4, 245/3` (`5` frames); on 14 Dec 2026 the contributor of issue #2284 screened all 5 frames of `245/3` (clear Kurrent, no cipher, no key) and the boundary frames 001-002, 020-021 of `245/2` (clear, no key); not repeated here.
- [x] clear-pages: transcribed all clear Early New High German Kurrent framing prose across `L01-L05` (`015-027`) and verified clear letters (`017`, `018`, `022`, `023_R`, `025/026`) carry no decipherment.
- [x] known-keys: checked Cardinal Friedrich's `1652` graphic alphabet and `1658` DUX nomenclator in `D 4, 141/2` (no structural match); checked `#531`, `#568`, `#2030`, `#2031` in `catalogue.json`.
- [x] print: searched DECODE, Cryptiana (Tomokiyo), Lasry `GL.htm`, HistoCrypt, Cryptologia, Arcinsys Hessen, and Archivportal-D for editions or studies of Sophie Eleonore's letters (none found).
- [x] key-rebuild, Layer 2: done 13 Dec 2026 (issue #2097), one-to-one key from the ciphertext.
- [ ] key-rebuild, Layer 1: the `107` person signs (`17` types) are open; try the context and prosopography route with the Layer-2 readings as anchors before calling it blocked.
- [x] retry: re-checked all `16` canonical glyph classes and all inline letter-cipher spans on upright contrast-enhanced native crops (`reports/glyph_atlas_plate.png`, `reports/kurrent_audit_plate.png`).
