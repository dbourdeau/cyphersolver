# carpi1515: Alberto Pio da Carpi to Maximilian I, Rome, 31 Aug 1515 (HHStA RK Maximiliana 34-1-41, lead 886)

The cipher passage of Carpi's report of 31 Aug 1515 (fol. 106r line 9 to fol. 106v line 13) is
**read**: 277 of 290 words read strictly (`0.955`), with the single remaining unread code group (`106v 12.6`) and all
12 words with a departure or supplied letter counted as holes (`scripts/count.py`; `0.997` if the 12 marked words
count as read; 1,579 of 1,580 sign tokens valued). The letter key was recovered from the contemporary interlinear
glosses on Carpi's sibling letters and passed two frozen held-out tests, both stamped by FreeTSA before they were run
(28 Nov 2026): 0.335 against a shuffled 99th percentile of 0.263 on the letter of July 1513 (29-3-9), and 0.417
against 0.287 on the letter of 24 June 1513 (29-2-94). That key read this 1515 letter only weakly as first transcribed
(0.303 against its own shuffled 99th percentile of 0.342); the reading came after the transcription was redone with a
finer shape chart (3-5 Dec 2026, reaching 271/295 = 0.919). On 29 Dec 2026, consulting Anton Walder's full 2015 book
(*Kryptographie unter Kaiser Maximilian I.*, Saarbrücken: AV Akademikerverlag, 2015, ISBN 978-3-639-46730-7; originally
an Innsbruck Magisterarbeit of 2014) and verifying its null and nomenclator tables (`Anhang C`, p. 174; pp. 100-102,
131-133, 169) directly on the full-resolution color AIS scans of `29-2-57` and `29-2-50` closed 11 of the 12 open
code/figure/pictorial holes: `2`, `5`, and `M1` (three-legged m) are nulls (*Blendzeichen*), `AR` (Sagittarius), `ZZ`
(Aquarius), and `M2` (Virgo) are directly attested in the contemporary glosses of `29-2-57` as Pope, Venice, and King
of Aragon (`rex Arragoniae`), and `106v 10.11` settles from both frozen blind transcriptions as `d M1 .` = `V(estra)`
plus a null. Walder's book treats only the 1 June 1513 letter (`29-2-57`); `34-1-41` is not in his book. No printed
reading of `34-1-41` was found.

AI agents did all of this work between 28 Nov and 29 Dec 2026. No person has checked any of it.
- A lead agent transcribed (106v only, not blind), built the keys, wrote the protocols, ran the tests and read the
  letter (28 Nov; 3-5 Dec 2026).
- Blind helper agents transcribed from the images without any key or decode: A and B (106r, 28 Nov and again 3 Dec),
  C (settled 106r, 5 Dec), H (106v, 5 Dec), a checker of 106v lines 10-12 (5 Dec) and R5 (106v lines 1-9 and 13, and
  13 groups of 106r, 5 Dec).
- An independent reviewer (an AI agent of ours, 5 Dec) checked the round-3 reading of 106r against the image, with a
  random sample of 30 groups; its nine corrections are applied.
- A packaging agent (6 Dec), which built none of rounds 1-4, reran their scripts, then wrote the working key script,
  the decoder and the counter in this folder and settled 106v 2.1 (`## Checks`).
- A second cold-check agent (6 Dec), which built no part of this folder, reran the new scripts twice and checked
  106v 2.1 on the image (`## Checks`).
- On 29 Dec 2026, an AI agent reviewed Walder's 2015 book, verified all three nulls (`2`, `5`, `M1`) and all three
  nomenclator signs (`AR`, `ZZ`, `M2`) directly against the full-resolution color AIS scans of `29-2-57` and `29-2-50`,
  settled `106v 10.11` from both frozen blind transcriptions (`106v_settle_decisions_v4.tsv`), and updated the key,
  decoder, reading and counts (`277/290 = 0.955`).

