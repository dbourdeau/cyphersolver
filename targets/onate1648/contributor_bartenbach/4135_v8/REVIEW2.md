**Verdict: ready with fixes.** The Spanish reading is now honest: the first review's corrections are in, the decode is the true unedited output of key v8, and my recount reproduces 573 words, 39 holes, 93.2% ("read in part"). It should not be filed as it stands, because (1) the English translation was not brought fully into line with the Spanish (two sentences say the wrong thing, three Spanish holes are unmarked in English), (2) four words are counted as read on image answers that are recorded as "leans" or "pending" or were never asked, and (3) several evidence lines in the key cannot be reproduced from the repository by the label they cite. Issues 1–6 below are the ones to fix before filing; none needs the reading rebuilt. Separately, about six holes look closable with one more round of image questions.

Second independent review, 2026-12-09. Nothing was changed except this file. No held-out test was run; the only measurement is an in-sample consistency check of v7 against v8 on letters already used (readers A–L; frames 41–42 not touched). Method: my own occurrence finder over every glossed letter and the 4137 clear folio (`/tmp/claude-0/s/332432609366/scratchpad/rev2/find.py`), a regenerated decode (identical to `decryption_lines_v8.txt`), a scripted recount (`rev2/count.py`), the DBI entry read online, and enlarged crops of f36–f38, h218, h070, h076 (`rev2/cmp_*.png`). Image readings are mine at PARES web resolution and need Charles's confirmation. "p2 l17" = page 2, cipher line 17 as numbered in `decryption_lines_v8.txt`.

## 1. Were the first review's issues fixed?

Fixed correctly: the strict count and "read in part" (its issue 1); junta, pues, quando, España, S. A. (2, 4, 5, 6 in the Spanish); nom[x]rar (3); the dropped signs and the decoder (7); context values moved into the key with sources (8); every unmarked change in its issue 9 now carries a mark or was settled on the image; the privilegios clause (10); the stale header and note (11); the v8 / spent-test statement (12); the corrections list (13).

Not fixed, or fixed only in part:

| First review | State in v8 |
|---|---|
| Issue 4, translation of 166 | Spanish fixed; `translation_en.md:46-47` still translates the old *pues* ("since only his service was [?considered]"). See issue 1 below. |
| Issue 6, "one label" for the S. A. sign | Still `f` on page 1 and `F`/`F?` on page 3, with two key entries. Harmless for the reading; see issue 6. |
| Section 5, translation list | "In just measure" (`:25`) is still the v7 "A la medida"; see issue 1. |
| Section 3, image questions | Asked: 14 of them. Not asked: `ato` (p1 l11), and the v7 note's own open questions on 88, 87, 193. See issues 3 and 8. |
| Section 1, `la^4` and `3=` "rule only" | Marked as holes in the reading, but the key gives them p 0.8 and 0.4, so the decode prints them as valued. Lower both under the 0.3 cut or say so in the decode header. |

## 2. Grades for the new and changed v8 values

