# carpi1515: Alberto Pio da Carpi to Maximilian I, Rome, 31 Aug 1515 (HHStA RK Maximiliana 34-1-41, lead 886)

The cipher passage of Carpi's report of 31 Aug 1515 (fol. 106r line 9 to fol. 106v line 13) is
read in part: 271 of 295 words read strictly (0.919), with every unread code group, every pictorial code sign and
every word with a departure or a supplied letter counted as a hole (`scripts/count.py`). The key was recovered from
the interlinear glosses of the time on Carpi's other letters and passed two frozen held-out tests, both stamped by
FreeTSA before they were run (28 Nov 2026): 0.335 against a shuffled 99th percentile of 0.263 on the letter of July
1513 (29-3-9), and 0.417 against 0.287 on the letter of 24 June 1513 (29-2-94). That key read this 1515 letter only
weakly as first transcribed (0.303 against its own shuffled 99th percentile of 0.342); the reading came after the
transcription was redone with a finer shape chart. Anton Walder printed a reconstruction of the same cipher from a
1513 letter in 2015; this letter is not in his chapter. No printed reading of this letter was found; Walder's 2014
thesis and the text page of Wiesflecker's note have not been seen.

AI agents (Claude Opus 5.5) did all of this work between 28 Nov and 6 Dec 2026. No person has checked any of it.
- A lead agent transcribed (106v only, not blind), built the keys, wrote the protocols, ran the tests and read the
  letter (28 Nov; 3-5 Dec).
- Blind helper agents transcribed from the images without any key or decode: A and B (106r, 28 Nov and again 3 Dec),
  C (settled 106r, 5 Dec), H (106v, 5 Dec), a checker of 106v lines 10-12 (5 Dec) and R5 (106v lines 1-9 and 13, and
  13 groups of 106r, 5 Dec).
- An independent reviewer (an AI agent of ours, Claude Opus 5.5, 5 Dec) checked the round-3 reading of 106r
  against the image, with a random sample of 30 groups; its nine corrections are applied.
- A packaging agent (Claude Opus 5.5, 6 Dec), which built none of rounds 1-4, reran their scripts, then wrote the
  working key script, the decoder and the counter in this folder and settled 106v 2.1 (`## Checks`).
- A second cold-check agent (Claude Opus 5.5, 6 Dec), which built no part of this folder, reran the new scripts twice
  and checked 106v 2.1 on the image (`## Checks`).

## The letter
- **Holder and shelfmark.** Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv (HHStA), Vienna,
  Reichskanzlei, Maximiliana 34-1-41, fol. 106-111: "Bericht des [Alberto Pio] Carpi aus Rom an Maximilian",
  31.08.1515, Latin, "Teilweise chiffriert". Archive catalogue (AIS):
  https://www.archivinformationssystem.at/detail.aspx?ID=4661947. The images are on AIS (images 01 = fol. 106r,
  02 = fol. 106v). They are the archive's; none is in this folder.
- **Writer and recipient.** Alberto Pio, Count of Carpi, Maximilian's envoy at the court of Leo X, to the Emperor.
- **The cipher.** Fol. 106r lines 9-23 (after the clear words "...Placentie tunc omnino se foedus publicaturum") and
  fol. 106v lines 1-13 (before the clear "Ill.mus vicerex fuit una cum duce Mediolani ..."). No decipherment of the
  time. A later hand wrote a partial decipherment in faint pencil over 106r lines 9-10 (and "con" over line 11).
- **Siblings (the key letters).** Carpi's glossed letters in the same series, HHStA RK Maximiliana: 33-2-3 (Jan
  1515; AIS ID 4628586), 29-2-57 (1 June 1513; AIS ID 4601585), 29-2-94 (24 June 1513; AIS ID 4601622), 29-3-9 (July
  1513; AIS ID 4602070), and 29-2-50 (not used; AIS ID 4601578). Pages: https://www.archivinformationssystem.at/detail.aspx?ID=<ID>.
  All carry interlinear decipherments of the time. They are listed in upstream lead 886.

