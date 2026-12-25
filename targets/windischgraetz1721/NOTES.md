# Windischgrätz brothers, Brussels 18 Nov 1721 (DECODE R5029)

Status: read in part (strict recount 20 Dec 2026: 51 of 80 cipher words, 63.7%; open gaps: 19 codes with no key
material (blocked from outside), *zusehe* illegible on the DECODE scan (needs a better image), and two reading-choice
holes not blocked from outside (85 read *die*, [dem] supplied); writer corrected back to Leopold Viktorin; page updated
20 Dec 2026)

20 Dec 2026, strict recount and escalation (Claude Opus 5.5, swarm): **51 of 80 cipher words read (63.7%)**, down from
the 85.6% (groups) and 94.7% (clear and cipher words together) figures, which were not counts by today's rules. The
writer is **Leopold Viktorin**, as DECODE says, not Ernst Friedrich (the 23 Oct reversal was wrong: see below). No
code gained a value; 205 is now shown [?Rialp] from the reply R5028.

23 Oct 2026, re-read (REREAD_BRIEF batch b37, Claude Opus 5.5): **the clear text transcribed in full and R5029 read.**
Step 1 found no text of it: the DECODE record holds the five images and Mírka's xlsx only (no transcription, comment or
decipherment), P5 right and P1 are blank versos, and the siblings R5025-R5028 were scanned on 5 Oct. All five images
were then read at full resolution and the clear text written out line by line with the cipher groups
(`R5029_transcription.txt`); four context words in `ct.txt` were wrong (`R5029_corrections.tsv`: *Casse(?)* = *lasse*,
*durchschnid* = *durchgehends*, *Grentze* = [?*Breunsche*], *Wartheimber* = *Wertheimber*); no cipher label changed.
`R5029_reading.md` / `R5029_en.md`: 52 sentences, **0.615 clean** on `_check_reading` (de), **0.846** explicit holes
only (`b17_score.py HOLES=1`); word-by-word alignment `R5029_align.txt` (`research/reading_audit/b37_align.py`): no
unbracketed word without a source. Open codes are written `[205]`, sense-only values `[?word]` (new: 101 [?eröffnen],
225 [?Wien]). The full text settles the writer: the man who must open the Congress and who made the Spanish accession
with Beretti Landi at The Hague is **Ernst Friedrich**, writing to Leopold Viktorin (DECODE has the reverse).
[Withdrawn 20 Dec 2026: that man is Leopold Viktorin, envoy at The Hague from 1717; see the 20 Dec section.] Profile:
R5029 read (B), class read in part, method read with known key, fraction_read 0.856 (sense share, measure.py).
Log: `R5029_reread_log.md`.