| Sign | v8 value | Grade | What I found |
|---|---|---|---|
| lun | JUNTA | supported | f044 l13 "una Junta del reg.te Casanate" (G, H), f045 l5 "esta Junta tratando" (G, H), f057 l12 "junta-remos" (A, B). f056 l9 margin "govierno" is the one odd place. |
| 162 | PUES | supported, strong | 9 glossed places in 5 letters plus 4137 f219 l20 "pues yo no dudo". |
| 166 | QUANDO | supported | Explicit: f058 l9 "quando yo llegue" (A, B), f041 l16 "aunq.do" (in-sample). At f044 l9 and f084 l17 the margin has only "q.", which does not decide between *que* and *quando*; the source line should say so. |
| mal | ESPAN | supported for this hand | 7 places (the six cited plus f045 l9 "correo de España", G, H). I/J conflict (cuydado) is stated honestly. The piece is cut short: the margins give "España", the key gives ESPAN and the reading prints "España" (issue 6). |
| F | SA | supported | 4137 folio, four places, not three: f218 l11, f218 l17, f219 l17, f222 l2. On h218 the S. A. sign is the long crossed f **with an underline**; the plain long f of 4135 p1 and p3 l1, l6, l10 is S. A. by context at all six places. Source line is stale ("image check pending"). |
| `<desc:underlined_crossed_f>` | SA | supported on the image | Same sign as 4137 f218 l17 (underlined f, "y S.A. mandase"). Not among the questions put to Charles. |
| `<desc:large_caret_with_flat_feet>` | AUNQUE | supported on the image | Same flat-footed caret as h218 l5 and l19 ("aunque …", "aunq. lo mandase"). But in the 4137 transcriptions that sign is labelled `VR?` (reader N) and `l` (reader M), so the key's evidence cannot be found by label (issue 4). Not put to Charles. |
| CR | "" (feminine mark) | supported; rule stated too narrowly | Glossed many times, and wider than "feminine": tod-a-s, algun-a-s, tant-a-s, much-a-s, ell-a, but also trat-a-r, trat-a-ndo, negoci-a-r. It writes the vowel *a* after a word sign (issue 6). |
| 110~ | ELLA | supported | 110 + CR = "ella" f058 l8 (A, B), "della" f067 l13 (C). The token itself is still `110~?` in `page1.txt` and was never image-checked (issue 2). |
| 79~ | ALGUNA | supported, single gloss | f045 l7 "alguna-s" = 79 CR 18 (G, H). Not mentioned: I and J both read 79 at f088 l6–7 where the margin has "a-yu-dará" (probably 39). Add it to the source line. |
| fol | DICHO | supported; source line wrong | The cited f070 l20 carries `<desc:fol_ligature_with_looped_tail>` (C) and `GU` (D), not `fol`. The better place is not cited: f070 l10 "q yo he **dicho** q" (C described sign, D `GU`); on h070 the sign is plainly *fol*, the same as 4135 p1 l17. f042 l5 (P; O read `pol?`) is in-sample. Against, and not mentioned: I f087 l11 `fol?` under margin "han **hecho**" (J `gol?`). |
| Z | I | supported at three of four places | 4137 f218 l4 and l15 (reader N). p2 l16, l19, l24 are that small crossed sign. p2 l17 is a different sign (issue 2). Source line is stale ("relabel pending"). |
| lu | RU | supported, single gloss | f069 l9 "dest-ru-ydos" (C, D). |
| 36 | YE | weak | For: f085 l5–6 "a-ye-r" (I, J; another hand) and the grid. Against: f076 l12 "hi-36" = "hize" in the 4135 hand; on h076 the sign is a clear 36, so it is not a transcription slip ("possibly 26 misread" should read "the scribe wrote 36"). One for, one against. |
| 3= | TRES | rule only | Only gloss is "tercio"/"exercicio" (f074 l14). Correctly a hole. |
| la^4 | RARA | rule only | Source corrected as asked. Correctly a hole. |
| 154 | PARAQ | supported | Source reworded as asked. |

## 3. Issues, most serious first

1. **The translation is not faithful in five places and does not carry the same holes** (`translation_en.md`).
   - `:46-47` "since only his service was [?considered]" → "when I considered only his service" (`quando solo conside[la^4]`); write the hole as `[?considered]` on the verb only.
   - `:30-31` "and there would be aggrieved people over it" reverses the sense. *sin el ruido de darles oficios, y quejosos que desto habría* = "without the stir of giving them offices and the aggrieved that this would create".
   - `:15-17` makes the "three or four others" the subject of *hiciesen*. The Spanish has *y a otros …* (further recipients of favour) and *aiustar con el regente … que hiciesen un seruicio*. Write: "and to [?three] or [4^T] others who came and went with [Fil]ego [ui], and others afterwards [s]; and to settle with the regent [?Caca]cho that a good service be done, so that the journey to Spain might be dispensed with."
   - `:25` "In just measure:" → "The just measure" (and see issue 7).
   - `:20-21` "[otherwise]" has no counterpart in the Spanish; delete it and carry `su[?f]ren` as "[?allow]".
   - Spanish holes with no mark in English: `se(r)uido` → `:19` "[?served]"; `[n^-]llane` → `:33` "[?agrees]"; `Legui[n^']` → `:35` "Legui[n^']".
   - Bracket forms outside the file's own convention: `:15` "[income]" → "ren[ato]" or "[?income]"; `:34` "[Obliged]" → "[?Obliged]".
   - `:45` "with [?jus]ti[vi]fied favour": "with" is supplied; drop it or bracket it.