## The cipher
A homophonic substitution in symbols (Greek-like letters, a few figures, invented signs), word division kept,
letters written in full. Vowels have several signs (e = pi, circle with a bar, cross with a circle; i = omega, box;
a = circle, short upright, 4; o = triangle, triangle with a stem). Two circles side by side are n. One sign stands
for et (7), one for con (8), and pictorial signs stand for persons and states (an arrow, two wavy strokes, a
Virgo-like m). The 1513 letters write s as a figure 4; this 1515 letter writes s with a zigzag yogh (z), 139
times, and uses 4 for a (9 times). That is the one shape difference from the 1513 hands found here.

The key used here, `key/KEY_carpi1515.tsv` (36 codes), is built by `scripts/build_key.py` from our own evidence:
- 20 values from the gloss key of 28 Nov (rebuilt byte-identical from `verification/r2_2026-11-28/KEY_SOURCE.tsv` by
  the frozen builder; `key/gloss_key_r2.tsv`), with the gloss key's code K split into K1 (l) and K2 (p);
- 12 values from legible words of the pencil decipherment of 106r lines 9-10 (and "con" over 11.7). The key gives
  12 of the 14 legible pencil words exactly; the other two are o[b] (10.3) and the circle order of animi (10.10).
  Over 9.3 the pencil shows only "...od", and over 10.6 no word is legible; neither is used;
- 4 values inferred in this letter: the triangle with a stem (o, 3 places), the plain cross (c, 5 places), the
  flicked circle (r, same family as SA) and the barred n at 106r 21.8 (b).
Five values differ from the gloss key: four from the pencil, 4 = a (gloss key s), q/ = q (gloss key a), K2 = p
(gloss key K = l), 8 = con (gloss key m); and H = b at its one place (106r 21.8, a barred n), where the gloss key has
H = q (22 occurrences in the glossed letters, 13 of them q). The b is a sense value, and habere counts as a marked
word. In addition 7 = et, where the gloss stands "&" but the one-letter builder gave t.

**Walder's key.** Anton Walder printed a reconstruction of this cipher in "Der letzte Ritter als erster
Verschlüssler im Reich", in Rous and Mulsow (eds.), *Geheime Post* (Duncker & Humblot, 2015), pp. 121-136, Abb. 1
(p. 121), from the letter of 1 June 1513 (our key letter 29-2-57), with a full transcription of that letter.
https://doi.org/10.3790/978-3-428-54417-2. His table is cited, not copied here. Our gloss key was frozen and stamped
on 28 Nov 2026, before his chapter was seen (3 Dec 2026). The round-3 and round-4 shape chart, the readings of
3-5 Dec and the identifications of the arrow (the Pope), the wavy strokes (Venice) and the Virgo-like sign (the King
of Aragon, with his own query) used his table. Every value in `key/KEY_carpi1515.tsv` agrees with his table as we
read it, except z = s (not in his table), the plain cross (his c is a half cross) and the triangle with a stem.