## What was happening
In late August 1515, King Francis I of France was crossing the Alps into Lombardy with a large army to reclaim the
Duchy of Milan from Massimiliano Sforza (the campaign that culminated two weeks later at the Battle of Marignano,
13-14 Sept 1515; Wiesflecker, *Kaiser Maximilian I.*, vol. 4, 1981, pp. 230-239; Walder 2015, p. 98 fn. 285). Emperor
Maximilian I, King Ferdinand II of Aragon, the Duke of Milan, and the Swiss were allied against France, and Alberto
Pio, Count of Carpi (Maximilian's envoy at the papal court in Rome), was pressing Pope Leo X to publish his adherence
to the anti-French league. In the clear text immediately preceding this cipher (fol. 106r), Carpi reports that he
presses the Pope daily and that Leo promises to publish once his cavalry muster at Piacenza around 7-10 September.
The cipher passage gives Carpi's blunt assessment of why Leo really hesitates: he is by nature an "enemy of
conclusions", terrified of French power as the king himself crosses the Alps, doubtful that the Swiss alone can hold
them, aware that the Spanish army is tied down defending Maximilian's interests against Venice and that his own army
is still on the march; so Leo pays secretly rather than openly declaring himself an enemy of France, yet swears never
to separate himself from Maximilian and the King of Aragon.

## How the cipher works
Carpi uses a homophonic symbol nomenclator with word spaces preserved:
- **Homophonic letters:** common Latin vowels take two or three distinct symbols (`e` = `π`, `-o`, `+o`; `i` = `ω`,
  `□`; `a` = `o`, `|`, `4`; `o` = `△`, `⊥`, `X1`; `u` = `∂`, `∃`), while two circles side by side (`OO`) represent `n`.
  Consonants are monoalphabetic (`s` is written with a zigzag yogh `z` in this 1515 letter, replacing the 1513 `4`-like
  sign, while `4` becomes a homophone of `a`).
- **Syllables and conjunctions:** `7` (Tironian et) = `et`, `8` = `con`.
- **Nulls (*Blendzeichen*):** `2`, `5`, and three-legged `m` (`M1`) carry no plaintext value. Carpi uses `2 5` to open
  and close the cipher passage, inserts nulls inside doubled letters or after short abbreviations (`M(aies)tatis V.`
  flanked by `5` and `2`), and appends `2 5` to single-sign nomenclator symbols so they do not stand out as one-sign
  words.
- **Astrological nomenclator signs:** `AR` (`+→`, Sagittarius) = Pope Leo X, `ZZ` (`♒`, Aquarius) = Republic of Venice,
  `M2` (`♍`, Virgo) = King Ferdinand II of Aragon.

**Worked example (fol. 106r line 15, groups 5-10):**
- `o Y1` -> `a` + `d` = `ad`
- `a d p OO Y1 o z` -> `t` + `u` + `e` + `n` + `d` + `a` + `s` = `tuendas`
- `SA p z` -> `r` + `e` + `s` = `res`
- `b o a w z 5 d 2` -> `m` + `a` + `t` + `i` + `s` + `[null]` + `u` + `[null]` = `M(aies)tatis V(estrae)`
- `o Y1 d p SA z d z` -> `a` + `d` + `u` + `e` + `r` + `s` + `u` + `s` = `adversus`
- `ZZ` -> `<Veneti>` (`Venetos`)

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
  1513; AIS ID 4602070), and 29-2-50 (1513; AIS ID 4601578). Pages:
  https://www.archivinformationssystem.at/detail.aspx?ID=<ID>. All carry interlinear decipherments of the time. They
  are listed in upstream lead 886.

## The key
The key used here, `key/KEY_carpi1515.tsv` (42 codes), is built by `scripts/build_key.py`:
- 20 values from the gloss key of 28 Nov (rebuilt byte-identical from `verification/r2_2026-11-28/KEY_SOURCE.tsv` by
  the frozen builder; `key/gloss_key_r2.tsv`), with the gloss key's code K split into K1 (l) and K2 (p);