2. **Four words are counted as read on signs that the image checks did not settle** (`reading_es.md`; CONTRIBUTING "A doubt that stays unresolved keeps its mark", and the reading's own convention at `:7-8`).
   - `:43` "ello" (p2 l10, `110?`): answer 7 is "either way, leans 110". → `[?ello]`.
   - `:61` "he" (p3 l25, `31?`): answer 16 is "unclear, 31 more likely". → `[?he]`.
   - `:46` "Y" after *habría* (p2 l17, `Z?`): on f37 this is a crossed 7-like stroke after a dot, not the small crossed sign of *ru-i-do*, *conclu-i-r*, *Legu-i-a*; reader F read it `NF?`. It was not in the image checks. → `[Z?]` (hole), and ask Charles whether it is the p1 l1 `Y` sign.
   - `:35` "S. M." (p1 l22): `IMAGE_CHECKS.md:33` records answer 5 as "pending (comparison sheet sent)", while `transcriptions/cs4135/README.md:18` says "le_ -> E_ (identical to the S. M. sign)" and `page1.txt` already has `E_`. I read an underlined looped e there too, but the two records contradict each other. Either add the answer to `IMAGE_CHECKS.md` or mark `[?S. M.]`.
   - Also `:30` "ella" rests on `110~?`, which the filed `NOTES.md` lists as "unresolved" and which was not re-checked. On f36 it is a clear 110 followed by the same small mark as p3 l6. Record it as settled (image, decode) and drop the `?`.

3. **p3 l22: 88 or 38 was never checked, and it decides S. A. against ministro there** (`reading_es.md:60`). Reader E read `88`, reader F read `38`. The first digit is drawn like the doubtful first digit of `31?` on l25, which Charles leaned to 3. With 38 the line is *Y siendo yo [f] de S. M., creo tuue obligación de hablar assí*, which only makes sense with *ministro* and is what the filed reading had; with 88 it is the v8 text. The v7 note listed this as an open image question; it is not in `IMAGE_CHECKS.md`. Ask it before filing "S. A., not ministro" for this line.

4. **Key evidence that a maintainer cannot reproduce by label** (`key_v8.json`).
   - `<desc:large_caret_with_flat_feet>`: the label exists only in 4135. Give the caret one label in `cs4135/page3.txt` and in `cs4137/reader_M|N/f218_cipher.txt` (l5 and l19), put the value on that label, and cite "4137 f218 l5, l19 (reader N `VR?`, reader M `l`)".
   - `fol`: replace the source with "f070 l10 'q yo he dicho q' and f070 l20 (+CR) (C: described sign; D: GU; the sign on h070 is fol); f042 l5 +CR 'dicha' (P, in-sample). Against: I f087 l11 `fol?` under 'han hecho'".
   - `F`: in the 4137 transcriptions one label covers three glyphs (underlined long f = S. A.; hooked small f + 18 = "ministros", f218 l1; small crossed stroke = i, f218 l4 reader M). Key v8 therefore decodes 4137 f218 l1 as "orden de sa s" where the clear folio has "ministros", which v7 had right. Relabel f218 l1 as `f2` in both readers and say in the `F` source that it means the long form only.
   - The two described signs and the 3-vs-Z relabel rest on the reviewers' image readings. Answer 2 says only "2 and 6 the exact same sign"; the README's "not the p2 Z" is not in the recorded answer. Put these to Charles with the other new questions and record the answers.

5. **Stale or inexact statements.**
   - `key_v8.json` `Z`: delete "relabel pending image check, kept as [?f]"; `F`: replace "three places … image check pending" with four places and Charles's answer 15; `36`: wording as in the table.
   - `reading_es.md:19` "settled 14 doubtful signs": 14 is the number of transcription changes; by the record 11 were settled, two lean (7, 16) and one is pending (5). Say that.
   - `reading_es.md:21-23`: *digo* was 2×; *ministro* → S. A. is 4× (p3 l1, l6, l10, l22), and *sus ministros* is now `[?ministros]`. Add that the decode at p1 l3 is "en no m no ra r".
   - `reading_es.md:4-5` "by word division and punctuation only" is not true as worded: the reading also applies the CR rule, completes *espan* and *muc*, and supplies marked words. Say "by word division, punctuation and the two rules below; everything else is marked".
   - `reading_es.md:5` spelling: "i/j as written" but *quejosos* (2×), *dijo*, *dejaría*, *dejar*, *aconsejaua* against *iornada*, *iusta*, *aiustar*; *dije* where the decode has *dige*; "c for ç" but the text prints *raçón*, *plaça*, *quiçá*. Pick one rule and apply it.
   - `reading_es.md:14-16` cites DBI for "provided in 1648". DBI (checked) puts the Council of Italy appointment and the refusal in 1647 and has him awaiting a Collateral regency in 1648; the 1648 provision is Magnati's letter in Capecelatro. Write "provided to the seat (January 1648 by Magnati's letter; DBI dates the appointment 1647)".
   - `NOTE.md:13` gives 0.491 for the filed reading; the filed `NOTES.md` says 0.477. Both are right: 0.491 and 0.627 include the file header, 0.477 and 0.635 are the body alone. Quote the body-only pair, and say the verdict is still "marginal" (under 0.70).
   - `NOTE.md:5` "Z i (p2 hand)": there is one hand; write "the small crossed sign on p2".
   - `IMAGE_CHECKS.md:27` item 15 has no a–e letters, but the answers use them. Add "a = l1, b = l6, c = l10, d = l12, e = l22".
   - `page1.txt:8-11` legend still defines Z as "3-like sign with a flat top"; define the lone `3` and `f2`, and redefine Z. `page3.txt` keeps `F?` on l1, l6, l22 after they were confirmed.