## Held-out tests (28 Nov 2026), in `verification/`
Both tests were written, frozen and stamped before they were run, and run once. The stamps are FreeTSA RFC 3161
replies to the SHA-256 of each manifest; that the scores were measured after the stamp rests on our run logs
(`RUNS_LOG*.txt`) and file times. They are older than the `tools/holdout` form and are not re-scored by it.
- **Round 1** (`verification/r1_2026-11-28/`): key of 20 signs from the glosses of 33-2-3 only; held-out letter
  29-3-9 (July 1513, 570 groups, one reader). Manifest SHA-256 764e5253…22cf8, stamped 28 Nov 2026 18:41:41 UTC; run
  once at 18:41:47 UTC. Word-cover score 0.335 against a shuffled 99th percentile of 0.263 (median 0.184, maximum of
  1,000 shuffles 0.282); bar set in advance: above the 99th percentile and at least 0.30. **Passed.** Exact
  agreement with the gloss words: 0 of 340 (the reader's gloss-to-group placement was rough).
- **Round 2** (`verification/r2_2026-11-28/`): key of 27 signs from the glosses of 33-2-3, 29-2-57 and 29-3-9; held-out
  letter 29-2-94 (24 June 1513). Manifest SHA-256 de780964…53d766 (23 files), stamped 20:44:44 UTC; run once at
  20:44:53 UTC. Character similarity with the gloss lines 0.417 against a shuffled 99th percentile of 0.287 (median
  0.240, maximum 0.323); 48 lines. **Passed.** Whole groups equal to their gloss word: 3 of 135.
- Disclosed in each protocol: the lead agent had seen the pencil over 106r before round 1 (it suggested the two
  circles = n rule), saw a few gloss words of 29-2-94 before round 2, and ran one in-sample check on 29-2-57 before
  freezing round 2. The freezes were not posted to the freeze registry (#1023).
- What the tests show: the gloss key reads the 1513 hands far better than chance, letter by letter. They are not a
  test of this 1515 letter, whose hand differs (the s-sign) and which the round-1 key read weakly. The working key's
  values from the pencil and from this letter are not covered by any held-out test.
- `docs/_validate.py` on the unedited decryption (key values only, 1,558 sign tokens): see `outcome.validation` in
  `profile.json`.

## The reading
`decryption_carpi1515.txt` is the unedited output of `scripts/decode.py` with `key/KEY_carpi1515.tsv`. The reading
(`reading/reading_carpi1515.md`, with marks) and the English (`translation/34-1-41.md`) follow it. Counts
(`scripts/count.py`): 295 words; 10 unread code or figure groups; 2 pictorial code signs identified from Walder only;
12 words with a departure or a supplied letter (106r: o[b], conclusi[o]ne, cogn[o]scit, exer[c]i-tum, c[u]nctum,
Gallis[-s], aud[e]t, hab[e]re; 106v: discr[i]men, [f]edus, c[u]nctis, [a]); 9 slips kept as written. Strict read share
0.919; 0.959 if the 12 marked words count as read.

In short: Leo X delays publishing the league against France; he fears the French, who are already crossing the
mountains with their king; he doubts that the Swiss, almost alone, are equal to it; the Spanish army is held back;
so he pays in secret rather than declare himself. Had the Duke of Milan and the Swiss acted in time, "we would
surely not be in this difficulty"; it is the third or fourth month since the league should have been published.
He swears never to separate himself from the Emperor, but "seems more timid and cautious than is proper".

## Who read what before us
- **The glossators of the time** deciphered the sibling letters interlinearly; our key comes from their glosses.
- **Anton Walder** (2015; thesis 2014) reconstructed the key from 29-2-57 and printed it with a full reading of that
  letter. He does not treat 34-1-41 in the chapter.
- **A later pencil hand** (unknown, undated) deciphered 106r lines 9-10 of this letter: "...od sententia [m]ea facere
  / non differt ob eam quam ... causam nec tamen ex animi pravitate sed quia". This is an earlier partial reading of
  this letter. The blind readers were told to ignore it; the lead agent had seen it.
- **Hermann Wiesflecker**, *Kaiser Maximilian I.*, vol. 4 (1981), p. 583, endnote: "Carpi an KM ddo 1515 August 21 Rom
  (Wien HHSA, MaxAkt 34, fol. 106 ff.)". That folio is this letter (Konvolut 34-1 holds no other Carpi report; 34-1-34
  is Maximilian to Carpi, Wels, 21 Aug 1515), so the date there is a slip or mixes the two letters. Seen as a Google
  Books snippet only; the text page it annotates (about pp. 230-237) was not seen, so whether he paraphrased the
  cipher is not known.
- Searched without finding a reading: Pastor (*History of the Popes* vii, 1908, pp. 106-117; *Geschichte der Päpste*
  IV/1, pp. 74-76), Ulmann (*Kaiser Maximilian I.* ii, 1891, pp. 562-563), Lanz (*Actenstücke*, Einleitung pp. 164-165),
  Sanuto (*Diarii* XX-XXI), the Treccani entry on Alberto Pio (2015), HathiTrust and Google Books full text for seven
  Latin phrases of the reading, Mírka's review of *Geheime Post* (MIÖG 124, 2016) and Tomokiyo's Cryptiana.
- **Not seen:** Walder's thesis, *Kryptographie unter Kaiser Maximilian I.* (Innsbruck diploma thesis 2014; printed
  Saarbrücken: AV Akademikerverlag, 2015, ISBN 978-3-639-46730-7). The chapter names its sign inventory (pp. 83-86)
  and translation (pp. 99-114), all of the 1513 letter as far as the chapter shows; whether it treats other Carpi
  letters, this one included, is not known. Also not seen: Semper/Schulze/Barth, *Carpi* (1882); the *Memorie
  storiche di Carpi*; the 1981 Carpi conference volume; the text page of Wiesflecker vol. 4 (about pp. 230-237) that
  the p. 583 note annotates.