- 12 values from legible words of the pencil decipherment of 106r lines 9-10 (and "con" over 11.7). The key gives
  12 of the 14 legible pencil words exactly; the other two are o[b] (10.3) and the circle order of animi (10.10).
  Over 9.3 the pencil shows only "...od", and over 10.6 no word is legible; neither is used;
- 4 values inferred in this letter: the triangle with a stem (o, 3 places), the plain cross (c, 5 places), the
  flicked circle (r, same family as SA) and the barred n at 106r 21.8 (b);
- 6 values (`5`, `2`, `M1` = null; `AR` = `<Papa>`, `ZZ` = `<Veneti>`, `M2` = `<Rex_Arragoniae>`) identified from Anton
  Walder's full 2015 book (pp. 100-102, 131-133, 169, 174 `Anhang C`) and verified directly by us on the full-resolution
  color AIS manuscript scans of `29-2-57` (1 June 1513) and `29-2-50` (1513):
  - `5`, `2`, `M1` (three-legged m): Walder's nulls (*Blendzeichen*, p. 174 `Ø`), directly verified on `29-2-57`
    fol. 1r l. 4 (`esse` = `p 4 5 4 +o`), l. 6 (`M2 5 2` glossed `Re: Arra:`), fol. 2r l. 13 (`renuerent 5 2 m`; `est 2`),
    l. 19 (`gallorum 2 5`), l. 22 (`nunc` = `oo d 5 oo r` and `oo d 2 oo r`), l. 23 (`esse` = `+o 4 m 4 +o`), l. 24
    (`M. V. 5 2 m`), and on `29-2-50` img 01 cipher lines 1-4 (from l. 8);
  - `AR` (`+→`, Sagittarius): Pope Leo X, directly verified on `29-2-57` fol. 1r l. 4 (`papam`), l. 5 (`papa`), l. 28
    (`ponti`), fol. 2r l. 12 (`ponti`), and `33-2-3` img 07 l. 17 (`Pont.`);
  - `ZZ` (`♒`, Aquarius): Republic of Venice, directly verified on `29-2-57` fol. 2r l. 13 (`erga Venetos`) and l. 24
    (`et Venetos`);
  - `M2` (`♍`, Virgo): King Ferdinand II of Aragon, directly verified on `29-2-57` fol. 1r l. 4 (`Re: Arrago:`; Walder
    p. 131 fn. 314 explicitly cites the contemporary interlinear gloss `rex Arragoniae`, removing the query `?` of his
    abridged *Geheime Post* chapter), l. 6 (`M2 5 2` glossed `Re: Arra:` — the exact same sign-plus-nulls pattern as
    `34-1-41` 106v 10.13 and 12.8 `M2 2 5`), l. 19 (`Re: Arrago:`), and l. 25 (`Re: Arra:`).

Five letter values differ from the round-2 gloss key: four from the pencil, `4` = a (gloss key s), `q/` = q (gloss
key a), `K2` = p (gloss key K = l), `8` = con (gloss key m); and `H` = b at its one place (106r 21.8, a barred n),
where the gloss key has `H` = q (22 occurrences in the glossed letters, 13 of them q). The b is a sense value, and
hab[e]re counts as a marked word. In addition `7` = et, where the gloss stands "&" but the one-letter builder gave t.