**22 Oct 2026, reading audit** (George Lasry's test: can sentences be built and translated?): dec.txt: p2 and p3L build sentences, but p3R, p4L and p4R have open codes, «?» guesses and elided clear text ("Casse(?) ...", "durchschnid ... «102» ...") in most clauses, so about half the sentences do not build: R5029 is *decoded, not read*. Class read in part -> not read, method -> not solved, fraction_read 0.856 -> 0. Mírka's key and the decryption of every letter-spelled passage stand.

Earlier status (before the 22 Oct 2026 reading audit): read in part, 21 Sept 2026; second pass 5 Oct 2026 (85.6% measured). Written up as `docs/windischgraetz1721.html`.

Ciphered letter, Brussels, 18 November 1721, catalogued on DECODE as Leopold Viktorin von Windischgrätz to his
brother Ernst Friedrich (DECODE R5029, "Non-decrypted", 8 pp., homophonic + nomenclator, numerical). Holder: SOA
Plzeň, pracoviště Klášter u Nepomuka, Rodinný archiv Windischgrätzů, inv. nr. 1433, karton nr. 202. Catalogue item 68,
class A (rule-scored). Five DECODE images: p2 = first page ("Brüssel den 18. 9bris 721", "Hochgebohrner Graf"),
p3 and p4 = two openings, p5 left = last page (signed "h. C."?), p1 = the same last page seen from the back.

## The key

The DECODE record carries a reconstructed key (`DOC_5029_…xlsx`) by **Jakub Mírka**, 19 June 2023, made from the
brothers' letters of the second half of 1721, most of which have interlinear decipherments. His code list includes codes found in this letter, but no reading of it is published; DECODE says non-decrypted.
Letters: two numbers each, A = 24/36, B = 12/48, C = 23/35 … Z = 1/37 (first column
counts down 24…1 through the alphabet in a fixed shuffle, second = first + 12 or + 36; table in `key.tsv`). Codes
above 48 are a small nomenclator; Mírka identifies 52 affaire, 54 Althann, 85 der/dem, 86 die, 121 geheim, 128 Graff,
135 hat, 145 ich, 152 Kayser, 197 Plan, 198 Prinz, and guesses 99 [Engländer?], 103 [Emp…?], 151 [K…?],
167 [Micosch?], 191 [Ostendische Compagnie], 195 [Pentenrieder], 213 [Starhemberg?]. Ernst Friedrich wrote on 27 Sept
1723 that he had received "the cipher key" with his brother's last letters.

## What was done

1. Images and the xlsx fetched with the project cookie (`decode/`, git-ignored).
2. The letter is German in clear with 13 enciphered passages. All numbers transcribed by eye from the full-resolution
   images: `ct.txt` (clear context in brackets). 181 groups: 122 letter groups, 59 code groups.
3. `dec.py` applies Mírka's table; output `dec.txt`. Every letter-spelled passage gives German at once, which checks
   the key: MIR · NICHT · EXCUSATION ZU MACHEN · HALTET · LIEBE · VERLIEHRET · DES · ZU · ZUSEHE · UNSER AN[…] ·
   VERLIEHRE · SUCCESSION · NIE[H]EMAHLEN ANZUNEHMEN · DIENSTE ZU · GETH[A]N.
4. No cryptanalysis was needed. 148 of 181 groups (82%) have a value; 33 code groups (23 distinct codes) stay open:
   78, 99?, 101, 102, 103?, 111, 130, 131, 139, 146, 149, 151?, 164, 167?, 168, 172, 181, 182, 204, 205, 206, 209, 225.

Slips: "1.39.4" is written with a 2-like flourish before the 4 (read ZUSEHE, not ZUAEHE); 45 (H) stands where A is
wanted in GETHHN and an extra H appears in NIEHEMAHLEN, either the writer's slip or a second value for A not in the key.

## The reading (gist)

The writer, who is at the Congress of Cambrai or close to it, replies to a letter of 1 November:

- The Emperor [103?] will not at all [130 209]; the Emperor himself advised [146] **to make an excuse** (*eine
  Excusation zu machen*). If "I" am supported from there, the advice is good; otherwise not, for [205] **holds**
  under hand, probably also [172] the Prince.
- [205] will surely tell no one, not even Althann. *Manus manum lavat* with [205].
- On the matter of [78] it is hard to believe how not only [151] but everyone **loses** the **love** for [103],
  even the Emperor himself, daily; after the courier finally, after so long, brought **the Prince's plan**.
- [225] has arrived, [103] for over two months [182 101]; the Emperor looks on quite calmly (**zusehe**). The
  [Engländer?] and [111] want to go home, and then **our** [139] and [204] would get little credit … "I" shall
  succumb, the Prince triumph, and the Emperor will rather [168] **lose** [78] and the …
- The Congress should open soon; the courier from Madrid brought Pozobueno the order to reserve, in exchanging the
  renunciations *ratione titulorum*, the article that Windischgrätz agreed with Beretti Landi at The Hague.
- To think of a limit to **the succession** [182] suits him, since he made it a point of honour **never to accept**
  it, so that [182] … "I have the Prince [206]" … for whose **services to** [131], which is shameful.
- Last page: only **to** [149] the Emperor **done** [131]; he asks for his brother's goodwill toward his services and
  his great expenses, and for the Congress to open.

The context (Cambrai, Pozobueno, Beretti Landi, renunciations, the Ostend Company code in the key) fits Ernst Friedrich
von Windischgrätz, imperial plenipotentiary at Cambrai, better than Leopold Viktorin; the direction in DECODE's metadata
is kept but should be checked against the hand of the brothers' other letters.
[20 Dec 2026: checked; Leopold Viktorin was the envoy at The Hague and the Cambrai ambassador, Ernst Friedrich the
Reichshofrat president in Vienna, so DECODE's direction is right.]

## Files

- `ct.txt`: the 181 groups by passage with clear context. `dec.py`, `dec.txt`: the decryption.
- `R5029_transcription.txt`, `R5029_reading.md` (cipher words marked ⟦⟧), `R5029_en.md`; `count_strict.py`: the
  strict count by cipher words (20 Dec 2026); `measure.py`: the older count by groups.
- `key.tsv`: Mírka's letter table and code list, transcribed from the DECODE xlsx.
- `decode/`: images, record page and xlsx (git-ignored).
- Related: `targets/windischgraetz1720/` (Charles VI's letters to L. V. Windischgrätz, keys R5017/R5018 — a different cipher).

## Second pass, 5 Oct 2026 (push toward 95%)

1. **Siblings opened.** DECODE R5025 (27 Sept 1721), R5026 (1 Nov, the letter this one answers), R5027 (15 Nov) and
   R5028 (3 Dec, Ernst Friedrich's reply to this letter) were fetched (16 images, `decode/`, git-ignored) and every
   cipher passage scanned for interlinear glosses (ink or later pencil). Codes confirmed by a gloss:
   - **78 = Compagnie**: R5026 p.4 `85 191 78 85 152` glossed "der Ostend. Compagnie dem Kayser" (so 191 = Ostendisch
     and 78 is the noun; Mirka had put the whole phrase on 191). Reads "In puncto der Compagnie" and "verliehre Compagnie".
   - **103 = (Prinz) Eugen**: R5028 p.1 pencil "P.E." under 103; R5026 p.5 `103 contrair` glossed "Eug." Mirka's
     "[Emp...?]" was a misreading of the same gloss. Three tokens here.
   - **99 = Engländer**: gloss on R5026 p.4 and R5028 p.2.
   - **167 = Miosch (Graf)**: R5025 p.3 `128 167` glossed "Graf Miosch".
   No sibling glosses any of the other open codes (101, 102, 111, 130, 131, 139, 146, 149, 151, 164, 168, 172, 181,
   182, 204, 205, 206, 209, 225).
2. **Re-transcription.** Every cipher line of P2-P5 re-read at full resolution. In this hand 4 is a long-s shape and 5
   the same with a small c-hook above; with that, one correction: p5 `21 22 27 9 24 18` (was `... 9 45 18`) = GETHAN,
   so the "GETHHN" slip was a transcription error. NIEHEMAHLEN stays: the 45 there is clear (writer's slip).
   All other groups confirmed.
3. **Bracketing (tier B, proposals, not counted).** The nomenclator is alphabetical (52 affaire, 54 Althann, 78
   Compagnie, 99 Engländer, 103 Eugen, 121 geheim, 128 Graf, 135 hat, 145 ich, 152 Kayser, 167 Miosch, 197 Plan,
   198 Prinz, 213 Starhemberg). Fitting each open code to its bracket and every context gives: 182 nicht (3 contexts),
   131 haben (2), 172 mit (2), 130 gut + 209 seyn, 146 ihm, 149 ihro, 151 Kaiserin, 164 mehr, 168 mir, 111 Franzosen
   ("die Engländer wie auch [111] wollen nacher Haus gehen", Cambrai), 139 Hof, 205 Rialp (3 contexts; R5028 opens
   on the Marquis de Rialp). These are shown with "?" in `dec.txt`. Other words fit several of them, so under the
   read bar they stay unread.
4. **Measure.** `measure.py` (new) counts sense, not just "has a value": each letter run is checked as a German word
   and LM-scored with `lang` de-1740s; code groups count only with a listed or glossed value. The old 0.82 counted
   groups with a value; it happened to equal sense because every letter run reads, but it did not test it.

Result: 155 of 181 groups read as sense = **0.856** (was 0.82). With the tier-B proposals it would be 0.961, but
those are context fits, not readings. Not at 95%.

Closed 23 Oct 2026 (b37): R5029 as a running text, clear text transcribed in full, `R5029_reading.md` read (grade B).

## Strict recount and escalation, 20 Dec 2026

**Count.** By the read bar of README Conventions (cipher words only, holes by words; probable, supplied and corrected
words and unvalued codes are holes), counted twice and agreeing: `count_strict.py` on `ct.txt`, and
`research/reading_audit/v10_relabel.py` on `R5029_reading.md`, where the cipher words are now marked ⟦...⟧
(`cipher_markup` in the profile). 80 cipher words: 20 spelled in letters (mir, nicht, excusation zu machen, haltet,
liebe, verliehret, des, zu, zusehe, unseran, verliehre, succession, niehemahlen anzunehmen, dienste zu, zu, gethan),
59 code groups, and the supplied [dem]. 29 holes: the 26 code groups with no listed or glossed value (130, 209, 146,
205 x3, 172 x2, 151, 164, 225, 182 x3, 101, 111, 139, 204, 102, 168, 181, 206 x2, 131 x2, 149), *zusehe* (doubtful
group), 85 read *die* (the key gives der/dem), [dem] supplied. 51 read = **0.637**. *niehemahlen* counts as read:
the figures give it as written and the reading does not correct it.

**Holes and what was tried.**

| hole | words | tried 20 Dec 2026 | result |
|---|---|---|---|
| 19 unvalued codes | 26 | siblings: the brothers' letters on DECODE are R5025-R5029 only (R5019-R5024 are Charles VI's letters, R5030-R5035 Flemming keys in Dresden); the four sibling xlsx files are copies of the same Mírka key; R5028 P1 re-read | no gloss; 205 gets context support from R5028 (below) |
| 205 (3 tokens) | 3 | R5028 P1 clear text: Ernst Friedrich acknowledges "dero letztes schreiben vom 18 Nov." with "der abschrift dess von dem Marquis de Rialp an E. L. erlassenen ... schreibens"; R5029 sends a copy of what "er" writes, *er* being "der [205]" of the sentence before; R between Prinz 198 and Starhemberg 213 | [?Rialp], still a value from context: hole |
| *zusehe* (1.39.4) | 1 | enlarged crop of P3 right: a small 2-like stroke is joined to the 4 | 4 or 24 cannot be told; hole |
| 85 read *die* | 1 | the key's value is der/dem; *wollen* needs a plural | hole (a value the key does not give) |
| [dem] | 1 | supplied for grammar before Prinz | hole |
| known keys | | R7928 (Windischgrätz & Starhemberg fragment, `targets/palm1727`): 40 = r, 23 = u, against 40 = S, 23 = C here; R5017/R5018 are the Emperor's (windischgraetz1720/1720b) | not this key |
| print | | web search for an edition of the brothers' letters; ADB articles on both brothers; Mírka 2012 (*Západočeské archivy* 2012, pp. 44–72), as cited in `targets/windischgraetz1720/NOTES.md`: it treats Charles VI's letter of 3 Feb 1720 and the two keys (n. 40–41, figs. 12–13) and prints no decryption; not re-read here for the brothers' letters | none found |

**Writer corrected.** The 23 Oct 2026 re-read made Ernst Friedrich the writer because the writer must open the
Congress and is the "Graf von Windischgräz" who made the Spanish accession with Beretti Landi at The Hague. That man is
Leopold Viktorin: envoy at The Hague from 1717 and ambassador at Cambrai from 1722 (ADB 43; Charles VI's letters of
1720 to him at The Hague, `targets/windischgraetz1720`). Ernst Friedrich was president of the Reichshofrat from 1714
(ADB) and wrote R5025-R5028 from Vienna and St. Peter in der Au; R5028 (Vienna, 3 Dec 1721) answers this letter of 18
November. DECODE's direction (L. V. to E. F.) is right. "Von dort aus" and "an allerhöchsten orth" (the court) fit a
brother in Vienna.

## Remaining gaps
- 19 nomenclator codes (26 groups): 101, 102, 111, 130, 131, 139, 146, 149, 151, 164, 168, 172, 181, 182, 204, 205, 206, 209, 225 - blocker: no-key-material; no gloss in the four sibling letters R5025-R5028, which are the only letters of the brothers on DECODE (neighbours R5019-R5035 checked 20 Dec 2026); alphabetical bracketing gives sense-only values for 13 of them in the reading ([?word]: 101, 111, 130, 131, 139, 146, 149, 164, 172, 182, 205, 209, 225; 15 proposed in all, `dec.py` adding 151 and 168; 205 [?Rialp] also from the reply R5028) but not proofs. A further letter with these codes glossed (the brothers' other 1721-23 letters in SOA Plzeň karton 202, not on DECODE) would settle them.
- one cipher word doubtful on the image: p3R "1.39.4" (zusehe; a 2-like stroke on the 4) - blocker: illegible on the DECODE scan; needs a better image of the original
- two words the key does not give as read: 85 read *die* before Engländer, [dem] supplied before Prinz - blocker: open-codes; these are reading choices, not blocked from outside (nothing to look up), kept as holes by the conservative rule
- five clear words read with doubt (hisp.(?) twice, Breunsche(?), abfertige(?), ausstrechen(?)) - blocker: illegible; outside the count (clear words)

## Escalation
- [x] siblings: R5025-R5028 fetched and scanned 5 Oct 2026; 78, 99, 103, 167 confirmed by glosses; 20 Dec 2026: DECODE R5019-R5024 and R5030-R5035 checked (not the brothers' letters), sibling xlsx files are the same key, R5028 P1 re-read (205 = Rialp from its clear text, context only); other brothers' letters in karton 202 are not on DECODE (needs archive access)
- [x] clear-pages: all five DECODE images viewed; no decipherment on them
- [x] known-keys: Mirka's key applied; R5017/R5018 (windischgraetz1720) are the Emperor's keys, a different system (1-977 syllabary), not this nomenclator; 20 Dec 2026: R7928 (palm1727) is a different letter table
- [x] print: no edition of the brothers' letters found (23 Oct and 20 Dec 2026: web search, ADB; Mírka 2012 as cited in the windischgraetz1720 notes treats Charles VI's letters and prints no decryption; not re-read here for the brothers' letters)
- [x] key-rebuild: alphabetical bracketing done 5 Oct 2026; proposals listed, not counted; 20 Dec 2026 205 [?Rialp] from R5028
- [x] retry: dec.py/measure.py rerun with the extended key and corrected transcription
- [x] retry: 23 Oct 2026 (b37) every DECODE image opened at full resolution, clear text transcribed in full, running reading written
- [x] retry: 20 Dec 2026 doubtful groups re-checked on enlarged crops (1.39.4 stays doubtful); strict recount

## Transcription doubts
- p3R "1.39.4" (zusehe): a small 2-like stroke joined to the 4; 24 (A) would give ZUAEHE. read: 1 39 4 = ZUS(EHE), counted as a hole; checked: image (enlarged crop of P3, 20 Dec 2026), decode (only S gives a word)
- p4R "30.32.22.45.34..." NIEHEMAHLEN: the 45 (H) is clear; a writer's slip or spelling. read: niehemahlen as written, counted read; checked: image (5 Oct 2026), decode
- p4L "zu zeit der hisp(?):" (clear text, outside the count): the transcription had "Gesandt(?)"; the barred abbreviation matches "hisp(?):" two lines above, as the reading had it. read: hisp.(?); checked: image (enlarged crop of P4, 20 Dec 2026), decode (clear text, no cipher to decode)
- 4 and 5 in this hand: 4 a long-s shape, 5 the same with a small c-hook (5 Oct 2026); "225" on P3 right has the hook. read: as transcribed; checked: image, decode (every letter group gives German)

## Maintainer decisions, 20 Dec 2026
- Strict count by cipher words: 51 of 80 (0.637) replaces 0.856 (groups) and 0.947 (clear and cipher words). Recorded
  in `outcome.texts` (cipher_words 80, holes 29, read_share 0.637) and `fraction_read`.
- The supplied [dem] is counted as a cipher word and a hole (it stands inside a cipher passage), the conservative choice.
- *zusehe* is a hole (doubtful group, the conservative reading); *niehemahlen* is read (given by the figures as written,
  not corrected).
- 85 read *die* before Engländer is a hole (a value outside the key's der/dem).
- 205 stays a hole although R5028 points to Rialp: a code value from context, not a gloss.
- Writer: Leopold Viktorin, DECODE's direction, on ADB and the sibling metadata; the 23 Oct claim is withdrawn on the
  page, in the reading, the translation and the profile.
- Class stays read in part; the target is under 80%, so not the open-avenues tier, but every gap has an outside
  blocker, so it is written up as read in part and the Status line no longer says in progress.
- Claims review of the page (20 Dec 2026, second round): the status stays **read in part** (conservative). The Status
  line no longer says every gap is blocked from outside: the two reading-choice holes (85 read *die*, [dem] supplied)
  are listed apart, and *zusehe* is illegible on the DECODE scan and needs a better image.
- Sense-only values: 13 codes carry [?word] in the reading (101, 111, 130, 131, 139, 146, 149, 164, 172, 182, 205,
  209, 225); `dec.py` proposes 15 (adds 151 Kaiserin, 168 mir). The earlier "16" is corrected on the page, here and in
  the profile.
- Claims on context codes are hedged on the page: "Prince Eugene is not well disposed" rests on 130 [?gut] 209 [?seyn],
  and "left the plan unopened" on 182 [?nicht] 101 [?eröffnen]; both are now "apparently", with the codes named.
- The quotation of R5028 on the page is cut to the words these notes give ("der abschrift dess von dem Marquis de
  Rialp an E. L. erlassenen ... schreibens"); the page's *sambt* had no source.
- Map: the profile route named The Hague in its explanatory text and the atlas drew Brussels -> The Hague; the route is
  shortened to "Leopold Viktorin, Brussels -> Ernst Friedrich (Vienna)" with `places` Brussels -> Vienna.
- The "watch it decipher" file showed 103 and 78 as unknown; the sibling glosses give 103 Eugen and 78 Compagnie
  (5 Oct 2026), so both are shown as codes there now.
- Profile step of 23 Oct 2026 that made Ernst Friedrich the writer is kept as history with a withdrawal note.
