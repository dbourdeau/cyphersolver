# Zante committee notes of 1825-26 in an invented sign alphabet (Benaki Museum, acc. no. 1/26 to 1/31)

Status: in progress. Read in part; key partial and **not validated**. Two pre-registered tests on the lower part of 1/26 gave
0.5929 and then 0.7015 against a bar of 0.80; a third pre-registered test found that 1/30 is written with another
repertoire of signs, so the key does not apply to it and 1/30 is not read. Next step: a better transcription of the
doubtful signs against the images, and a test on a piece by the same hand that has never been decoded (none is left
among the six pieces).

**No claim of priority is made.** The museum's notices already give the writer, the addressee, the dates and the
nature of these pieces, so somebody read them or had a key. What this folder adds is a sign table, sign-by-sign
transcriptions, the unedited decryptions, partial readings, and three timestamped tests with their results as
measured.

## Documents

Six pieces of the Benaki Museum (Athens), Historical Archives, "Συλλογή εγγράφων Φιλικής Εταιρείας" (accession no. 1,
1818-1827, 32 documents, gift of G. Ladas), acc. no. (Αρ. Εισ.) 1/26 to 1/31, shown on the portal
1821.digitalarchive.gr as items 2334 to 2339. The inventory of the collection describes, for 1825-1826, "documents and
diplomas of Nikolaos Kalyvas as a member of the secret society 'Ιερό Σώμα'". According to the museum's notices the
writer is Spyridon Metaxas and the addressee N. Kalyvas, of the ephorate (committee) of Zante.