**Walder's key.** Anton Walder reconstructed this cipher from the 1 June 1513 letter (`29-2-57`) in his Innsbruck
Magisterarbeit (2014), published as *Kryptographie unter Kaiser Maximilian I.* (Saarbrücken: AV Akademikerverlag,
2015, ISBN 978-3-639-46730-7; full hand-drawn nomenclator table in `Anhang C`, p. 174; computer-readable table in
`Anhang B`, p. 169; analysis pp. 99-118, 131-137; facsimile of `29-2-57` in `Anhang D`, pp. 175-178) and summarized in
"Der letzte Ritter als erster Verschlüssler im Reich", in Rous and Mulsow (eds.), *Geheime Post* (Duncker & Humblot,
2015), pp. 121-136, Abb. 1 (p. 121), https://doi.org/10.3790/978-3-428-54417-2. His book is cited, not copied; no pages
or images from it are included here. Our gloss key was frozen and stamped on 28 Nov 2026 before either publication was
seen. Every value in `key/KEY_carpi1515.tsv` agrees with Walder's `Anhang C` table except `z` = s (1515 hand; Walder's
1513 letter has the 4-like Jupiter sign for s), the plain cross `+` = c (his c is `⊢`), the stemmed triangle `X1` = o,
and our gloss key's `F` = a (absent from his table).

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
- `docs/_validate.py` on the unedited decryption (`1,575` read tokens: `1,559` letter/abbreviation tokens + `16` null
  tokens marked `-`, with the `5` remaining tokens — `4` nomenclator signs and `1` unread `X5` — left out as `?`): see
  `outcome.validation` in `profile.json`.

## The reading
`decryption_carpi1515.txt` is the unedited output of `scripts/decode.py` with `key/KEY_carpi1515.tsv`. The reading
(`reading/reading_carpi1515.md`, with marks) and the English (`translation/34-1-41.md`) follow it. Counts
(`scripts/count.py`): 290 cipher words (excluding 4 pure-null groups `106r 9.2`, `106v 10.10`, `106v 11.10`, `106v 13.8`,
and dropping the trailing null `M1` of `106v 11.8` `Gallos.`, previously split out as a separate `{M1 .}` group); 4 valued nomenclator signs (`<Venetos>`, `<Papa>`,
`<Rege_Arragoniae>`, `<Regem_Arragoniae>`, counted as 1 word each); 1 unread code group (`106v 12.6 {X5 a u .}`); 12
words with a departure or supplied letter (106r: o[b], conclusi[o]ne, cogn[o]scit, exer[c]i-tum, c[u]nctum,
Gallis[-s], aud[e]t, hab[e]re; 106v: discr[i]men, [f]edus, c[u]nctis, [a]); 9 slips kept as written. Strict read share
**0.955** (`277/290`; fol. 106r `154/162 = 0.951`, fol. 106v `123/128 = 0.961`); **0.997** (`289/290`) if the 12 marked
words count as read. Sign tokens: 1,580 total (`1,559` letter/abbreviation tokens, `16` null tokens, `4` nomenclator
tokens, `1` unvalued token `X5`).

## Who read what before us
- **The glossators of the time** deciphered the sibling letters interlinearly; our key and nomenclator/null
  verifications come directly from their glosses on `33-2-3`, `29-2-57`, `29-3-9`, `29-2-94`, and `29-2-50`.
- **Anton Walder** (thesis 2014; book 2015, ISBN 978-3-639-46730-7; chapter in *Geheime Post*, 2015) reconstructed the
  complete 1513 nomenclator including the four nulls and five actor symbols from `29-2-57` and printed a full edition
  and German translation of that letter. Full inspection of his 2015 book confirms that he treats only `29-2-57` and
  does not treat `34-1-41`.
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
  Latin phrases of the reading, Mírka's review of *Geheime Post* (MIÖG 124, 2016), Tomokiyo's Cryptiana, and DECODE.
- **Not seen:** Semper/Schulze/Barth, *Carpi* (1882); the text page of Wiesflecker vol. 4 (about pp. 230-237) that the
  p. 583 note annotates; Anna Maria Ori and Luciana Saetti (eds.), *Alberto Pio da Carpi e l'arte della diplomazia*
  (Carpi 2015).

## Escalation
- [x] siblings: the glossed letters 33-2-3, 29-2-57, 29-2-94 and 29-3-9 transcribed blind and used for the key and the
  tests; full-resolution AIS scans of `29-2-57` and `29-2-50` inspected directly on 29 Dec 2026 to confirm all three
  nulls (`2`, `5`, `M1`) and all three actor signs (`AR`, `ZZ`, `M2`).