6. **The CR and ^4 rules: applied consistently, stated incompletely.**
   - CR/~ is used nine times: 110~, 79~ (p1); 204 CR twice, 152 CR (p2); 110 CR twice, 201 CR, dul CR (p3). The conventions (`reading_es.md:9-11`) name three and call it a feminine mark, which does not cover *se trata* (p2 l10) and *contratar* (p2 l19), where the reading passes over it in silence. State it as "CR writes -a after a word sign (otra, ella, tanta, alguna, muchas; trata)". Cite the direct gloss the key lacks: `Dul CR 18` = "muchas" at f084 l3 and l16 (J; reader I labels the sign `GUl`), the same sequence as p3 l27.
   - One mark, two treatments: `~` fused into composite entries on p1 (`110~`, `79~`; `79` alone is under the cut at p 0.27), a separate `CR` token on p2–3. Transcribe p1 as `110 CR`, `79 CR`, and value 79.
   - Truncated pieces: `dul` MUC and `mal` ESPAN make the decode print "muc ∅ s" and "espan", and the reading prints *muchas* and *España*. Set the pieces to MUCHO (f074 l8, K, L) and ESPAÑA so the key gives the words.
   - ^4: read where glossed (X^4, t^4, et^4), marked where rule only (la^4, 25^4). That is consistent and honest. The conventions paragraph should state the doubling rule in one line, since the regent note relies on it.

7. **The page break is treated as a sentence break** (`reading_es.md:36` and `:40`). Page 1 ends without the `O` sign and *sufren* needs an object: *porque estas [?razones] de ninguna manera su[?f]ren la medida iusta. Esta ocasión ha sido …*. Join them, in both languages.

