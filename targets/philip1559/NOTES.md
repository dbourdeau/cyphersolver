# Philip II to Juana of Austria, Brussels, 24 April 1559 (catalogue 4734): the Cateau-Cambrésis treaty papers, Luo's cipher B

Status: in progress (maintainer review of 9 Dec 2026, round 32: the contributor reads 154 of 155 cipher words (152 of 153 counting sumario and sustancia once); 45 of them rest on glyphs relabelled after the key was applied, and neither the relabels nor the key table could be compared with Luo's printed panel and table from the maintainer's session, so the count stands at 107 of 153 words sure (69.9%) until that check is made; see "Maintainer review" and "Remaining gaps"). Round 33 (10 Dec 2026, PR #1673): his relabel checks filed, still not comparable with Luo from here; count unchanged.

Contributed by Viktor Kvant (ORCID 0009-0005-3886-6007, Tydverk; GitHub: Precatio), PR #1647 and issue #1648, 9 Dec 2026.
Files as sent: `README.md`, `key_cifrario_b.tsv`, `blind_pass1_transcription.txt`, `reading_doc24.tsv` (word table, glyphs
and reading), `decryption.txt` (his line-by-line reading, continuous text and English translation: a reading, not the
unedited key output), `validation.json`, `verify_replay.py`. Made by the review from them: `transcription.txt` (his
adjudicated glyphs, one line per manuscript line, the blot written ?), `scripts/decrypt.py` and
`decryption_key_output.txt` (the key applied glyph by glyph, unedited), `reading.md` (the reading with the holes marked).

## Document

Archivo General de Simancas, Estado, Negociación de Flandes, leg. 518, doc. 24. Philip II to his sister Juana of Austria,
Princess of Portugal, regent of Spain, Brussels, 24 April 1559. Seen only through the panel printed by Wanruo Luo, "Las
cifras de Juana de Austria durante la regencia (1554-1559)", *Estudios Románicos* 34 (2025), pp. 105-114, figure on p. 111
(doi:10.6018/ER.615151); nine cipher lines. Luo's inventory lists docs. 24-25 together; what doc. 25 is (a second
dispatch, a duplicate, or a decipherment of the time filed with it) is not known here. Catalogue 4734 (vetting of 7 Dec
2026).

## System and key

Luo's cipher B (Luo 2025, pp. 109-110): a homophonic alphabet, a syllabary in which a base sign takes the consonant and a
dot or subscript the vowel (dot above a, below e, right i, subscript 6 o, subscript o u), double letters, dotted nulls and
a few word signs (el, para). Kvant applied her table and records four additions from this letter (README): an ss
ligature (assy, lines 6 and 9), a curled 9 for a (a2, alla), c with subscript o = du (cedula, duque), and u_v = u (un,
una). In `key_cifrario_b.tsv` only ss is tagged as new; a2, c_o and u_v are tagged as Luo's (p. 109-110), which
contradicts the README. The row BLOT_AL = al is a restoration of the blotted letters of Alva, not a key value; the review's
`scripts/decrypt.py` leaves it out.

## Reading

*La copia de los tratados y capitulaciones de la paz os enbio con esta, que son: lo primero, un sumario en que esta lo que
se concerto entre los franceses e ingleses; el tratado principal; otro de particulares destos estados y franceses, y una
cedula que dan para que Rogandolfo y don Juan de Luna no gozen del beneficio de la paz; y el concierto que hizieron el
duque de [Al]va y el condestable sobre la libertad de los prisioneros pobres, que se ha ya cunplido por nuestra parte aqui
y se escrive a Italia que se cunpla, y assy se hara alla si hoviere algunos. Y el sumario se podra enbiar a los visorreyes
y ministros para que sepan y entiendan en sustancia lo que contiene el tratado de la paz; pero el principal sera bien que
no lo vean sino los del consejo y que se guarde, y assy lo mandareys.*