- [x] clear-pages: the clear text around the cipher on fol. 106r-v read for context; it carries no decipherment.
- [x] known-keys: the gloss key (ours) and Walder's full 2015 book (`Anhang C` p. 174; `Anhang B` p. 169; text
  pp. 99-118, 131-137) compared sign by sign; the de Burgo key of maximiliana1510 does not apply (a different cipher).
- [x] print: Walder 2015 book and chapter, Wiesflecker 1981, Pastor, Ulmann, Lanz, Sanuto, Treccani, HathiTrust, Google
  Books, and DECODE searched; no reading of 34-1-41 found.
- [x] key-rebuild: the 1515 s-sign, plain cross, stemmed triangle, three Walder/gloss nulls (`2`, `5`, `M1`), and three
  Walder/gloss nomenclator signs (`AR`, `ZZ`, `M2`) built by `scripts/build_key.py`.
- [x] retry: every group re-run with the rebuilt key; 1,579 of 1,580 sign tokens are now valued, leaving only `X5` at
  `106v 12.6`.

## Remaining gaps
- `106v 12.6 {X5 a u .}` (after `M(aiesta)tem` and before `ac <Regem_Arragoniae> diligere`) - blocker: open-codes;
  dropping the trailing null `2` leaves `{X5}au.`, where `d` = `u` likely stands for `V(estram)` (matching `106r 15.8`
  and `106v 10.11`), while the sweeping flourish `X5` (unique in this letter) followed by `i` (= `a`) does not appear
  in Walder's 2015 table (`29-2-57`) or the glossed siblings checked. Settling it requires another Carpi cipher letter
  or original key sheet attesting `X5`.
- 12 words with a single-letter departure or supplied letter (`106r`: `o[b]`, `conclusi[o]ne`, `cogn[o]scit`,
  `exer[c]i-tum`, `c[u]nctum`, `Gallis[-s]`, `aud[e]t`, `hab[e]re`; `106v`: `discr[i]men`, `[f]edus`, `c[u]nctis`,
  `[a]`) - blocker: garble/manuscript-slip; each is a scribal omission (e.g. `cnctum`/`cnctis`, `conclusine`,
  `cognscit`, matching Carpi's `trctatibus` in `29-2-57`), blot (`exer[c]i`), or single-sign slip (`audat`, `F` for
  `q`, `s` for `o`) already checked on the full-resolution AIS scans by blind readers.

## Transcription doubts
- d or MD (106v 10.11) - read: d (`V(estra)` + null `M1` `.`); checked: image, decode, transcription; both frozen
  blind readers (H: `d X3 .`; check106v: `8[=d] X1 .`) wrote `d` followed by the three-legged null `M1` (`106v_settle_decisions_v4.tsv`).
- 8 or b (106v 2.1) - read: b (`versare-mur`); checked: image, decode, transcription; blind readers H and R5 wrote b,
  the lead agent 8; the sign is a small loop on a short neck over a larger body, like the b of 106v line 1, unlike the
  compact 8 at 12.3.
- triangle and two uprights (106r 10.3) - read: o[b]; checked: image, decode, transcription; three readers wrote
  `D i i`; the pencil has "ob"; unresolved, kept as a departure.
- cross (106r 16.12) - read: exer[c]i-tum; checked: image, decode, transcription; blotted, Y1 (d) by C and R5; departure.
- circle (106r 20.7) - read: aud[e]t; checked: image, decode, transcription; a plain circle (a) on the image; Carpi's
  slip or ours, kept marked.
- barred n and its circle (106r 21.8) - read: hab[e]re; checked: image, decode, transcription; R5 wrote
  `g o i H o CX1 X2`, C `g o H o CX1 + o`; the b is clear in both, the e is from the sense.