## Escalation
- [x] siblings: the glossed letters 33-2-3, 29-2-57, 29-2-94 and 29-3-9 transcribed blind and used for the key and the
  tests; 29-2-50 (about 200 glossed cipher lines) not transcribed.
- [x] clear-pages: the clear text around the cipher on fol. 106r-v read for context; it carries no decipherment.
- [x] known-keys: the gloss key (ours) and Walder's 1513 table compared sign by sign; the de Burgo key of
  maximiliana1510 does not apply (a different cipher).
- [x] print: Walder 2015, Wiesflecker 1981, Pastor, Ulmann, Lanz, Sanuto, Treccani, HathiTrust and Google Books
  (above); no reading found.
- [x] key-rebuild: the 1515 s-sign, the plain cross and the triangle with a stem added from this letter; key rebuilt
  by script.
- [x] retry: every unread group re-run with the rebuilt key; the figure and code groups stay unread.
- [x] siblings, second pass (19 Dec 2026, an AI agent of ours): the glossed sibling transcriptions already in this
  folder (`verification/r2_2026-11-28/KEY_SOURCE.tsv`, 684 groups of 33-2-3, 29-2-57, 29-3-9; the round-1 and round-2
  held-out files of 29-3-9 and 29-2-94) searched for the figures 2 and 5 and the Latin-looking m-signs. In the 1513
  hands 2 and 5 are ordinary letter signs inside words (5: 39 of 58 places in KEY_SOURCE mid-word), and the glosses
  give them no stable value (`key/gloss_key_r2_counts.tsv`: 2 = n 4, u 2, i 2, b, c, a; 5 = s 5, e 4, p 3, u 2, d 2
  ...). In this 1515 letter 5 never stands inside a word: it occurs only in `2 5` and once in 106r 15.8 after
  "matis". So in this hand 2 and 5 are code or marker signs, and the 1513 glosses cannot value them. No M1, MD, X5 or
  M2 shape is coded in the sibling transcriptions. The clear "{M.V.}" and the sign glossed "Mati v." / "Cesar..."
  (code H in the 1513 chart) in 33-2-3 and 29-2-57 show that the nomenclator had a sign for "Your Majesty", but its
  shape in the 1513 chart cannot be matched to MD, M1 or X5 without the images. Result: nothing valued.
- [x] known-keys, DECODE (19 Dec 2026): DECODE (de-crypt.org) searched for Carpi, Pio, Alberto and Maximilian: no
  record of Alberto Pio or of the Maximiliana series (the "Carpi" hits are the 1677 Marques de Carpio letters,
  `carpio1677`). Tomokiyo was searched before (above).