8. **Holes that one more round of image questions would probably close** (my readings; not counted until Charles confirms).

   | Place | Now | I read | Result |
   |---|---|---|---|
   | p2 l1, last sign `X?` | [?muy] | struck m (`M`), as on l2; reader F read `M?` | *muy*, from the key |
   | p3 l2, first sign `uc` | [?resistía] | `uu` (ends in a joined upstroke like p3 l12 and l14, not the open c of p2 l9) | *re-si-s-tí-a*, from the key |
   | p1 l13 `ui` | [ui] | `uu`; the blind second reader also read `uu?` | *-s* |
   | p1 l13 `Fil` | [Fil]ego | small crossed script L + `il`; `L il` = "p-li" in this hand (h076 "su-p-li-ra", p3 l11 "cum-p-li-ría") | *con pliegos*; keep `[?pliegos]` unless the L is confirmed |
   | p1 l11 `ato` | ren[ato] | unclear at the page edge; the blind second reader read `ab?` | *alguna renta* |
   | p3 l12 `f2` | [?ministros] | hooked small f like 4137 f218 l1, where sign + 18 = "ministros" in the clear folio | *ministros*, with a key entry for `f2` |
   | p3 l15 `vi?` | [?ius]ti[vi]cada | reader F read `ir?` (= FI in the key) | still a hole (the first sign is 15, not 17), but write `[?iustificada]` |
   | p1 l9, sign after `/` | [?Españoles] | possibly `el`, not `D`; then it is the glossed sequence of f070 l19 | *Españoles* |

9. **Missing from the folder for a filing.** `## Transcription doubts` and `## Remaining gaps` for v8 (CONTRIBUTING requires both; nearly 30 single-reader `?` signs are read through without a line saying how each was settled); the SHA-256 of `key_v8.json` (929a37f3…dbfd) and of the three pages; and the in-sample check that v8 does not decode the glossed letters worse than v7. I ran it (`decode … --min-prob 0.3 --plain …`, f071 excluded, letter accuracy against the margin, v7 → v8): A 76.7→77.4 · B 76.2→77.1 · C 73.2→74.8 · D 76.5→77.8 · G 74.6→75.8 · H 72.9→73.8 · I 70.0→71.2 · J 69.8→69.8 · K 76.6→77.3 · L 79.3→80.0. Nine improve, none gets worse. Report it as in-sample.

10. **Small.** The clear opening is printed "Al Secretario Leguía vino a decirme" but translated with Leguía as the subject; check whether the initial is "El", or note it. `reading_es.md:27` `nom[x]rar` uses the unvalued-sign form for a sign the key values (x = NO); the corrections line should say so.

## 4. Recount

Method: body of `reading_es.md` from "## Page 1"; the six clear words left out; "S. M." and "S. A." one word each; a word with any bracket or supplied letter is one hole.

| | Words | Holes | Read |
|---|---|---|---|
| NOTE.md claim | 573 | 39 | 93.2% |
| My recount of the draft as marked | 573 | 39 | 93.2% |
| With *ello*, *he*, *Y* marked (issue 2) | 573 | 42 | 92.7% |
| Also *S. M.* p1 l22, if answer 5 is still pending | 573 | 43 | 92.5% |
| If every re-reading in issue 8 is confirmed and issue 2 resolves in the reading's favour | 572 | 33 | 94.2% |
| Filed v6 reading, same method | 583 | 60 | 89.7% |

- The 39 marked holes: page 1, 19 ([Y], nom[x]rar, Ono[?f]rio, [?habría], [?Españoles], [len]nos, [?Díxome], ren[ato], [?tres], [4^T], [Fil]ego, [ui], [s], [?Caca]cho, [?embargo], se(r)uido, [?esperando], [?razones], su[?f]ren); page 2, 12 ([?muy], [197]n, [buc]es, [val], [ben]s, [?Caca]cho ×2, [n^-]llane, [87], Ob[xw]do, [193], Legui[n^']); page 3, 8 ([?resistía], [?quisiese], [2d]tención, [?ministros], [?ius]ti[vi]cada, conside[la^4], [88], [?calumniará]).
- The translation has 36 marks against 39; the three missing are in issue 1.
- The letter stays "read in part" on every line of the table. 95% needs 28 holes or fewer.
- `docs/_check_reading.py`: 0.627 with the file header, 0.635 on the body alone; "marginal" either way (0.45–0.70). Filed v6: 0.491 and 0.477.
- `decryption_lines_v8.txt` is byte-identical to a fresh run of `linedecode.render` on the three pages with `key_v8.json` and `scribe_map.json`, apart from the final newline.