Philip sends the regent the papers of the peace of Cateau-Cambrésis (2-3 April 1559): a summary of the Anglo-French
agreement, the principal treaty, the treaty on private persons of the Netherlands and France, a schedule excluding
"Rogandolfo" (Kvant: Christoph von Roggendorf) and Don Juan de Luna from the benefit of the peace, and the agreement of the
Duke of Alba and the Constable of France on freeing the poor prisoners. The summary may go to viceroys and ministers; the
principal treaty only to the Council. The identifications are Kvant's and were not checked here.

## Maintainer review (9 Dec 2026, round 32)

- Replay: `verify_replay.py` gives 381 glyphs, 0 mismatches; `scripts/decrypt.py` with the key, the blot left open,
  reproduces the reading letter for letter except the blot (`decryption_key_output.txt`).
- Not checked on the image: Luo's article (revistas.um.es) is refused by this session's network proxy, so neither the
  panel on p. 111 nor her table on pp. 109-110 could be opened. This is not an outside blocker: the article is open
  access and can be checked from another session. The same limit stands in `philip1556`.
- Blind pass and adjudication: of the 381 adjudicated glyphs, 318 are carried unchanged from the blind first pass; 63
  were relabelled after the key was applied. Some are notation only (5 + crescent written as the el sign; y with o
  below as y_o; g with o as the para sign); the others change a value: x_r to r_r (pri to ci, capitulaciones), r_6 to
  i_6 (co to po, pobres, podra), r_6 to e_6 (otro), i_a to c_a (dan) and to n_a (Rogandolfo), w to j_o (Juan) and to v
  (visorreyes), A_dd (a null) to A_a (pla, cunpla), r u to ss (assy, twice), v q to w a2 (alla), y_r to y_b, c_6 to j_6
  (consejo), E p to u_v (un, una), and a choice between the blind reader's own alternatives at 18 places. 45 of the 153
  words contain at least one such glyph (46 rows of his table, sumario being split) (listed by a script over `blind_pass1_transcription.txt` and `reading_doc24.tsv`:
  capitulaciones, os, enbio, esta, un, en, esta, concerto, entre, ingleses, otro, particulares, una, cedula, dan,
  Rogandolfo, don, Juan, el, duque, de, [Al]va, condestable, pobres, se, ya, cunplido, nuestra, parte, aqui, Italia,
  cunpla, assy, alla, el, suma-, podra, enbiar, visorreyes, ministros, entiendan, pero, bien, consejo, assy, mandareys).
  Each relabel was settled by the decoded sense; none was compared with the facsimile here.
- Count: the contributor gives 154 of 155 (one hole, [Al]va); his table counts the halves of sumario and sustancia
  as two words each, so in whole words it is 152 of 153. Under the rule that a doubtful sign is checked on the image,
  not carried by the decode, the 45 words with a relabelled glyph are holes until that check: **107 of 153 = 69.9%**
  (`reading.md`), read in part. The text
  reads as continuous, coherent Spanish, and the check may well confirm most relabels; the count is provisional.
- Tests: lexicon share of the blind pass decoded with Luo's table, 0.6085 against 200 shuffled keys (mean 0.268, max
  0.424); adjudicated 0.719. The blind figure shows the table fits the panel before any adjudication; not pre-registered.
- Prior art: catalogue 4734 vetting (DECODE, Tomokiyo, Lasry, Gachard vol. I, Hume, Marías 2025): no reading of this
  passage found. Marías notes that letters deciphered in Luo's research were unedited at the time of her study, so a
  reading may exist in Luo's unpublished work; doc. 25 may be a decipherment of the time. Neither was seen.
- Outcome method: read with known key (Luo's table of cipher B is the key identified for this correspondence, and Luo
  assigns doc. 24 to system B). The contribution is the transcription and the reading, with the key extended (ss).

## Round 33 (10 Dec 2026): his follow-up files (PR #1673, comment of 10 Dec on issue #1648)

- **relabel_checks.md**: one line for every glyph of the 45 words where the adjudicated transcription departs from the blind
  first pass, each checked by him on 4x/6x crops of the facsimile panel in Luo (2025, p. 111) against her table (pp.
  109-110): segmentation normalisations (the Omega-loop *n* split as `o d`, base+subscript signs spaced as two tokens),
  choices among the blind reader's own bracketed alternatives, and the blot in *[Al]va*.
