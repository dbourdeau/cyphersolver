# János Pápai (Belgrade) to Ferenc Rákóczi II, 6 March 1710: the graphic-sign passages (`papai1710`, catalogue 46, DECODE R731)

Status: in progress. The key is known: the signs are those of Kálmán Thaly's printed table T.Rak.100. Decoded in part, not read: 189 of 371 signs (51%) have a letter that the table allows.
Next step: a new transcription from the images with the table beside it.

[Signs](R731_signs.txt) · [match of our sign codes with the table](key_match.tsv) · [letters under the signs](alignment.tsv) · [script](decode.py) · [output](decryption.txt) · [Hungarian](reading.md) · [English](translation.md) · [the table](../rakoczi1704b/trak100_table.tsv)

Split on 14 Oct 2026 from `papai1706` under the one-key rule (George Lasry, 14 Oct 2026): one entry per key. The old
entry (catalogue 46) joined this letter with Pápai's eleven numeric despatches, which are in the envoy key DECODE
R580/R581. Those are a different cipher, with their own page ([`targets/papai1706/`](../papai1706/),
docs/papai1706.html). Catalogue entry 46 was restored on 14 Oct 2026, narrowed to R731, as "attempted, open". The
images (`img/`, git-ignored, not in the public domain) stay in the main checkout `targets/papai1706/img/`
(IMG_R731_I4153-4155, key image R581 3842). `solve731.py` trains its model on the deciphered letters in
`../papai1706/*read.txt`; `../papai1706/retry_groups.py` imports it from here.

## The key (26 December 2026)

Andrew Sabo, with Claude, issue #4216, saw that our descriptions of the signs are those of Thaly's table for the letters of Rákóczi and Bercsényi (Archivum Rákóczianum I/4, 1875), tabled here in [`targets/rakoczi1704b/`](../rakoczi1704b/) by Vincent Johansson. The match alone is new.

- One code of our transcription often covers two or more signs of the table (`:` = o, s, v or g). Which letter stands was chosen by the Hungarian, so the letters are not independent proof.
- `w` = n rests on the text only; the shape does not match.
- `z` in line P1a-3 is not a cipher sign: on the image it looks like part of the clear word *az*. So the table's z has no support here.
- Six letters go against the table, all in doubtful words.
- Test (`python decode.py --check`): 189 signs agree; with the letters shuffled over the codes 5,000 times 20 do on average and 109 at best.

The review of 26 December 2026 (an AI agent) compared the first block with the image: in *fejedelem* the sign for l is a wave over a bar, clearly different from the double bar for c, and the open square is d. So the images do separate signs that our transcription put together. The other blocks were not compared.

Words that fit both signs and sense (contributor): Rákóczi fejedelem embere; hanem csak titkon; Arnótok; Moldova felé; titkon; Arnót dolga is; oly titkos módalitás; Ómer Agának megírtuk; Constantinápolban. Lines P1b-1, P2b-1, P2b-2 and P2c-3 have no word.

The earlier solver run failed because the transcription merged signs, not because the text is not Hungarian.

## The letter

R731 = MNL OL G15 Caps. H Fasc. 226, pp. 31–33: 6 March 1710, Landor Fejérvár (Belgrade), signed *Pápai János*.
Written in clear except six short passages in a graphic alphabet of perhaps 25 signs (∂, π, m-like, q, ÷, =, "11",
with colons), about 350 signs in all, on p. 1 (three passages) and pp. 2–3 (three). DECODE has no transcription.
Lead checked: the top-left corner of the key copy R581 carries a line of signs of the same family (δ, ♀, ⊔, =, :),
which the DECODE transcriber noted as "symbols which do not occur in the key itself". Read the right way up it is a
line of cipher, not an alphabet, so it gives no key.

## What was tried in September, before the key was known

The six passages were transcribed from the images at 1.8–1.9× zoom into `R731_signs.txt` (about 330 signs, 15 sign
types plus dot clusters). The transcription is tentative: the low swash stroke may be a pen link rather than a sign,
and the dots above and below the bars (÷, ∴, ::) were collapsed into one token, although they may be vowel marks.

`solve731.py` is a swap-annealing substitution solver with a 4-gram model trained on Pápai's deciphered letters.
On a control (Pápai's own text cut to the same line lengths and enciphered at random) it recovers the text exactly
(−8.96 per 4-gram, against −8.87 for real text). On R731 it reaches only about −10.1 under every reading tried:
as transcribed, dots dropped, swash dropped, reversed. So R731 is not a simple Hungarian substitution *on this
transcription*. Either signs are merged in it or the dot patterns carry letters. Neither can be settled from the
2448-px camera images. The recurring group `~n~s` has the letter pattern of *Pasa* read backwards, but this
did not lead to a key.

Print: Benda (ed.), *Pápai János törökországi naplói* (Budapest: Szépirodalmi, 1963, Magyar Századok) is not online
(antiquarian copies only); whether it prints these passages deciphered is not known.

## Log

- 2026-09-21: images fetched at full resolution; R581 corner line checked; transcription; control and solver runs; closed unread.
- 2026-10-14: split from `papai1706`; `R731_signs.txt` and `solve731.py` moved here.
- 2026-12-26: key matched (issue #4216); first block compared with the image; status changed to in progress.

## Remaining gaps

- all six passages: 182 signs without a sure letter - blocker: workable (transcribe the images again with the table: dot counts, box with and without a tail, double bar against wave over bar, circle over cross against loop over cross)
- the Hungarian words - blocker: workable (a reader of Hungarian should check them after the new transcription)

## Escalation

- [x] siblings: letters in the same key are in `targets/rakoczi1704b/`
- [x] clear-pages: the clear sentences round the passages were used
- [x] known-keys: T.Rak.100 fits; R580/R581/R452 are numeric
- [ ] print: Benda (ed.), *Pápai János törökországi naplói* (1963), was not seen
- [x] key-rebuild: not needed
- [ ] retry: new transcription from the images with the table, then decode all six passages again

## Provenance and licence

Match, alignment, Hungarian and English: Andrew Sabo, with Claude, issue #4216, CC BY 4.0. Table: Thaly 1875, tabled by Vincent Johansson. `decode.py` was written by the review. The images are not in the public domain and are not shown.