- [ ] print, new lead (19 Dec 2026, not reached): the University of Pennsylvania, Kislak Center, Ms. Coll. 637,
  Alberto Pio correspondence 1512-1523 (125 items, 144 leaves; about half Pio to Maximilian or his officials, in
  Latin; some with seals; digitised on Colenda, e.g. https://colenda.library.upenn.edu/catalog/81431-p35718d9c), and
  its edition: Anna Maria Ori and Luciana Saetti (eds.), *Alberto Pio da Carpi e l'arte della diplomazia. Le "lettere
  americane" e altri inediti* (Carpi: Fondazione Cassa di Risparmio di Carpi, 2015; ISBN 9788890414374), 126 letters
  transcribed by Saetti, with research in Vienna among other archives; the Fondazione also put a transcription
  online. Known from search-engine summaries only: the Penn pages, the Fondazione's site, issuu and the AIS images
  could not be fetched from this session (the network refused the hosts). If any Penn letter is in this cipher with a
  gloss, or the volume prints a deciphered 1515 letter, it may value the open codes.

## Remaining gaps
- figure and code groups "2 5", "2", M1, MD, X5 (106r 9.2 and 15.8 in part; 106v 10.10, 10.11, 11.8 in part, 11.10, 12.6, 13.8) - blocker: open-codes; no key material held: the four glossed siblings give 2 and 5 no value and do not show M1, MD or X5 (second pass, 19 Dec 2026); each occurs one to five times, too few to value from the sense alone; "2 5" opens and closes the passage and may be a marker. Key material that may exist but is not held: Walder's thesis sign inventory (pp. 83-86), the glossed sibling 29-2-50, Penn Ms. Coll. 637 and the Ori-Saetti edition (above), none reachable from this session
- pictorial signs AR (Pope), ZZ (Venice) and M2 (King of Aragon?) at 106r 15.10, 106v 2.9, 10.13, 12.8 - blocker: open-codes; identified only from Walder's description of the 1513 cipher, not from any gloss we hold; no glossed occurrence in the sibling transcriptions here; the sense fits each (the Pope as the subject of "foedus publicare non recusasset", Venice as the enemy "adversus" in 1515, Aragon beside the Emperor in the league) but that is not a reading

Untried material in the same series (not an unread piece of this letter): the glossed sibling 29-2-50 (AIS ID
4601578, about 200 cipher lines), not transcribed. It could test the 1515 values (z, the plain cross, the triangle
with a stem) against a gloss if it is in the same hand. On 19 Dec 2026 its images could not be fetched (the AIS host
is not allowed in that session's network), so it stays untried. Also untried for the same reason: Penn Ms. Coll. 637
and the Ori-Saetti edition (`## Escalation`).

## Transcription doubts
- 8 or b (106v 2.1) - read: b (versare-mur); checked: image, decode, transcription; blind readers H and R5 wrote b, the lead agent 8; the sign is a small loop on a short neck over a larger body, like the b of 106v line 1, unlike the compact 8 at 12.3
- triangle and two uprights (106r 10.3) - read: o[b]; checked: image, decode, transcription; three readers wrote `D i i`; the pencil has "ob"; unresolved, kept as a departure
- cross (106r 16.12) - read: exer[c]i-tum; checked: image, decode, transcription; blotted, Y1 (d) by C and R5; departure
- circle (106r 20.7) - read: aud[e]t; checked: image, decode, transcription; a plain circle (a) on the image; Carpi's slip or ours, kept marked
- barred n and its circle (106r 21.8) - read: hab[e]re; checked: image, decode, transcription; R5 wrote `g o i H o CX1 X2`, C `g o H o CX1 + o`; the b is clear in both, the e is from the sense
- loop and dotted upright (106v 2.6) - read: discr[i]men; checked: image, decode, transcription; R5 wrote the loop as alpha with no upright
- phi (106v 2.10) - read: [f]edus; checked: image, decode, transcription; R5 also wrote phi at 2.8 (abfuisset), where H and the settled file have the 9-like f
- flicked circle (106v 10.8) - read: [a]; checked: image, decode, transcription; both blind readers wrote the flicked circle (r)
- z or 4 (106v 3.3) - read: z (sed); checked: image, decode, transcription; R5 wrote 4; H and the lead agent z
- tied or flicked circle pairs (106v 1.1, 5.9, and about 20 other places) - read: tied pair = n; checked: image, decode, transcription; R5 and the 106v checker wrote a circle whose top stroke runs into the next as `s o`; on recheck these are tied pairs (the chart's rule), so no value changes
- circle runs (106r and 106v, 10 places) - read: the order of a and n from the sense; checked: image (106r 23.8 manu, by the review), decode, transcription; the circles are evenly spaced, so the key cannot tell a+n from n+a

## Checks
First cold check, 6 Dec 2026, by an AI agent of ours (Claude Opus 5.5) that built none of rounds 1-4 (keys,
transcriptions, tests, readings). The same agent then packaged this folder: it wrote `scripts/build_key.py`,
`decode.py` and `count.py` and settled 106v 2.1, so those are not covered by its own check:
- every script of the four rounds rerun twice from clean copies of the work folders: the round-1 and round-2 key
  builders (keys byte-identical to the frozen keys), both held-out scorers (RESULT files identical: 0.3345/0.2625 and
  0.417/0.2868), the round-3 and round-4 decoders, comparison and settlement scripts; both runs identical;
- both manifests verify (22 and 23 files) and both FreeTSA replies verify with `openssl ts -verify` against the
  FreeTSA certificates kept beside them (18:41:41 and 20:44:44 UTC, 28 Nov 2026);
- the 5 Dec transcription freezes verify (`verification/transcription_freezes_2026-12-05/`), except the first
  round-4 freeze of 12:24:45 EST, superseded 17 seconds later after a label fix in the settlement script (no sign
  decision changed); it is not included;
- the reading was checked word by word against the decode: every letter not from the key is marked;
- a further blind reader (R5, frozen 20:59 EST 5 Dec before any comparison) agreed with the settled 106v lines 1-9
  and 13 on 567 of 580 values. The comparison (`verification/transcription_freezes_2026-12-05/blind_R5/compare_R5.py`,
  output `DIFF_R5.tsv`) compares values, not shapes: it first maps codes that give the same value (SA and CX1 = r,
  Y2 and + = c, which are different shapes in the chart), R5's name AR for the reversed epsilon, and R5's `s o` for a
  tied pair of circles. Of 13 groups on 106r, 10 agree. One difference changed the reading (106v 2.1, above).

Second cold check, 6 Dec 2026, by an AI agent of ours (Claude Opus 5.5) that built no part of this folder: reran
`build_key.py`, `decode.py` and `count.py` twice from a copy of the commit (output byte-identical to the shipped files),
recounted the reading with its own counter (same totals), reran `_validate.py`, the manifests, the stamps and the R5
comparison, and checked 106v 2.1 on the image (b holds: a tall sign, a small loop on a short neck over a larger body,
unlike the compact 8s at 5.6, 9.9 and 12.3). Its eight fixes, all in wording, citations and small files, are applied.

Repository checkers: `docs/_check_profile.py` valid; `docs/_check_terms.py` 0 hits; `docs/_check_writeup.py --gate`
0 new violations; `tools/holdout/check.py` valid (no `tools/holdout` results here); `docs/_validate.py` pass.
`docs/_check_reading.py`: marginal, 0.468 (52 of 111 sentences clean) for `reading/reading_carpi1515.md`, and 0.293
for the raw decryption. The checker reads the reading's table rows as a raw decode and scores against its Latin word
list, so it measures this file's format and that list as much as the Latin; the line-by-line reading and the
translation are the record. `docs/_check_writeup.py carpi1515`: written up on 6 Dec 2026 (page `docs/carpi1515.html`; a person's check of the signs against the images is still owed).

## Files
- `transcription/106r_settled.tsv`, `106v_settled.tsv`: the settled transcriptions (shape codes of
  `transcription/SIGN_CHART.md` and its v2 revision); `106v_settle_decisions_v3.tsv`; `raw/`: readers A and B of
  106r, their comparison, C's settlement rules.
- `verification/transcription_freezes_2026-12-05/`: the frozen transcriptions of 106v (H, the lead agent, the settled
  versions and decisions), the 106v lines 10-12 check and R5, each with its SHA-256 freeze.
- `key/KEY_carpi1515.tsv` (with the basis of each value), `key/gloss_key_r2.tsv` and counts: built by
  `scripts/build_key.py`.
- `scripts/decode.py` writes `decryption_carpi1515.txt` and `decryption_groups.tsv`; `scripts/count.py` counts the
  reading; `validation.tsv` is the input of `docs/_validate.py`.
- `verification/r1_2026-11-28/`, `verification/r2_2026-11-28/`: the two frozen held-out tests as stamped (protocols,
  keys, transcriptions, word lists, scripts, manifests, `.tsq`/`.tsr`, certificates, results). Their scripts are the
  frozen copies, run from inside those folders; one of them (`build_lexicon.py`) names the local paths of the printed
  texts it was built from.
- `.gitattributes` keeps line endings unchanged, so the recorded hashes hold.