- **Key.** `BLOT_AL` removed from `key_cifrario_b.tsv`; the blot stays a restoration in `reading_doc24.tsv`
  (`[BLOT]va`, status `blot_restored_al`). His README now claims only `ss` (*assy*, L6 and L9) as a value not printed by Luo.
  `verify_replay.py`: 162 rows, 381 glyphs, 0 mismatches.
- **Count.** He reports 152 of 153 whole words (suma-/rio and sustan-/cia once). Doc. 25: Luo's index (p. 108) lists
  "doc. 24-25" without her "descifrado" tag, so no companion decipherment is catalogued there (his reading of the index).
- **Not checked here.** revistas.um.es (Luo's article) is refused by this session's network proxy, as in round 32, so
  neither his crops nor Luo's table could be compared. The count stays at **107 of 153 words sure (69.9%)** until a session
  that can open p. 111 checks the relabels. That blocker is our network, not an outside one: the gap stays workable.

## Remaining gaps

- 45 words whose glyphs were relabelled after decoding (list above) - blocker: workable; compare each relabelled glyph with
  Luo's panel (p. 111), and the table values with her pp. 109-110; the host is refused only by this session's proxy
- [Al]va (line 4), two letters under an ink blot - blocker: illegible; the printed panel only; the original at Simancas could settle it
- key provenance: a2, c_o and u_v tagged as Luo's in `key_cifrario_b.tsv` but called additions in the README - blocker: workable; check against Luo pp. 109-110
- doc. 25 of leg. 518 (a decipherment of the time?) and Luo's unpublished decipherments - blocker: workable; ask Luo or Simancas, or see doc. 25 if reproduced

## Escalation

- [x] siblings: philip1556 (Luo's cipher G, 1556) is another system; no other cipher-B panel examined here
- [ ] clear-pages: doc. 25 not seen
- [x] known-keys: Luo's cipher B table, applied by the contributor
- [x] print: catalogue vetting (Gachard, Hume, Marías, DECODE, Tomokiyo, Lasry)
- [ ] key-rebuild: not needed beyond the four additions, pending the check of the table
- [ ] retry: after the image check, recount

## Transcription doubts

From the comparison of the blind first pass with the adjudicated transcription (the blind reader's own alternatives are
in brackets in `blind_pass1_transcription.txt`). None settled against the image in this review (facsimile not reachable):

- x_r / r_r (line 1, capitulaciones) - read: r_r = ci; checked: decode, transcription; not image
- E p / u_v (lines 1 and 3, un, una) - read: u_v = u; checked: decode, transcription; not image
- r_6 / i_6 (lines 5 and 7, pobres, podra) - read: i_6 = po; checked: decode, transcription; not image
- r_6 / e_6 (line 3, otro) - read: e_6 = tro; checked: decode, transcription; not image
- i_a / c_a and i_a / n_a (line 3, dan, Rogandolfo) - read: c_a = da, n_a = ga; checked: decode, transcription; not image
- w / j_o (line 4, Juan), w / v (line 7, visorreyes) - read: j_o = ju, v = rr; checked: decode, transcription; not image
- A_dd / A_a (line 6, cunpla) - read: A_a = pla (the blind pass saw a double-dot null); checked: decode, transcription; not image
- r u / ss (lines 6 and 9, assy) - read: ss ligature, new to the table; checked: decode, transcription; not image
- v q / w a2 (line 6, alla) - read: ll + curled-9 a; checked: decode, transcription; not image
- y_r / y_b (line 5, se) and c_6 / j_6 (line 9, consejo) - read: se, jo; checked: decode, transcription; not image
- blind alternatives [c_a|e_a], [x_a|r_a], [u|v], [o_dd|e_dd], [e|c], [ə_r|o_r], [v_a|u_a], [v_b|u_b], [t_6|c_6], [c_b|i_b], [i_a|o_a|e_a], [?|blotted] - read: the alternative that decodes; checked: decode, transcription; not image
- blot (line 4) - read: [Al]va, restored; checked: decode; illegible on the printed panel (contributor)