| piece | portal item | what it is (as read here; the museum's notice agrees where stated) | transcribed signs |
|---|---|---|---|
| 1/26, recto and verso | 2334 | letter "to the brotherly ephorate of Zante", 1826 (the museum: financial matters) | 628 (l. 1-11, l. 15-26, verso) |
| 1/27 | 2335 | receipt, 21 May, year not read | 110 |
| 1/28 | 2336 | receipt, 15 January 1825 | 110 |
| 1/29 | 2337 | receipt, 2 February 1826 (the museum gives the same date) | 178 |
| 1/30, recto and verso | 2338 | another hand; **not read** | 1 587 in the blind transcription of test 4 |
| 1/31 | 2339 | three receipts for travel expenses, 10 February, 6 April, 18 May, year not read (the museum: receipts for travel expenses) | 278 |

**Images.** Images of the Benaki Museum, used for private study; their conditions of reuse were not confirmed, so no
image and no crop is committed here, in the validation folder included. The reference boards (`ref/`) and the image
folders named in the French working files are private and are not part of this folder.

## The system

- Simple substitution, one sign for one letter, on Greek written phonetically: ι also for η, υ, ει, οι; ε for αι; ο
  for ω; no separate sign met for η, ω or ψ; γκ written νκ. ου is written ο + a two-lobed sign (S40).
- Words are separated by blanks, and groups often by a dot on the line. Numbers are Arabic numerals in clear, framed
  by small dots. Each receipt ends with a drawn frame holding digits (3 8 2 2 and the like) and the signature.
- Signs are cursive invented shapes (hooks, "fractions" with a dot, loops), several with a mark above or below. The
  marks are noted as seen; in the training pieces only one of them changes the letter (the flat x S08 / S08.1b = ρ
  against the narrow antenna form S08.ta = ε).
- 41 tokens (24 base shapes) in `key.tsv`: 26 sure, 14 probable, 1 open (S18).

## How the key was obtained

All of the work was done by AI agents (Claude Fable 5.2; two readings by Claude Opus 5.5) on 7 December 2026.

1. **Key v1** (about twenty letters), from the receipts 1/27, 1/28, 1/29 and 1/31: the receipt formula repeats from
   piece to piece (the word for "thalers" five times, the closing word, the signature). The names Metaxas and Kalyvas
   were known beforehand from the museum's notices; the given name "Σπιρίδον" was conjectured before the notices were
   read. The working file does not record this initial derivation step by step. Applied as it stood to the top of 1/26,
   the key gave "πρὸς τὴν ἀδελφικὴν ἐφορίαν", which agrees with the museum's notice. 1/30 recto did not read.
2. **Key v2** (55 tokens), by a training agent on 1/27, 1/28, 1/29, 1/31 and the top of 1/26: ξ and ζ separated from
   λ and ι as signs of their own. Frozen before test 1 (`validation/validation/CLE-V2.tsv`).
3. **Key v3** (41 tokens, this folder's `key.tsv`), by a fresh agent on the same training pieces only (1/26 cut below
   l. 11 by program before any viewing): lines straightened and segmented, signs clustered by shape (HOG, Hu moments,
   skeleton; agglomerative clustering), every decision of merging or splitting taken by eye on the boards, the clusters
   serving as a hint (purity 0.82 where about a hundred clusters remain: the hand is too variable for the clustering
   to recover the classes alone). New: S40 (two-lobed sign, the υ of ου, 31 occurrences), S41 (barred x, χ, probable).
   Merged: S12 into S06, S33 into S15. Fourteen tokens that were marks of a neighbouring line or sign removed.
   Coverage of the training pieces: 959 of 967 signs given a letter.

Letter frequencies under v3 have the profile of phonetic Greek (ο, ι, α, ε, then ν, σ, τ, ρ, κ); δ, φ, ξ, ζ, β are
over-represented, as the formula explains (διά, ταξιδίου, ἔφορον, ὑποφαίνομαι, Μεταξάς, Ζάκιθο, ἔλαβα).

## What is read and what is not

Marks in the reading files: `[x]` supplied, `[?word]` probable, `[...]` unread. Word counts are the author's own, over
the reading files.

- **1/27** (`reading_1.27.md`): "I received from the ephor of Zante twenty thalers for the need of my journey to
  Corfu, and I sign. Zante, the 21st of May." Signature "ἀ. ς. Σπιρίδον Μεταξάς". 24 words, 18 unmarked.
- **1/28**: "I received from the brother and ephor N. K. 40 thalers for the needs [...] which [...] and I sign, the
  15th of January 1825." The middle of the receipt (about five words, with the sign S18) is not read. 28 words, 16
  unmarked.
- **1/29**: a certificate to "the fellow brother and ephor of Zante N. Kalyvas" for one hundred and ten thalers
  "ῥηγίνας" received for the expenses of a journey, 2 February 1826, Zante. 34 words, 31 unmarked.
- **1/31**: three receipts: 10 February, 30 thalers for a journey; 6 April, six "λίρες" received by "my companion
  Georgios"; 18 May, 20 thalers for the journey to Corfu. 54 words, 45 unmarked.
- **1/26, l. 1-11**: "To the brotherly ephorate of Zante. For eleven months I have been going about in various places
  for the general affairs of the nation ... to cross to Corfu, so as to hand over what, because of my oath, I cannot
  disclose in writing ... I asked ... a provision of money ...". The right edge of the image cuts eight of these
  lines.
- **1/26, l. 12-14**: not transcribed under the v3 inventory (kept out of training and test); not read.
- **1/26, l. 15-26 and verso** (the test portion): l. 15-22 are running Greek ("making known that all my acts ... I
  keep them, and whatever they appoint me I will do ..."); unread: `μοζ` (l. 19), `τοζ` (l. 21), `γαραχι` (l. 23),
  `ζακιρο` (l. 24), the closing line 25 after the drawings, and the verso. 83 words as divided by the test's reader:
  61 read, 11 doubtful, 11 unread.
- **1/30**: not read (see test 4).

The training readings (1/27, 1/28, 1/29, 1/31, 1/26 l. 1-11) are readings of the pieces the key was fitted on: the
share of words read there measures the fit, not a test.

## Prior work, and what was not consulted

Search of 7 December 2026 by web search and page fetch only (no browser, no account), then a look at the images of
four other pieces of the same collection.

- **Published alphabets of the Philiki Etaireia seen** are of another kind, made of Greek and Latin letters and
  Arabic numerals: I. P. Rangos, *Μελέτη περί της Ιεράς Επαναστάσεως* (1902), p. 266, two alphabets (seen as an image
  of the page on Wikimedia Commons; the reading of that image is approximate). The Greek Wikipedia article on the
  society speaks of an alphabet of Greek elements and Arabic numerals and cites S. Kargakos (2019), not seen.
- **Benaki 1/22** (dated 20 January 1818; image seen): the Greek alphabet against the society's alphabet, written
  with Greek letters and ordinary numerals (α→η, β→ξ, γ→υ, δ→ψ, ε→ω, ζ→1, ... ο→8, π→9, ρ→0, σ→α, τ→β, φ→γ, χ→δ, ψ→ε).
  It is not the key of the Zante notes: the signs differ and the values do not coincide. The fine reading of 1/22
  (λ, and a letter lost at a torn edge) is approximate.
- **Benaki 1/16** (notebook, opening page seen) is written in the alphabet of 1/22; 1/17 is a partial decipherment of
  it (not read here). **Benaki 1/25** (diploma of N. Kalyvas, "Ιερό Σώμα"; opening image seen): dotted numbers and
  single letters only, none of the cursive signs of Zante; verso not examined in detail.
- No piece seen in the collection gives the Zante alphabet against a clear text.
- **Liritzis et al.**, "Novel archaeometrical investigation of handwritten manuscript of Philike Hetaireia",
  *Mediterranean Archaeology and Archaeometry* 23/1 (2023), 135-164: an initiation manuscript of 1819 with a
  "cryptographic alphabet"; the text does not describe the shape of the signs (its fig. 2 was not compared with ours).
- **Sylvia Ioannou Foundation, B.1316** (notice read): a later leaf with "the coded alphabet of the Society"; shape not
  stated. **Benaki acc. no. 57**, document 1 (notice read): a "secret alphabet of the Society"; shape not known.
- **Zante**: zantehistory.gr names Nikolaos Kalyvas, physician, as a member of the second ephorate of Zante; it says
  nothing of a cipher. Nothing precise was found on Spyridon Metaxas, and no published study of the "Ιερό Σώμα" of
  1825 beyond the inventory notices (Benaki acc. no. 1 and acc. no. 99; the bibliography fields of the inventory are
  empty).
- **The museum's notices** of 1/26 to 1/31 summarise the contents, so a reading, at least partial, exists there; it
  was not found published. They were read from the portal by another agent; the page addresses could not be fetched
  during the prior-work search itself.
- Repository: the working notes record nothing for these pieces in this project's catalogue and leads, on Cryptiana
  or in DECODE (search of 7 December 2026, not re-run for this folder).

**Not consulted**: I. Philimon (1834); E. Mexas (1937, the Sekeris archive); Kandiloros; Protopsaltis; L. Zois; the
edition of the Romas archive (*Ιστορικόν Αρχείον Διονυσίου Ρώμα*, ed. Kampouroglou, 1901-1906: no copy found online);
D. Konomos, including his article in *Ο Ερανιστής* publishing Zante documents of 1547-1826 from the Romas papers
(the journal's site refused the request); S. Kargakos (2019); the HistoCrypt proceedings of 2025 and 2026 (files too
large to fetch); any paid database. The museum has not been asked whether a transcription or a key exists. The Zante
alphabet, a key or a transcription of these notes may be in any of these: nothing here should be taken to mean
that they are not.

## The pre-registered tests

Measure, fixed before test 1 (`validation/validation/PREREG-BENAKI.md`): score = signs belonging to words marked READ
by a reader who sees only the decoded string / decodable signs of the portion; doubtful words do not count as read.
Bars: 0.95 or more = key validated and text read; 0.80 to 0.95 = key validated as a key, partial reading; under 0.80 =
key not validated on a fresh portion. One measurement per test. Times are those of the RFC 3161 tokens (DigiCert),
read from the `.tsr` files; each token's imprint was checked against the file it stamps, the signatures were not
checked against the authority's certificate chain.

| test | what was tested | frozen before the measurement (GMT, 7 Dec 2026) | result | verdict by the pre-registered bar |
|---|---|---|---|---|
| 1 | key v2 on 1/26 recto l. 15-26 and verso (339 signs) | pre-registration 17:33:14; key v2 and inventory 20:32:26; blind transcription 20:55:18 | **0.5929** (201 of 339 signs in read words; 83 doubtful, 55 unread; 86 words: 51 read, 19 doubtful, 16 unread); result 20:58:09 | **key not validated** on a fresh portion |
| 2 | key v3 on the same portion, transcribed again blind (335 signs) | pre-registration 21:38:31; key v3, inventory and decoder 22:24:12; transcription and decoding 22:43:02 and 22:43:23; reading 22:45:20 | **0.7015** (235 of 335; 63 doubtful, 37 unread; 83 words: 61 read, 11 doubtful, 11 unread); result 22:45:21 | **key not validated** (bar 0.80) |
| 4 | key v3 on 1/30, a piece never used (1 587 signs) | pre-registration 22:52:14; blind transcription 23:23:08 | 778 signs (0.4902) outside the v3 inventory or illegible, against a preliminary threshold of 0.15; result 23:23:08 | **another repertoire of signs: the key does not apply to 1/30; no score** |

Raw coverage, given without judgement: in test 1, 336 of 339 signs received a letter; in test 2, 330 of 332 on the
recto. There is no test numbered 3: the files of test 2 carry the suffix 3 (third transcription of the portion).

What the tests show beside the bar. The mechanical decoding of a transcription made without the key gives running
Greek over l. 15-22, so a substitution is at work; what is missing is reliability sign by sign. The words not read
are mostly words one or two letters away from a Greek word (χ for φ and ρ for ε in two occurrences of ἐφορίαν, a
missing letter), which points to the transcription more than to the table, on images where the ink is clotted and
four line ends touch the edge. This is an observation made after the measurement, not a result.

### Declared departures from the pre-registered procedure

Test 1:
- the training agent saw only the top of 1/26 (cut at l. 11), stricter than the pre-registration (l. 1-14); it
  declared having glimpsed at low resolution about four lines below l. 11, without reading them (the opening line of the test
  may be among them), and having read the v1 inventory, which holds sign counts of the test portion;
- the scoring script was corrected before any completed run (a "+" inside a token such as `<S11.1a+1b>` was
  taken for a line break); no status given by the reader was touched;
- the freeze of the reader's file and of the scoring script (`GEL-BENAKI-LECTURE.sha256`) has no timestamp token of
  its own; the result has one.

Test 2:
- declared in advance: the portion was no longer fresh for the operating agent, which had seen its v2 decoding, the
  independent reading of test 1 and the answers to the sign sheet below; the agents that made key v3, the transcription
  and the reading had not seen it. A score of 0.80 or more would therefore have counted as "validated in part" only;
- declared leak: the v3 agent was told only that the v2 inventory was incomplete for this hand;
- line 25 carries 13 cipher signs outside the brackets, absent from test 1; they are counted, by the rule that
  only bracketed items are excluded (declared before the reading);
- the frozen decoder reads only labels beginning with "L": the verso line V01 was decoded under the label L99 and
  renamed, key and rule unchanged, and frozen again before the reading. `GEL-BENAKI-TEST3.sha256` therefore no longer
  matches `lecteur3/CHAINE.txt`; `GEL-BENAKI-TEST3b.sha256` does;
- the reader copied two "[?]" into his segments, so the single scoring run reports a form mismatch
  (`RESULTAT-BENAKI-3.txt`: doubtful 69, segmentation not conforming); recounted without these two marks the score is
  the same, 0.7015, with 63 doubtful (`RESULTAT-BENAKI-3-forme.txt`, not timestamped).

Test 4:
- 1/30 was not fresh for the operating agent (on day one its recto had been transcribed under the v1 inventory
  and decoded with key v1: it did not read); it was fresh for key v3, for the transcriber and for the decoder;
- the transcriber's second pass was partial (hesitant shapes only), and 461 signs are coded as doubtful;
- the result file counts 1 587 signs; the transcriber's own notes give a total of 1 573 for the same file, with the
  same 778 outside the inventory or illegible (0.4946). The difference is not explained in the working file; either
  figure is far above the threshold.

### After test 1: a sheet of twenty signs answered by a person

After test 1, the contributor (Brice Dudout) answered a sheet of twenty doubtful signs of the test portion, choosing
shapes. Six answers confirmed the transcription; four changed a shape and improved the sense (the marks on the
cross-shaped S11, θ; `ναμιν`; a numeral at the head of the verso); four changed a shape without improving the sense
(the pair S16 / S08.ta); six were "another shape". The score of test 1 was not changed by this. The answers were not
given to the agents of test 2 and are not carried into the files of this folder. Selection rule and controls were
not recorded in the form the repository asks for a `sign_check`, so none is declared.

## Transcription doubts

Signs marked `?` or `??` in the transcriptions; none has been settled against the enlarged image by a second pass
or by a person.

- 1/27 l. 1 position 12 (`S08.ta?`) - read: ε (ἔφορον); checked: image, decode. Badly formed. Unresolved.
- 1/27 l. 3 positions 1-2 (`S06? S20?`) - read: ις (εἰς); checked: image, decode. Pale. Unresolved.
- 1/28 l. 2 positions 19-21 (S07, S02.hb, S40 of atypical shape) - read: none; checked: image, decode. Unresolved.
- 1/28 l. 2 position 33 and l. 3 position 1 (S18) - read: none; checked: image, decode. No value.
- 1/28 l. 2 position 35 (`??`) - read: none; checked: image, decode; cut by the edge.
- 1/28 l. 4 positions 4-5 (`S40? S02?`) - read: [?Ἰανουαρίου]; checked: image, decode. Pale; order perhaps misread.
- 1/28 l. 4 position 12 (S03, pale) - read: [?ὁ]; checked: image, decode.
- 1/29 l. 2 position 19 (S09 followed by a dot, then S14) - read: [?Καλύβα]; checked: image, decode; the expected syllable is not on the image.
- 1/31 l. 1 position 4 (`S05?`) - read: [?Φεβρουαρίου]; checked: image, decode. A restart of the pen.
- 1/31 l. 5 position 3 (S32 against bare S11) - read: ρ ([?Ἀπριλίου]); checked: image, decode. One occurrence.
- stained or truncated signs (1/26 l. 1 position 27; l. 4 positions 26, 27, 32; l. 5 positions 25, 32; l. 7 position 33; l. 8 positions 20, 32; l. 9 position 4; l. 10 position 27; l. 11 position 30) - read: marked in the reading; checked: image, decode; stains or the truncated right edge.
- `?` and `??` tokens (1/26 l. 15-26 and verso, blind transcription of test 2: 24 and 2) - read: by the decode where it gives a word, else unread; checked: image, decode; not checked further by a second pass or a person. The tokens S11.1a+1b, S11.ta+1b and S20.ta occur only there; they are not in `key.tsv` and take the value
  of their base shape.
- marks above or below (all pieces, where the line above carries a mark below) - read: attributed by eye, sign by sign; checked: image, decode; the program could not decide them.
- badly cut signs (training pieces, about 25 of 967) - read: by the transcriber's shape call; checked: image, decode; the segmentation cut them, not the hand.

## Limits

- **The key is not validated.** Both scores are under the bar fixed in advance; the second test was not on a fresh
  portion for the operator; no piece by this hand is left for a clean test.
- AI work only: transcription, key and readings were made by AI agents and none was checked by a person, apart from
  the twenty-sign sheet above, which concerns an earlier transcription.
- One writer and five formulaic pieces: S41 (4 occurrences), S22 (4), S07 (3), S18 (2), S32 (1), bare S03 (1) rest on
  very few examples; S07 may be a variant of S06, S32 of S11 or S08. `key.tsv` keeps a line for bare S04 (δ, probable),
  but no bare S04 occurs in the five transcriptions given here, and the example cited for it in the working key
  (1.31 l. 4) does not match that line: the entry is unsupported as it stands.
- The alignment of signs and tokens in the shape analysis is forced by the agent's own transcription: the clusters
  measure the coherence of that transcription, they are not independent evidence. The evidence for the values is the
  reading of the words.
- The abbreviation before the signature ("ἀ. ς.", "ς.") is not expanded.
- The readings of the test portion by the two independent readers differ in places (see `reading_1.26.md`).
- The prior-work search is limited to what could be fetched online in one day (see "Not consulted").

## Remaining gaps

- 1/30, recto and verso (about 1 570 to 1 590 signs, another hand, about nineteen recurrent shapes of its own mixed with signs shared with the other pieces) - blocker: no-key-material; a frequency attack of its own has not been tried.
- 1/26 l. 12-14 - blocker: not-attempted; never transcribed under the v3 inventory.
- 1/26 l. 19, 21, 23, 24, the closing line 25 and the verso; 1/28 l. 2-3 - blocker: illegible; doubtful signs on images of limited definition, and the sign S18 without a value.
- Validation of the key - blocker: no-key-material; a fresh piece by the same hand is needed, or better images of 1/26.
- The literature listed under "Not consulted", and a question to the museum - blocker: not-attempted.

## Escalation

- [x] siblings: the other pieces of the collection seen (Benaki 1/16, 1/17, 1/22, 1/25): none gives the Zante alphabet against a clear text; 1/22 is the society's letter-and-numeral alphabet, not this key.
- [x] clear-pages: no clear copy of any piece is known; the museum's notices summarise contents only.
- [x] known-keys: Rangos 1902 p. 266 and Benaki 1/22 tried; different systems.
- [ ] print: Philimon (1834), Mexas (1937), Kandiloros, Protopsaltis, Zois, the Romas archive edition, Konomos (Ο Ερανιστής), Kargakos (2019), HistoCrypt 2025-2026 not consulted; the museum not asked.
- [x] key-rebuild: key v1, v2, v3 rebuilt from the training pieces; v3 tested (0.7015, under the bar).
- [ ] retry: settle the doubtful signs of 1/26 l. 15-26 against the enlarged image (a person), transcribe 1/26 l. 12-14, attack 1/30 on its own frequencies.

## Maintainer review of PR #1482 (round 23, 8 Dec 2026)

- Cherry-picked with its author kept. The twelve RFC 3161 tokens were re-read with `openssl ts -reply`: each imprint
  matches the file it stamps, and the times are those given above (17:33:14 to 23:23:08 GMT, 7 Dec 2026); the
  certificate chain was not verified. These are the contributor's own kit, not `tools/holdout`, and no freeze was
  posted to the registry issue: timestamped notices, not registered held-out tests.
- **Failures recorded as failures.** Test 1 (0.5929) and test 2 (0.7015) are under the bar of 0.80 fixed in advance:
  the key is not validated. Test 4 found 1/30 in another repertoire (0.4902 of its signs outside the inventory): no
  score, 1/30 unread. The bars were not moved and are not moved here.
- The readings of 1/27, 1/28, 1/29, 1/31 and 1/26 l. 1-11 are of the pieces the key was fitted on: they measure the
  fit. 1/28 (16 of 28 items unmarked, the middle clause unread) is re-classed "decoded, not read", as the author
  suggested; the four others stay "read in part" (0.73 to 0.91, under the 95 % bar).
- Status set to in progress: the literature (escalation "print"), 1/26 l. 12-14 and the frequency attack on 1/30 are
  open and not blocked from outside.
- Credit: the author's "new cipher with solution" is recorded as "new cipher" (with the transcription credit) while no
  document is read and the key is not validated; the solution credit is for the write-up to decide.

## Files

- `key.tsv`: key v3 (token, value, status, shape, evidence).
- `transcription_<piece>.txt`, `decryption_<piece>.txt`, `reading_<piece>.md`, `translation_<piece>.md` for 1.26,
  1.27, 1.28, 1.29, 1.31.
- `validation/`: the working files of the three tests, in French, unchanged, laid out so that the paths written in
  the `.sha256` files resolve from this folder:
  - `validation/validation/` (test 1): `PREREG-BENAKI.md`, key and inventory v2, `dec_v2.py`, the blind
    transcription, `DECODE-TEST.txt`, `score_benaki.py`, `RESULTAT-BENAKI.txt`, freezes (`.sha256`), timestamp
    requests and replies (`.tsq`, `.tsr`);
  - `validation/validation2/` (test 2): `PREREG-BENAKI-2.md`, the blind transcription, the decodings, the two
    result files, freezes, requests and replies;
  - `validation/validation4/` (test 4): `PREREG-BENAKI-4.md`, `RESULTAT-BENAKI-4.txt`, freeze, requests and replies;
  - `validation/v3/`: the frozen `CLE-V3.tsv`, `INVENTAIRE-V3.md` (shapes only) and `dec_v3.py`;
  - `validation/lecteur/`, `validation/lecteur3/`: the decoded strings given to the two readers and their readings;
  - `validation/aveugle4/`: the blind transcription of 1/30 and the transcriber's notes.
  To re-run a score: `python3 validation/validation/score_benaki.py validation/lecteur3/CHAINE.txt
  validation/lecteur3/LECTURE-INDEPENDANTE.tsv`. These tests were made with the contributor's own kit, not with
  `tools/holdout`, and no freeze was posted to the registry issue before the runs: by the repository's rule they are
  a notice, timestamped by a third party, not a registered held-out test.