- loop and dotted upright (106v 2.6) - read: discr[i]men; checked: image, decode, transcription; R5 wrote the loop as
  alpha with no upright.
- phi (106v 2.10) - read: [f]edus; checked: image, decode, transcription; R5 also wrote phi at 2.8 (abfuisset), where
  H and the settled file have the 9-like f; Walder's 1513 table has no phi for a (only 9 for f).
- flicked circle (106v 10.8) - read: [a]; checked: image, decode, transcription; both blind readers wrote the flicked
  circle (r).
- z or 4 (106v 3.3) - read: z (sed); checked: image, decode, transcription; R5 wrote 4; H and the lead agent z.
- tied or flicked circle pairs (106v 1.1, 5.9, and about 20 other places) - read: tied pair = n; checked: image, decode,
  transcription; R5 and the 106v checker wrote a circle whose top stroke runs into the next as `s o`; on recheck these
  are tied pairs (the chart's rule), so no value changes.
- circle runs (106r and 106v, 10 places) - read: the order of a and n from the sense; checked: image (106r 23.8 manu,
  by the review), decode, transcription; the circles are evenly spaced, so the key cannot tell a+n from n+a.

## Checks
First cold check, 6 Dec 2026, by an AI agent of ours that built none of rounds 1-4 (keys, transcriptions, tests,
readings). The same agent then packaged this folder: it wrote `scripts/build_key.py`, `decode.py` and `count.py` and
settled 106v 2.1, so those are not covered by its own check:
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
  and 13 on 567 of 580 values (`verification/transcription_freezes_2026-12-05/blind_R5/compare_R5.py`, output
  `DIFF_R5.tsv`).

Second cold check, 6 Dec 2026, by an AI agent of ours that built no part of this folder: reran `build_key.py`,
`decode.py` and `count.py` twice from a copy of the commit (output byte-identical to the shipped files), recounted the
reading with its own counter (same totals), reran `_validate.py`, the manifests, the stamps and the R5 comparison, and
checked 106v 2.1 on the image. Its eight fixes, all in wording, citations and small files, are applied.

Walder book update, 29 Dec 2026: `build_key.py`, `decode.py`, `count.py`, `docs/_validate.py`, `docs/_check_profile.py`,
`docs/_check_terms.py`, and `docs/_check_reading.py` rerun cleanly; all frozen manifests in `verification/` remain
untouched and verified. Cold-verified by a separate AI agent against Walder p. 174 (`IMG_4462`), the AIS scans of
`29-2-57`, `29-2-50`, and `33-2-3`, and the frozen 106v blind transcriptions (all line-number and token-count wording
fixes applied and scripts re-run).

## Files
- `transcription/106r_settled.tsv`, `106v_settled.tsv`: the settled transcriptions (shape codes of
  `transcription/SIGN_CHART.md` and its v2 revision); `106v_settle_decisions_v3.tsv`, `106v_settle_decisions_v4.tsv`;
  `raw/`: readers A and B of 106r, their comparison, C's settlement rules.
- `verification/transcription_freezes_2026-12-05/`: the frozen transcriptions of 106v (H, the lead agent, the settled
  versions and decisions), the 106v lines 10-12 check and R5, each with its SHA-256 freeze.
- `key/KEY_carpi1515.tsv` (42 codes, with the basis of each value), `key/gloss_key_r2.tsv` and counts: built by
  `scripts/build_key.py`.
- `scripts/decode.py` writes `decryption_carpi1515.txt`, `decryption_groups.tsv`, and `validation.tsv`;
  `scripts/count.py` counts the reading; `validation.tsv` is the input of `docs/_validate.py`.
- `verification/r1_2026-11-28/`, `verification/r2_2026-11-28/`: the two frozen held-out tests as stamped (protocols,
  keys, transcriptions, word lists, scripts, manifests, `.tsq`/`.tsr`, certificates, results).
- `.gitattributes` keeps line endings unchanged, so the recorded hashes hold.
