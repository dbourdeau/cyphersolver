# capilupi1546: Ippolito Capilupi to Ferrante Gonzaga, two cipher letters of May [1546], system Y read with a substitution of 1-2 digit codes (Estense, Autografoteca Campori, cc. 80a-80h; catalogue 1555)

Status: read in part, open avenues (25 Dec 2026). System Y: 652 of 692 cipher words sure (94.2 %); catalogue 2188, in the same key: 194 of 211 (91.9 %); System X (images 03r and 09r): 159 of 185 cipher words sure (85.9 % strict; 03r 98/114 = 86.0 %, 09r 61/71 = 85.9 %). Write-up: `docs/capilupi1546.html`. Contributed by Brice Dudout (12 Nov 2026 on), for catalogue 2188 Jason Alan Merchant, and for system X joaocpst-code (first solution, issue #3786) and Kosuke Hatai (second solution, PR #3904).

- **Catalogue 2188** (Camillo Capilupi, Bolduch, 11 Dec 1545, cc. 44-47), decoded with this key by Jason Alan Merchant (issue #1650), is filed here in round 34 (10 Dec 2026). It is read in part: 194 of 211 cipher words sure (91.9%), and only 46r-46v are held out of the key build. See the section on catalogue 2188.

- **System Y** (the cursive hand: images 02r, 04r, 05r, 05v, 06r, 06v, 07r) is read in part. Strict share (README rule, sure words only): 652 of 692 = **94.2 %** since the check on screenshots of 23 Dec 2026 (last section); 650 = 93.9 % after the blind second reading of 22 Dec 2026, 635 = 91.8 % before. The contributor's own figure counts the probable words as read: 678/692 = 98.0 % (670/692 = 96.8 % before).
- **By document, strict (23 Dec 2026):** 02r 95.3 % (122/128), 04r 98.3 % (116/118), 05r-05v 91.1 % (144/158), 06r-07r 93.8 % (270/288). 04r (118 words) reaches the 95 % bar and is read. 02r is over it in sure words, but stays read in part: every gain on 02r comes from sign checks and the interlinear rule, and a sign check does not change a class (see Integration of PR #984).
- **System X** (images 03r and 09r, about 1,400 digits) is a different hand and system. New blind transcription and first attack on 23 Dec 2026 (`system_x_2312/`): failed at M 0.563 because `4-` was modeled as a single letter. On 25 Dec 2026 (`system_x/`), its true structure (18 monographic 1-2 digit letters + 3-token regular syllabary/word/nomenclator codes `X Y 4-` and `X Y 5-` + nulls 2, 3, terminal 6 + Viterbi DP on prefix collisions) was recovered from `03r` alone (0 glosses, 0 `09r`), reaching M = 0.7049 (18 base letters alone) to M = 0.8048 (full key; 200 controls max 0.4204) on `09r` and reading both pages into continuous Italian: **159 of 185 cipher words sure (85.9 % strict; 90.3 % sure + probable)**, **read in part**. Note: `09r` was already burnt as a held-out test on 23 Dec 2026.
- **The key** was proposed by Claude Fable 5.2, frozen, and passed one preregistered measure on the held-out folio 05r: M = 0.7962 against 200 controls (max 0.175). The frozen key and the measure's lexicon were added in PR #521; the hash, M and the controls were re-run and checked on 13 Nov 2026 (second integration check below).
- **No human palaeographer** has checked the transcription or the reading as a whole. On 18 Nov 2026 the contributor, Brice Dudout, answered two blind sheets of 20 doubtful digits (sheets C and R, 4 controls of 4); see Sign checks, 18 Nov 2026. The checker is the contributor, not an independent reader.

## The document

Biblioteca Estense Universitaria, Modena, Autografoteca Campori, Lettera C, Capilupi Ippolito, sfasc. I, cc. 80a-80h (catalogue 1555, Daniel Bourdeau). Ippolito Capilupi writes to Ferrante Gonzaga. There are two letters, according to the dockets:

- images 01-02: 'Capilupo da Civitavecchia 17 mayo' (no year on the docket);
- images 03-09: 'M. Hipp.o Capilupo di Roma alli 10 di maggio', received '7 giugno 1546'.

**Image labels.** The labels used here (01 to 09, with r/v: 02r, 03r, 04r, 05r, 05v, 06r, 06v, 07r, 09r) follow the order of the Lodovico images of cc. 80a-80h. Which carta (80a ... 80h) each label corresponds to has not been checked. It is listed as a gap.

**Images.** Estense Digital Library (Lodovico), CC BY-NC-SA, linked and not committed. The capilupi1545 notes give the IIIF manifest of 'Ippolito cc. 80a-80h' as `https://edl-jarvis.cultura.gov.it/meta/iiif/9c9aab5c-5ed0-4533-a6a0-7b2022ec53c7/manifest`. It still has to be confirmed that this is the record our images came from.

**Date.** The second docket gives 1546 as the year of receipt. The content points to 1545:

- the marriage of Vittoria Farnese with the duke of Orléans is still in play (Charles of Orléans died on 9 September 1545);
- the Milan negotiation is under way;
- the priory of Barletta appears here and in the docket of Camillo Capilupi's letter of 8 May 1545 (capilupi1545).

Either our reading of the docket's year or the docket itself needs checking. The target is named after the catalogue date.

## Two systems

**X (images 03r, 09r).** Careful digits, frequent overlined 9 and separator strokes. On 03r, clear Italian runs between the cipher passages ('tengo per fermo', 'fatta innanzi et offertagli loro come scrissi', 'non sarebbe forse male ricordarle', 'accio che facesse').

A second hand added pale superscript letters over some digits:

- 03r line 1: 8^i 1^c 0^r 9^n 7^a 8^r;
- 03r line 3: 8^i/t 0^s 9^u 7^c 8^i 8^i;
- 03r lines 13 and 16: further letters;
- 09r: k, r, n, l, c, e, t, v, and '9^c 5 8^l 7' twice.

This is a partial period gloss, but it cannot be aligned: 8 carries i on 03r and l on 09r, and no word can be read from it. No crib was drawn from it. X has about 1,400 digits, too short to break alone, and was not attacked. (Update, 23 Dec 2026: on the new transcription both readers see i over the 8 on both pages, and X was attacked; see the last section.)

**Y (the other folios).** A cursive hand with no overlines. The decisive transcription point: the hand has two signs shaped like 7, a short 7 with a flat bar (= 7) and a long descending hook like ')' (= 9). A loop on a stem is 4. Without this distinction the text cannot be used.

Y has the same absent digit pairs (09, 99, 53; 73 nearly absent) and the same recurring units (9170, 1951+even, 7939+even) as Camillo Capilupi's letters c. 48 and c. 49r in `../capilupi1545/` (WAINUT). It is the same numeric system. It is not the homophonic alphabet of Camillo's letter of 8 May 1545 there.

## The key (system Y)

This is a simple substitution with codes of one or two digits, with no homophones and no nomenclator (`dudout/key.txt`):

| Group | Codes |
|---|---|
| Vowels (even digits alone) | 0 i, 2 o, 4 e, 6 a |
| Odd digits alone | 1 m, 3 n, 5 s, 7 r |
| Two-digit codes | 13 z, 15 t, 17 l, 19 q, 29 p, 39 h, 49 g, 51 u/v, 59 f, 69 d, 79 c, 89 b |
| Nulls | 8 and 9 alone, and 31 |

- There is no word division. The text is parsed longest code first.
- The frozen file KEY-1555.json (SHA-256 76ab7684...955e) also lists about 2,000 composite entries of 3-7 digits. They fix how the longest-match parse cuts ambiguous strings. Some are irregular as frozen. They were used unchanged, and `dudout/key.txt` lists the irregular ones.

**Open point on code 11.** Code 11 reads 'mm'. In five places 'mm' stands where t or l is needed:

- dargmmi = dargli (04r);
- imperammor = imperator (05r);
- demmo = deto (05r, 06v);
- inmmender = intender (06r).

Related: 'mignor' for 'signor' twice (06r, 06v). This is either a transcription confusion between two signs of the hand or a code the key lacks. It is to be checked on the images.

**Settled on 18 Nov 2026 (images re-read):** not a key problem. On blind sheet C the five 'mm' places were shown as one boxed digit each; the answer was 5 four times and 7 once, never 1. The 1 of code 11 at these places is a transcription error (a 5 or a 7 of the cursive hand read as 1), and 'mignor' is the same error (sheet R: 5 twice). Code 11 keeps no second value. See Sign checks, 18 Nov 2026.

## How it was done

1. **Transcription.** Two blind passes by 12 Claude Opus 5.5 agents, each using a different cropping method. The first passes merged the two 7-shapes and were redone.
   - Agreement between passes: 98.5-99.8 % per Y folio, 93.5 % on 03r, 85 % on 09r.
   - 150 differences were arbitrated on the image, with no key.
   - The transcription was frozen on 12 Nov 2026 at 20:07 CET.
2. **Protocol.** `dudout/PREREG-1555.md` was frozen at 19:35 CET (SHA-256 b7c34cfe...8c49, with `dudout/measure_1555.py` b65938e6...c49c), before any key-building.
   - The held-out portion is all of 05r. It was excluded by name from the build scripts and from the package sent to Fable (leak check: 0 leaks, positive control).
   - One measure: M is the share of decoded letters covered by Italian words of 3 letters or more. The 200 controls permute the plaintext values among the key's codes.
   - PASS requires M > max(controls) and M >= 0.60.
   - One run only, behind a readability gate on the training folios.
   - Before the freeze, only structural counts and one vowel-skeleton test on 06r+06v had been made.
3. **Claude Opus 5.5 failed.** The build set was Y without 05r, Camillo Capilupi cc. 44r-44v (a working dossier of ours, not submitted) and the capilupi1545 transcriptions of c. 48 and c. 49r: 5,110 digits in all.
   - A homophonic anneal with unit = letter scored -2.46 to -2.69 per letter, and restarts diverged.
   - A syllabic consonant-vowel model either degenerated or gave four different vowel tables in four restarts.
   - Nothing was frozen.
4. **Claude Fable 5.2 (API)** proposed the key above from that package. It was frozen unchanged as KEY-1555.json at 20:56:15 CET (SHA-256 76ab7684...955e).
5. **Gate.** Our script decodes training folio 04r into continuous Italian ('Salviati mi ha detto che sua nipote moglie del conte di Santa Fiore...'). Fable's decodings of 02r and 06r read the same. Result: readable.
6. **Measure.** One run on 05r at 20:58 CET: M = 0.7962; the 200 controls had max 0.175 and mean 0.018. **PASS** (`dudout/MESURE-1555-H.txt`, verbatim).
7. **Count and reading.** Made by Claude Opus 5.5 via the API, by the README rule (sure / probable / restored / unresolved).

The measure validates the key as a system, not each word. It is a lexical coverage, not a reading.

## The reading

The full text with marks is in `dudout/reading.md`. The working translation is in `dudout/translation.md`. The line-by-line decryption is in `dudout/decryption.txt`.

| Folio | Words | Sure | Probable | Restored | Unresolved | Sure + probable |
|---|---|---|---|---|---|---|
| 02r | 128 | 118 | 6 | 2 | 2 | 96.9 % |
| 04r | 118 | 114 | 3 | 1 | 0 | 99.2 % |
| 05r | 148 | 130 | 9 | 8 | 1 | **93.9 %** |
| 05v | 10 | 8 | 2 | 0 | 0 | 100 % |
| 06r | 144 | 129 | 11 | 3 | 1 | 97.2 % |
| 06v | 102 | 92 | 5 | 5 | 0 | 95.1 % |
| 07r | 42 | 40 | 1 | 1 | 0 | 97.6 % |
| **Total** | **692** | **631** | **37** | **20** | **4** | **96.5 %** |

By document:

| Document | Sure + probable | Status |
|---|---|---|
| 02r | 96.9 % | read |
| 04r | 99.2 % | read |
| 05r-05v | 149/158 = 94.3 % | read in part |
| 06r-07r | 278/288 = 96.5 % | read |

That table is the contributor's (sure + probable) as of 12 Nov 2026; `dudout/reading.md` now has 02r at 122 sure, 4 probable, 0 restored, 2 unresolved (98.4 %), after the patch of PR #984. Strict (sure only), recounted at integration: 02r 118/128 = 92.2 % (read in part; 122/128 = 95.3 % since PR #984, still read in part), 04r 114/118 = 96.6 % (read), 05r-05v 138/158 = 87.3 % (read in part), 06r-07r 261/288 = 90.6 % (read in part), total 631/692 = 91.2 %.

- 05v (10 words) is the end of the 05r passage.
- 07r (about 180 letters) is too short to count alone, so it is counted with 06r-06v.
- About half of the sure words are function words. The harder content words fall disproportionately among the probable and restored ones.

**What the letters say.** Identifications are ours and probable; they are left for historians to check.

- **02r.** Salviati holds a letter of the Count of Reggio. He let Capilupi read it but not copy it. Capilupi sends it from memory.
- **04r.** Salviati's niece, wife of the Count of Santa Fiora, offers to arrange a marriage of Donna Ippolita (probably Ferrante's daughter) to the lord of Piombino.
- **05r-05v.** Juan de Vega (imperial ambassador in Rome) advises Ferrante not to come to Rome. The Pope would use the visit with the French, and a rumour could spread that the Emperor means to give Siena.
- **06r-06v.** Girolamo da Correggio reports Cardinal Farnese's grievances against Ferrante: the Sicilian grain dispute, Monreale, the Milan negotiation. Camillo Colonna reports Farnese telling Vittoria that the Pope consents to her marriage with Orléans.
- **07r.** The Emperor keeps the Pope in suspense about the council, and the Pope wants Farnese sent to him.
- 'Il cardinal nostro' is probably Ercole Gonzaga, Ferrante's brother.

## Integration check (13 Nov 2026)

Done on the files as submitted (PR #497); no human palaeographer.

- **Strict share.** Recounted from `dudout/reading.md`, sure words only (probable, restored and unresolved are holes): 631/692 = 91.2 %. By document 02r 92.2 %, 04r 96.6 %, 05r-05v 87.3 %, 06r-07r 90.6 %. The 96.5 % in the contributor's text counts the 37 probable words as read; it is kept above, labelled as theirs. Class: read in part.
- **Own decoder.** Written from `dudout/key.txt` only (23 simple codes, longest first). It gives the same Italian as `decryption.txt` (letter similarity 0.93-0.98 per folio); the difference is the parse of ambiguous strings (e.g. 51 u against 5 + 1), which the roughly 2,000 composite entries of the frozen JSON settle. KEY-1555.json and the lexicon file were not in PR #497, so at this first check the frozen hash, M = 0.7962 and the controls (max 0.175) could not be reproduced exactly; PR #521 added them and they were checked (second integration check, below). With my own lexicon (16th-century Italian words of frequency >= 30, 3 letters or more) and the simple key, held-out 05r gives M = 0.83 against 200 permuted-value controls with max 0.34, mean 0.16. The key therefore works as a system on 05r; the order of events (protocol before key) is by the contributor's record only.
- **What the test shows.** The held-out folio is a sibling of the training folios (same hand, same letter, same system), and the key came from a package that held the other Y folios and the 1545 c. 48 and c. 49r digits. It validates the key on that system. It does not validate each word.
- **Image check.** The manifest of cc. 80a-80h (18 images, 0080-01r to 0080-09v) loads with curl; images load as regions at native size (full-size requests above 1599 px are refused). The labels used here are the manifest labels: 02r = 0080-02r (canvas 3), 05r = canvas 9 (0080-05r, penciled 80d), 09r = canvas 17. So the carta mapping is answered by the manifest, as far as the labels go. On 05r, lines 1-4 and the end of line 7 (about 150 groups) agree with the transcription by count and shape. The 7 / 9 distinction (short bar against hook) was not judged independently.
- **Code 11.** At 'imperammor' (05r line 7) the image shows two short 1-shaped strokes before the 2. The transcription is as written, so the 'mm' is a key problem (a second value of 11, mostly t, once l), not a transcription slip. Code 11 never gives a valid 'mm' anywhere in the decryption. **Superseded on 18 Nov 2026 by sign sheet C** (Sign checks, 18 Nov 2026): the five 'mm' digits were answered 7, 5, 5, 5, 5, never 1, so the 'mm' is a transcription error, not a key problem; at 'imperammor' the blind answer chose 5, and that disagreement with this check stays on record.
- **Same cipher as capilupi1545?** The digit system of c. 48 and c. 49r (Camillo Capilupi, Feb 1546) is the same as system Y: the simple key gives Italian runs on their first-pass digits (they were in the build set, so this is not independent). The 8 May 1545 letter in that folder is a different, homophonic cipher. One key, one entry: the digit key is held here. When both targets are finished they are to be one page about the digit system, with c. 48 and c. 49r read here from a fresh transcription; until then each folder points to the other.
- **Date.** Docket year 1546 against content that fits 1545 (Charles of Orleans died on 9 Sept 1545): left as a gap; no one has looked at the docket on the image.

## Second integration check (13 Nov 2026, PR #521)

PR #521 adds `dudout/KEY-1555.json`, `dudout/lexicon_1555.txt` and `dudout/HASHES-1555.md`, so the measure can now be checked.

- **Hashes.** SHA-256 of `KEY-1555.json` = 76ab7684...955e, as stated in PREREG/key.txt/HASHES. SHA-256 of `lexicon_1555.txt` = 328049d3...d533, as in HASHES-1555.md. The PR text gives e59da4f9... for the lexicon; that value is the hash of the source corpus `it_nunz_clean.txt` (HASHES-1555.md has it right). The corpus is not committed, so that its derived word list is exactly this file is by the contributor's record.
- **Lexicon.** 6,462 words written three times plus one written four times; the script's filter (frequency >= 3, length >= 3) keeps 6,463 words, the count HASHES-1555.md states. The English header lines add no word that passes the filter.
- **Measure re-run.** `python3 -I measure_1555.py KEY-1555.json transcription_05r.txt lexicon_1555.txt` (script read first: no network, no writes) prints M 0.7962, controls max 0.175 mean 0.0181, PASS. The output is byte-identical to `MESURE-1555-H.txt`.
- **Frozen key = key used.** An own longest-code-first decoder (written from KEY-1555.json, not importing the contributor's code) decodes the seven Y transcriptions to exactly the text of `decryption.txt` (02r, 04r, 05r, 05v, 06r, 06v, 07r: 0 differing characters). The 1-2 digit entries of the JSON equal the table in `key.txt`.
- **What stays as before.** The key file carries no external timestamp: that it was frozen before the run is by the contributor's record. The test validates the key as a system on a sibling folio, not each word. The contributor accepts the strict 91.2 % (read in part) and a second value for code 11 (PR #521 text). The other gaps below are unchanged, so the target stays in progress.

## Catalogue 2188: Camillo Capilupi, Bolduch, 11 Dec 1545, in the same key (issue #1650, Jason Alan Merchant, round 34)

From issue #1650 (comments of 10 Dec 2026, 16:24 to 16:34) by jasonm-ai, Jason Alan Merchant (Houston, TX). He
reports that catalogue 2188 decodes with `dudout/KEY-1555.json`, used unchanged. The letter is Biblioteca Estense,
Autografoteca Campori, Lettera C, Capilupi Camillo, cc. 44-47, with digit runs on 44r, 44v, 46r and 46v inside clear
Italian, and it is dated in clear 'Da Bolduch alli xi di decemb. 1545'. One key, one folder, so it is filed here, beside
the documents of catalogue 1555, in `merchant_2188/`. His files come from gist jasonm-ai/9d8c7b0444649abdbc7acb1941b5e9e5,
revision 27e50bd: his notes (`NOTES_merchant.md`), both transcription passes, the decodes, the reading, the measures, the
clear text, the decoder, and his addenda for capilupi1545 and for system X. The English translation
(`merchant_2188/translation.md`) was made in this review. His tools: Gemini (Google) made the digit transcription and
the image re-check, and Claude Opus 5.5 did the decoding, measures, reading and counts. No human palaeographer has
checked the work.

**Checked here.**
- **The key reproduces his decode.** Run here with the frozen `dudout/measure_1555.py` and `lexicon_1555.txt` (hashes
  as in `dudout/HASHES-1555.md`, checked), on his Pass-1 digits put into the measure's one-digit-per-token format
  (`merchant_2188/measure_input_*.txt`). The results: 46r + 46v M = 0.821 (200 controls, max 0.152), PASS; 44r-44v M =
  0.764 (max 0.130); all of 2188 M = 0.778 (max 0.135); Pass-2 digits, all of 2188, M = 0.796. These are his figures,
  within 0.003 (his "all" run treats line ends slightly differently). The decoded text is his: 46r gives "mi cennò che
  si potria [f]orse tentare [ch]e il titolo restase a la Signoria Vostra, dese al priore una pensione finché havese dal
  papa qualche altro contracambio".
- **The key was partly fitted on this letter.** The capilupi1546 build set included "Camillo Capilupi cc. 44r-44v (a
  working dossier of ours, not submitted)" (How it was done, item 3), and these are the 44r-44v of 2188. So 44r-44v (162
  of the 211 words) are not a test of the key. Only 46r-46v (49 words, 348 digits) were held out of the build. Even
  there the test is weakened, because Gemini had applied the key to 46r before writing Pass 1, as his notes say. 46v is
  the cleanest test (22 words).
- **Counts.** His reading has 211 cipher words: 195 sure, 1 probable, 14 restored, 1 unresolved. 16 holes were recounted
  in `reading.md` (1 on 44r, 11 on 44v, 2 on 46r, 2 on 46v). On the house rule, corrected tokens are holes. The six
  Pass-2 changes were made after the decode, with the sense in view, and four of them fall on 2188 words (*maestà*,
  *l'uficio*, *chiesa*, *Milano*). So the strict figure is the Pass-1 count: **194 sure of 211 cipher words (91.9%)**.
  The held-out 46r-46v have 45 of 49 sure (91.8%). Under 95%: read in part.
- **The digits were not checked on the image.** The Estense IIIF host (edl-jarvis.cultura.gov.it) is refused by this
  session's network proxy. That is not an outside blocker, so a second reading of the digits and of the clear text on
  the image is a workable gap.
- **Prior art.** The catalogue entry (2188, split from lead 2163 on 4 Nov 2026) lists no decipherment. His searches are
  reported as Gemini's. Ours: no folder, profile or issue other than #1650 names 2188 in this repository (grep of
  `targets/*`). Chiesi's essay on the Capilupi-Gonzaga letters, named in the catalogue's `verify`, is still unseen.

**Outcome for 2188.** The documents are decoded with a key recovered from other letters of the same system (this
folder's key) and are read in part (91.9% strict). 46r-46v are a held-out decode, with the limits above. In his comment of 10 Dec 2026 (20:36 UTC, issue #1650) he asked for a claim while he looks for a blind second transcription of 44r-46v; it is recorded in `catalogue.json` (round 35, `_check_catalogue.py --claim 2188`, Jason Alan Merchant, until 24 Dec 2026). He also confirms the 194/211 (91.9%) count. The target as a whole stays in progress, and no page
is made.

**Blind second transcription (issue #1650, 10 Dec 2026, 23:01 UTC; round 36).** Jason Alan Merchant filed a second digit transcription of 44r-46v, read by Claude Opus 5.5 from the Estense IIIF images. He reports that it was written in full before Pass 1, Pass 2, the decode or KEY-1555 were opened; that is self-reported and has no timestamp. Pass 1 and 2 were Gemini's, so this is a second reader of another model, not a human palaeographer. Files: gist jasonm-ai/f581cd84dc5c80c235cd1f280b3b1dda, rev a86433c, copied unchanged to `merchant_2188/blind2/`. Checked here: the three blind files give the same 1,393 digits (44r 279, 44v 766, 46r 199, 46v 149). Line-by-line difflib gives 1382 cells in agreement with Pass 1 and 1378 with Pass 2, out of 1394 (the sum of the longer line lengths; 44v_04 has one more digit in Pass 1/2). On the held-out pages 46r agrees 199/199 and 46v 148/149; the one difference is 46v_01 (blind 3? against 7?), doubtful in both readings. The frozen `measure_1555.py` on the blind 46r+46v gives M = 0.808 (controls max 0.152), PASS; that cell explains the difference from 0.821. All 44r-46v gives M = 0.768. His second look at the 15 cells that differ from Pass 2 was not blind and was not checked here (image host refused): 3 slips in the blind copy, 4 Pass-2 errors, 8 unsettled (`blind2/REPORT.md`). Three of the four post-decode Pass-2 changes (44v_07, 44v_14, 44v_15) are not supported by the image, and the fourth (44r_07) is unsettled, which backs counting them as holes. The strict count is unchanged: 194 of 211 cipher words sure (91.9%), read in part.

**His other two notes**, kept in `merchant_2188/`:
- **System X (03r, 09r), keyless attack, negative.** He tested 698 layouts of 1-2 digit codes against controls, and
  none reaches the level of a right layout. He read 27 glosses from the image (one reader), and no layout fits them.
  This was recorded and not re-run, and it does not change the system X gap. His glosses suggest 91 = n, 95 = c, 87 =
  l, 06 = r, 70 = a and 8 = i, which is a lead for a guided reconstruction.
- **capilupi1545 c. 48 and c. 49r**, re-transcribed (Gemini) and read with this key. This is recorded in
  `../capilupi1545/NOTES.md`. Both pages were in the build set, so neither is a test of the key.

## Remaining gaps

Status "read in part, open avenues" since 23 Dec 2026. Gaps marked workable are not blocked from outside; they are the Open avenues of the page.

- **System X (03r, 09r): 9 open codes (15 occurrences) and burnt held-out test** - blocker: open-codes. Read in part on 25 Dec 2026 (`system_x/`): 159 of 185 cipher words sure (85.9 % strict; 03r 98/114 = 86.0 %, 09r 61/71 = 85.9 %). Remaining holes are mainly 6 person/office nomenclator codes (`[704-]`, `[714-]`, `[754-]`, `[195-]`, `[155-]`, `[185-]`, 12 occurrences), 3 single-occurrence codes (`[614-]`, `[874-]`, `[154-]`), and an isolated trailing `‹l›` at `03r.27`. An external System X key table or another unseen System X letter is needed to close the open codes and provide a fresh held-out test (Ippolito's 18 June 1544 letter c. 89r is Ercole Gonzaga's 1544 cipher, `ercole1544`, not System X).
- **02r, 4 probable words ({non}, {che}, {V. Ecel.}, {la}) and 2 unresolved (‹ao›, ‹as›)** - blocker: workable. 02r is over the bar in sure words (122/128 = 95.3 %) but stays read in part: the gains come from sign checks, which do not change a class. Not blocked from outside; no second look at the image was made in the escalation round of 14 Dec 2026.
- **05r under the bar (135 of 148 sure, 91.2 %): 7 probable, 5 restored, 1 unresolved** - blocker: workable. *fece* and *più* here, and *che* on 07r, each depend on one sign: three blind AI readers see a 9, the sign sheets answered by the contributor have 7. Next step: one look by a person at the full-size Estense image. With the three words the count would be 655 of 692 (94.7 %).
- **05v, 06r, 06v, 07r: 13 probable, 5 restored, 1 unresolved words, and 04r: 2 probable** - blocker: workable. Next step: the same look at the full-size images.
- **The compound sign (02r line 8, 05r lines 11 and 16)** - blocker: workable. It may be *che*; it is not in the key. Next step: compare it with the *ch'* in clear on 03r.
- **The key on capilupi1545 c. 48 and c. 49r** - blocker: workable. A quick test at integration shows the key gives Italian runs on their first-pass digits (see Integration check), but they were part of the build set and the transcription is a first pass. To be read properly, on a re-transcription; Matthew Kennedy's edition (DOI 10.5281/zenodo.24473020, Part III, 660 digits of c. 48 and cc. 49-50) is a second transcription to compare with, not seen here.
- **Date (1545 or 1546)** - blocker: workable. Both dockets have 46 (looked at on 23 Dec 2026, see Dockets below); the Orléans marriage of 06v fits better before 9 Sept 1545. Next step: read the clear page of the first letter, whose dateline shows through on 01v, and compare the news with dated letters.
- **Carta mapping of the image labels** - folio numbers settled on 23 Dec 2026 (last section); in pencil 80 (01r), 80b (03r), 80c (04r), 80d (05r), and 80h (09r, seen 25 Dec 2026 on Estense IIIF) have been seen. blocker: workable.
- **Catalogue 2188 (cc. 44-47), read in part, 194 of 211 cipher words sure (91.9%, Pass-1 digits; issue #1650).** The blind second reading of the digits on 44r-46v is done (Claude Opus 5.5, 10 Dec 2026, `merchant_2188/blind2/`): 98.9-99.1% agreement, with the held-out 46r-46v confirmed (347 of 348 digits). Open: the 8 cells his second look left unsettled (44r_07, 44v_02, 44v_04, 44v_06, 44v_14, 44v_15, 44v_17, 46v_01), the 16 restored words and 1 probable word (Pass-1 count), a second reading of the clear text, and a human check. - blocker: workable. The Estense images are online; the host is refused only by this session's proxy. Check Chiesi for prior art.

Not gaps but owed: a human reader of transcription and reading (nobody has checked either; recorded in profile outcome.verification), and the 'mm' for t or l (code 11) and 'mignor' for 'signor' places, closed on 18 Nov 2026 as transcription errors, not a key gap (Sign checks, 18 Nov 2026); the committed transcriptions were recoded on 22 Dec 2026.

## Transcription doubts

The blind sign sheets, the second reading of 22 Dec 2026 and the check on screenshots of 23 Dec 2026 list every doubtful sign (`sign_check/`, `second_reading_2212/changes.tsv`, `captures_check/differences.tsv`, `merchant_2188/blind2/REPORT.md`). All readers but the contributor are AI models.

- 7 or 9 (05r line 9, digit 21) - read: open, [fece] is a hole; checked: image, decode, transcription; three blind readers 9, sign sheet C 7, arbiter unsure
- 7 or 9 (05r line 17, digit 26) - read: open, [più] is a hole; checked: image, decode, transcription; three blind readers 9, sign sheet R 7, arbiter unsure
- 7 or 9 (07r line 2, digit 35) - read: open, [che] is a hole; checked: image, decode, transcription; three blind readers 9, sign sheet R 7, arbiter unsure
- 5 or 1 under a blot (05r line 10, digit 37) - read: open, [dispiacque] is a hole; checked: image, decode, transcription; sign sheet C 1, the two readers of 22 Dec disagree, arbiter unsure
- 1 or 5 in the five "mm" places (04r, 05r twice, 06r, 06v) - read: 7 once, 5 four times; checked: image, decode, transcription; sign sheet C and both blind readers agree
- 1 or 5 in "mignor" (06r line 10, 06v line 8) - read: 5, signor; checked: image, decode, transcription; sign sheet R and both blind readers agree
- 7 or 9 (05r line 16, digit 23) - read: 7, riprenderlo; checked: image, decode, transcription; new reading and arbiter agree on 23 Dec 2026
- dot or 1 (05r line 3) - read: 1, Vostra; checked: image, decode, transcription; new reading and arbiter agree
- first sign of 02r line 8 - read: one compound sign, not in the key, left open; checked: image, decode, transcription; also on 05r lines 11 and 16
- "5 1" written above 02r line 7 - read: 5 1, suplica; checked: image, decode; blind plate 2511c, controls 3 of 3
- blotted 6 or 0 (02r line 2, digit 41) - read: open, ‹ao› unresolved; checked: image, decode, transcription; new reading 0, arbiter unsure
- 9 or 3 (02r line 3, digit 7) - read: 9, {che} stays probable; checked: image, decode, transcription; new reading 3, arbiter 9
- 2 or 9 (05v line 1, digit 41) - read: 2, {ho} stays probable; checked: image, decode, transcription; the arbiter sees 9 and 2 touching
- cancelled or stained signs (06v lines 10, 13, 14) - read: as transcribed, {udito}, [lungo] and {pur} stay holes; checked: image, decode, transcription; arbiter 65 to 85 % sure of a cancelled sign
- eight cells of catalogue 2188 (44r_07, 44v_02, 44v_04, 44v_06, 44v_14, 44v_15, 44v_17, 46v_01) - read: as in Pass 1; checked: image, decode, transcription; a second look by Claude Opus 5.5 left them open (`merchant_2188/blind2/REPORT.md`)
- `1?` after `0 4-` (03r line 13, System X) - read: comma `,` (not digit `1`), removes stray `e` in `che [704-] si fuse`; checked: image, decode, transcription; native Estense IIIF crop shows a small low comma
- `6 5` before `4 8 2 4-` (03r lines 16-17, System X) - read: `6 5` (`m`), `[Ma]` stays restored hole; checked: image, decode, transcription; native Estense IIIF crop confirms scribal omission of `7` (`a`)
- `[3/8] 4z` between `5 8` and `7` (09r line 2, System X) - read: null `3` + cancelled `4z`, `{ha}` stays probable hole against frozen transcription; checked: image, decode, transcription; native Estense IIIF crop matches reader A's `3x? 4z?`
- `4 5` in `le cia` (09r line 10, System X) - read: `4 5` (`c`), `[dia]` stays restored hole; checked: image, decode, transcription; native Estense IIIF crop confirms both the encipherer's 1-digit slip (`4 5` for `4 6`) and contemporary gloss `4^c`
- contemporary glosses `1^c` (03r.01, 09r.10), `9^c` (03r.03), `8?^s?` (03r.03), `4^t?` (09r.10) - read: `e`, `o`, `h`, `f` respectively; checked: image, decode; native Estense IIIF crops align 13 of 18 System X base letters with zero contradictions

## Escalation

Rechecked on 14 Dec 2026 (repo, three web searches; no image was opened).

- [x] siblings: both letters of cc. 80a-80h transcribed. Camillo Capilupi's c. 48 and c. 49r (capilupi1545) identified as the same system; not decoded here. Catalogue 2188 (Camillo, cc. 44-47) decoded with this key by Jason Alan Merchant (issue #1650, 10 Dec 2026): 46r-46v held out, M = 0.821 (re-run here). Blind second transcription of 44r-46v (issue #1650, 10 Dec 2026): 46r 199/199, 46v 148/149, M on the blind 46r+46v 0.808, PASS. The other Gonzaga-circle folders of 1546 (francescoeste1546, marignano1546) are in a different system (shape signs, not digit strings).
- [x] clear-pages: the second-hand glosses of 03r and 09r recorded (partial, not alignable). No clear text or gloss on the Y folios.
- [x] known-keys: the tables named in capilupi1545 were tried there: the 1556 table shares only 16 of 48 sign names and scores -14.8 per letter against -10.7 for this key, and the 1560 table is a dotted syllabary that cannot be applied. The keys of gonzaga1542 (consonant signs with a digit above), francescoeste1546 and marignano1546 (shape-sign homophonic tables) are of another kind and do not apply to digit strings. No Ippolito table for system Y or system X is known.
- [x] print: web searches of 14 Dec 2026 (Italian and English). The print source is L. Chiesi's essay on Pope Julius III and the war of Parma and Mirandola from the Ippolito Capilupi-Ferrante Gonzaga correspondence, and Campori 1866 for two letters from Rome; neither is online and neither was seen (a printed edition may give contemporary clear text, workable by a library). Kennedy's Zenodo edition (DOI 10.5281/zenodo.24473020, 23 Nov 2026) covers catalogue 2188 and c. 48-50, not cc. 80a-80h, and gives no key for them; the Zenodo reading of catalogue 2188 uses this key unchanged. Nothing in Tomokiyo, DECODE or Lasry's pages turned up in the searches.
- [x] key-rebuild: Opus anneals failed (OPUS-ESSAI); Fable key frozen and measured on held-out 05r: PASS.
- [x] retry: the 'mm' and 'mignor' places and other restored or probable words, 20 digits in all, against the images (blind sheets C and R, 18 Nov 2026). Not rerun on 14 Dec 2026: no new key.

## Credits

Brice Dudout's project, with Claude agents directed by Brice Dudout.

- **Claude Opus 5.5:** transcription and arbitration, protocol, failed key attempts, gate, measure, count and reading.
- **Claude Fable 5.2 (API):** the key proposal.
- **WAINUT (LcCompany, capilupi1545):** the transcriptions of Camillo Capilupi's c. 48 and c. 49r, which were part of the build set, and the Estense manifest of cc. 80a-80h.
- **Jason Alan Merchant (jasonm-ai):** catalogue 2188 decoded with this key, its reading and counts, and the system X negative control, the blind second transcription of 44r-46v (issue #1650, 10 Dec 2026; with Gemini and Claude Opus 5.5).
- **joaocpst-code (João Costa):** first complete solution of system X (issue #3786, 25 Dec 2026, 03:46 UTC; with Antigravity, Gemini Neon; CC BY 4.0; archive: https://doi.org/10.5281/zenodo.25619735).
- **Kosuke Hatai (roiponn):** second solution of system X (PR #3904, 25 Dec 2026, 08:34 UTC; with Gemini and Antigravity), three values corrected (da, di, gli), decoder, word count, reading and translations in `system_x/`.
- **Daniel Bourdeau:** catalogue 1555.
- **The Biblioteca Estense Universitaria** holds the originals.

## Files

| File | Content |
|---|---|
| `dudout/README.md` | status line and file list |
| `dudout/transcription_*.txt` | the digits as transcribed, one file per image (02r, 03r, 04r, 05r, 05v, 06r, 06v, 07r, 09r) |
| `dudout/key.txt` | the key of system Y, human-readable |
| `dudout/decryption.txt` | the mechanical decryption, line by line against the transcription |
| `dudout/reading.md` | the Italian text with marks, the count, summaries |
| `dudout/translation.md` | working English translation |
| `dudout/PREREG-1555.md` | the frozen protocol |
| `dudout/measure_1555.py` | the frozen measure script |
| `dudout/MESURE-1555-H.txt` | verbatim output of the single run on 05r |
| `dudout/KEY-1555.json` | the frozen key (SHA-256 76ab7684...955e), PR #521 |
| `dudout/lexicon_1555.txt` | the word list of the measure (SHA-256 328049d3...d533), PR #521 |
| `merchant_2188/` | catalogue 2188 (issue #1650, Jason Alan Merchant): his notes, two transcription passes, decodes, reading, measures, Gemini's clear text, decoder, addenda; our measure inputs and English translation |
| `merchant_2188/blind2/` | catalogue 2188: Jason Alan Merchant's blind second digit transcription of 44r-46v (Claude Opus 5.5, issue #1650, 10 Dec 2026), its comparisons with Pass 1 and 2, his report and the IIIF image ids |
| `dudout/HASHES-1555.md` | hashes and the re-run command, PR #521 |
| `system_x_2312/` | system X, 23 Dec 2026: two blind readings, joint transcription, protocol, proposed key (not validated), measure (failed), scripts |
| `system_x/` | system X, 25 Dec 2026: complete key (`key_X.tsv`, `key_X.json`), deterministic Viterbi decoder and verifier (`decode_X.py`), unedited decryption (`decryption_X.txt`), reading (`reading_X.md`), English & Japanese translations (`translation_X.md`, `translation_X_ja.md`) |
| `profile.json` | the target profile |

## Contributor's note (dudout, 12 Nov 2026)

The protocol was frozen before any key was built. Folio 05r was kept out of everything until the single measure. The key was not made by us: Claude Opus 5.5 failed, and Claude Fable 5.2 proposed it. We froze it unchanged and measured it once.

We count system Y as read and the target as read in part, for two reasons:

- 05r-05v stays under 95 %;
- system X is untouched.

The 'mm' readings may hide a transcription error in one sign of the cursive hand; we have not yet gone back to the images for them. No image or crop is included.

(Superseded on 18 Nov 2026: we went back to the images; the 'mm' readings are a transcription error. See Sign checks, 18 Nov 2026.)

## 14 Nov 2026 full-texts audit: system X has no decryption

The full-texts check asks for a decryption file for images 03r and 09r. None exists and none can be produced: system X has no key. One test was run so that the gap is not only "not attacked": the frozen system Y key (`dudout/KEY-1555.json`, longest code first) applied to `dudout/transcription_03r.txt` and `dudout/transcription_09r.txt`, marks (overline, stroke, superscripts) dropped, gives no Italian word run on either page (03r line 1 `rrmenidlisdagl ama`, 09r line 1 `pelrrsnuioa euo oinaisr`). X is not Y written with marks. Ruled out; recorded as a solution step. The two entries stay in `outcome.texts` with their transcriptions and no decryption, so the check keeps reporting "no decryption file" for them; that message is true. Blocker unchanged (Remaining gaps, system X): about 1,400 digits, partial glosses that do not align; a table or a clear copy would open it.

## Sign checks, 18 Nov 2026 (sheets C and R)

Level sought: "AI decipherment, human-checked on a sample of signs" (`outcome.sign_check`). It checks how digits are written, not the key or the reading, and it does not change the class. (This sentence of 18 Nov also said it does not change the read share; since the owner's rule of 25 Nov 2026 a blind call on a sign's shape may move the read share, with the counts before and after, and on 02r it did at the merge of PR #984.)

**Who did what.** The checker is Brice Dudout, the contributor of this reading (a project member, not an independent reader). He answered each question blind: one boxed digit on its line, two or three digit shapes cut from sure words of the same hand, plus "none / other shape", "illegible" and "not a sign"; no value, gloss, word or place was shown. An AI model (Claude Opus 5.5) wrote the selection rules, chose the digits by those rules, cut the thumbnails, built the sheets and scored the answers. The answer key (which option is which shape, and the thumbnail boxes) stays private; its content for each question is written out in the results tables below. No image or thumbnail is committed.

| sheet | rule (written and hashed before the signs were chosen) | answers (exported) | target digits | controls | confirmed (transcription corrected) | rejected (as transcribed) |
|---|---|---|---|---|---|---|
| C | `sign_check/sheet-C-rule.md`, SHA-256 201f2d4aa4e20a8d7fad5b90c38e00768a2067f131bbeb9937bac4dbacae72be | `sign_check/sheet-C-answers.json`, 2026-11-18 15:47 UTC, SHA-256 f44cdeccefd4b829ea13dd87c36e3a9c4ab26952a832be82a927a82c242e244c | 10 | 2 of 2 | 8 | 2 (fece, e) |
| R | `sign_check/sheet-R-rule.md`, SHA-256 a0d19bff3242762b5c319a3d29b67afa3f7b45b7ddf8bc5adf24026624d3bc3f | `sign_check/sheet-R-answers.json`, 2026-11-18 16:51 UTC, SHA-256 6435a345d93d8ee6c394b425467ee68f44545b1b4e514f6b40c851d79331b7f1 | 10 | 2 of 2 | 8 | 2 (più, che: the [7/9] is a long 7) |

Results question by question: `sign_check/sheet-C-results.tsv`, `sign_check/sheet-R-results.tsv`. No thumbnail was found faulty; no free-text remark was given. The rules are in French, as written; the hashes are of these files. The hashes were taken before the answers but were not published before them, so that timing is by the contributor's record.

- **Sheet C** (rule: one-digit corrections that would turn a restored [x] word into the reading's word; 05r first, then the 'mm' series, then the other [x] in folio order). The five 'mm' digits (04r, 05r twice, 06r, 06v) were answered 7, 5, 5, 5, 5: the 'mm' is a transcription error, not a key value (see Open point on code 11).
- **Sheet R** (rule: same kind of one-digit corrections on the probable {x} and restored [x] words left after sheet C; no digit of sheet C, two new controls). 'mignor' is 'signor' twice; contiene, potrebe, ha (05v), Farnese, suplicationi and gentildona follow the key once the digit is corrected.
- **One disagreement on record.** At 'imperammor' (05r line 7) the integration check of 13 Nov saw two short 1-shaped strokes. The blind answer (sheet C, q08) chose 5 among 7, 5 and 1. Both readings of the image are recorded; a second reader would settle it.
- **Not yet done.** The page rule says that what an answer contradicts is recoded or marked in the reading first. The 16 corrections are applied in our local copies (not committed); `dudout/transcription_*.txt`, `dudout/decryption.txt` and `dudout/reading.md` here are unchanged, so the figures above (631 of 692 sure, 91.2 %) still describe the committed files. On the corrected local copy the count is 647 sure, 31 probable, 10 restored, 4 unresolved of 692 (93.5 % sure; 05r-05v 90.5 %): still read in part. Recoding the committed files is a separate step.
- **Limits.** One checker, inside the project. Two controls per sheet show little on their own. The digits were chosen because they were doubtful: a diagnostic, not a sample of the text. No person has audited the model's part.

## Sign plate 2511, 25 Nov 2026 (three targets: a solution step, not `outcome.sign_check`)

The same checker (Brice Dudout, the contributor) answered a third blind plate on 25 Nov 2026, built the same way as sheets C and R (one boxed digit, shapes cut from sure words of the same hand, no value, word or place shown; an AI model, Claude Opus 5.5, wrote the rule, cut the thumbnails, built the plate and scored it). It has three targets and three hidden controls, under the eight targets that `outcome.sign_check` asks for, so it is recorded here and as a solution step (25 Nov 2026), not as a sign check. Rule `dudout/sign_check_2511/REGLE-SELECTION.md`, SHA-256 6d068c0634909e0b9f340a0d5de4790c3413218717dd435368809f4124059486, hashed before any thumbnail; one amendment before the answers re-cropped two boxes (`AVENANT-CADRES.md`, 6b3e97ef...bca4). Answers `dudout/sign_check_2511/answers-2511-capilupi.json` (exported 2026-11-25 09:44 UTC); meaning per question in `dudout/sign_check_2511/results.tsv`.

- Controls: 3 of 3 (a 6 of *imparata*, a 0 of *io*, a 1 of *ho*, 02r line 10).
- *quasi* (02r line 10, digit 14, [6/0]): answered 0; the key then gives *quasi*.
- *{Io}* (06r line 9, digit 23): answered 1, as transcribed; stays probable.
- 02r line 8, first sign: "none / other shape", with the checker's remark that it is several signs, probably a 5 on the right; on the image, two doubtful signs `6? 5?`, giving "as", not a word. The word stays unresolved (‹as›); no value is taken from the sense.

**suplica (02r line 7).** A sign is blotted out and "5 1" is written above it in the same hand. On 25 Nov 2026 the contributor decided that a clear interlinear correction by the writer is read in place of the sign it corrects. The two digits were read by the model, not by the checker, and on sheet C this hand's 1 turned out to be a 5 or a 7 at five places. They were put on a blind plate on 26 Nov 2026 (plate 2511c, below): confirmed 5 and 1.

**Not applied here** (written by the contributor before the merge; applied at the merge of PR #984, see Integration of PR #984). The recoding of 02r (sheets C and R, plate 2511, the interlinear rule) is proposed in `dudout/capilupi1546-planche-2511.patch` (see `dudout/PROPOSAL-2511.md`); the committed transcription, decryption and reading were unchanged at that point. With the patch, 02r would have 122 sure of 128 (95.3 %), 4 probable, 2 unresolved; whether its class moves is the maintainer's decision. The other folios still carry the sheet C and R corrections only in the contributor's local copies; recoding them is left for later.

## Sign plate 2511c, 26 Nov 2026 (the interlinear "5 1" of *suplica*; a solution step, not `outcome.sign_check`)

Asked in the review of #984. Same checker and method as plate 2511. Two targets, the two digits written above 02r line 7 over the blotted sign of *suplica*, and three hidden controls (a sure 1 of 02r line 7, a sure 5 and a sure 7 of 02r line 8); options: shapes 1, 5 and 7, two examples each cut from sure words of 02r lines 7-8, plus "none / other shape", "impossible to tell", "illegible", "not a sign". Rule `dudout/sign_check_2511c/REGLE-SELECTION.md`, SHA-256 97902e90a2c87152c3debc557ce9df0a8bc59c094e694441d6846d884d112748, hashed before any thumbnail; no amendment. Answers `dudout/sign_check_2511c/answers-2511c-capilupi.json` (exported 2026-11-26 21:21 UTC, SHA-256 32461327...7ee6); meaning per question in `dudout/sign_check_2511c/results.tsv`.

- Controls: 3 of 3.
- First interlinear digit: answered 5; second: answered 1, as transcribed. The checker remarked of both that they are written above another line; the boxes are those two interlinear digits (checked on the image).
- *suplica* is sure once 02r is recoded (patch). Two targets only: under the eight of `outcome.sign_check`, so a solution step (26 Nov 2026).

## Integration of PR #984 (maintainers, at the merge)

- **Patch applied.** `dudout/capilupi1546-planche-2511.patch`, taken from the committed blob, applied to
  `dudout/transcription_02r.txt`, `decryption.txt`, `reading.md` and `translation.md`. The review's own decoder (longest
  code first, `KEY-1555.json`) gives the patched 02r line of `decryption.txt` exactly; the 13 hashes of
  `SHA256SUMS-2511` match.
- **Counts of 02r before -> after**, sure of 128 words: 118 (12 Nov) -> 120 after sheets C and R (contiene, sheet R q09;
  senza, sheet C q05) -> 121 after plate 2511 (quasi, q06 answered 0) -> 122 after the interlinear rule and plate 2511c
  (suplica, "5 1" confirmed blind, controls 3 of 3). After: 122 sure, 4 probable, 0 restored, 2 unresolved = 95.3 % sure
  (`read_share` 0.922 -> 0.953). System Y with 02r alone recoded: 635 of 692 sure = 91.8 % (`fraction_read`
  0.912 -> 0.918). Recorded as a solution step.
- **Class.** 02r stays **read in part**, with the new count noted: a sign check does not change a class, and every
  gain on 02r comes from sign checks and the interlinear rule.
- **No `outcome.sign_check`.** Plates 2511 (3 targets) and 2511c (2 targets) are under the eight the schema asks for.
- **Not checked:** the Estense images (cc. 80a-80h) and the plates' private option keys; the controls of plates 2511
  and 2511c are scored from `results.tsv` only. Rule and answers of plate 2511c are in one commit, so the order rests
  on the contributor's record. The other folios keep the 12 Nov figures; their sheet C and R corrections are in the
  contributor's local copies only.

## Blind second reading of system Y, 22 Dec 2026

Two blind readers read 04r, 05r, 05v, 06r, 06v and 07r again from the images, digits only (`second_reading_2212/`). 23 digits recoded, key unchanged: 635 -> **650 of 692** sure words (93.9 %), read in part. 04r 116/118, 05r-05v 142/158 (89.9 %), 06r-07r 270/288 (93.8 %). This also recodes the digits settled on sheets C and R (18 Nov 2026), except *dispiacque*. Three digits where the readers contradict those sheets are left as they were. The sections above keep the figures of their dates. System X and catalogue 2188 are untouched.

## Check on screenshots of the pages, 23 Dec 2026

All seven folios of system Y were read again by digit shape from screenshots taken by hand by Brice Dudout (`captures_check/`). 4,359 of our 4,372 signs are the same. Two digits of 05r change (*Vostra*, *riprenderlo*), and the first two signs of 02r line 8 become one compound sign. Key unchanged: 650 -> **652 of 692** sure words (94.2 %), read in part. 05r-05v 144/158 (91.1 %); the other folios keep their counts.

**Folios.** The number at the top right of the pages is 107 on 03r, 108 on 04r, 109 on 05r, 110 on 06r, 111 on 07r and 112 on 09r.

**System X: the transcription merges two signs.** On 03r our file writes 7 both for the short flat 7 and for the long hook, the distinction that made system Y readable. The new reading of 03r separates them: of the 127 aligned digits written 7 in our file, 77 are the short sign and 50 the hook (written 9 in `captures_check/`). It also sees one shape where our file has 9 and 4 (129 and 40 places). 09r shows the same hook on the page; it was not read again. The keyless attack of 10 Dec 2026 was run on the merged digits, so its negative result should be repeated on a new transcription. One AI reader; the files `transcription_03r.txt` and `transcription_09r.txt` are not changed.

## System X, 23 Dec 2026: new transcription, attack, test failed

See `system_x_2312/README.md`. Two blind readers, 1,400 of 1,408 signs the same, with the short 7, the long hook 9 and the closed 4 now kept apart. Under a preregistered protocol (03r built, 09r held out), a 1-2 digit substitution with 2 and 3 as nulls gives a key that agrees with 14 of the 17 clearly read small letters of 03r, which it did not use, but the single measure on 09r fails (M 0.563 against bar 0.60; controls max 0.232). Decoded, not read; key proposed, not validated. Jason Alan Merchant's negative attack of 10 Dec 2026 used the old transcription.

## Dockets, and write-up of 23 Dec 2026

For the write-up the maintainers' agent (Claude) opened images 01v, 04r and 08v on the Estense IIIF server. No person has checked this.

- **01v:** "46" stands above "Capilupo da Civitavecchia", so the first docket does carry a year. The day looks like 27, not 17. The last lines of the clear letter show through from the other side of the leaf: "Civitavecchia" is written above "Roma" in the dateline, which ends in what looks like "Maggio 46". The letter mentions letters "di 20", which also fits 27 May better than 17.
- **08v:** "7 Giugno 46 / hipp.to Capilupo di Roma / alli 10 di maggio" on the left and "7 Giugno 1546" on the right. The address calls Ferrante "Vicere di Sicilia".
- The year 1546 therefore rests on both dockets. The mention of the marriage with "monsignor d'Orliens" (06v) is still not explained: Charles of Orléans died on 9 Sept 1545.
- **04r:** pencil 80c and f. 108. The first four lines were compared with `dudout/transcription_04r.txt` by eye and agree.

## System X, 25 Dec 2026: 3-token syllabary/nomenclator key recovered, read in part (159 of 185 sure, 85.9 %)

**Two solutions on one day.** joaocpst-code posted a full key, reading and translation in issue #3786 at 03:46 UTC. Kosuke Hatai opened PR #3904 at 08:34 UTC (first commit 08:33). Both start from Brice Dudout's transcription of 23 Dec 2026. The PR does not mention the issue; Kosuke Hatai confirmed on 25 Dec 2026 that the second solution was made without knowing the first. The 18 letters are the same in both, and so are the codes che, non, de, do, ta, te, ti, to, se, si, so, la, er, co, per and quel. The text below and in `system_x/` is the one of PR #3904. The two differ here:

| place | issue #3786 | PR #3904 (kept) | why |
|---|---|---|---|
| `17 4-`, 03r.21 | almen[o] buon | almen da buon | the row 17/18/19/10 = da/de/di/do |
| `19 4-`, 03r.17, 03r.24, 09r.02 | open (particle) | di tocar, di quel, di Como | the same row; fits three times |
| `64 4-`, 03r.12, 09r.11 | le (consi[le]rei, mostrando le) | gli (consiglierei, mostrandogli) | no letter has to be supplied |
| 03r.16 | per mandar altri | per man d'altri | the key gives `permandaltri` |
| 03r.18 | su lui uo | sul uiuo | the same letters, divided otherwise |
| `15 4-`, 03r.25 | et | open | one place only |
| `71 4-`, `75 4-` | [V.E.], [S.S./V.S.] | open | persons; not proved |
| fruits | of the Priory of Barletta (from the context) | of Como (`di Como`, 09r.02-03) | Como is in the text with 19 4- = di; see "Date of system X" below |

**Date of system X: open (proposal by João Costa, 25 Dec 2026).** The dockets of 1546 stand on system Y leaves. João Costa now dates 03r and 09r to 1548-1550, because Bernardino della Croce became bishop of Como only on 24 September 1548. By the *Dizionario storico della Svizzera* (P. Crivelli, as cited by João Costa) Charles V and Ferrante Gonzaga, governor of Milan from 1546, kept the new bishop from taking possession until 15 November 1550. That fits "i fruti di Como", "il poseso" and "il dar la posesione". It would also explain why hand and cipher differ from system Y.

- Checked in the review: Catholic-Hierarchy has della Croce as bishop of Casale (1546), Asti (1547) and Como (24 September 1548). The article in the *Dizionario* and the blocked possession were not checked.
- Not settled: the two leaves carry no date in the text, and nobody has shown that they do not belong to the letter of 10 May 1546. The Priory of Barletta, the first proposal of issue #3786, stays as the other possibility for 1545-46.
- Codes proposed with this date, not used in the reading and not counted: `75 4-` Ferrante Gonzaga (S.E.), `71 4-` Charles V (S.M.), `70 4-` a second person with a feminine title. A point to weigh for the first: the packet as a whole is addressed to Ferrante, and the writer addresses the reader as "uoi" in the last sentence of 03r.

See `system_x/README.md`, `system_x/key_X.tsv`, `system_x/key_X.json`, `system_x/decode_X.py`, `system_x/decryption_X.txt`, `system_x/reading_X.md`, and `system_x/translation_X.md`.

- **Structure recovered:** Every overlined `4-` (78×) and `5-` (3×) is a terminal marker combining with the two preceding non-null digits to form a 3-token syllabary, high-frequency word, or nomenclator code (`X Y 4-`, `X Y 5-`). Vertical separators `|` isolate `X Y 4-` as standalone 3-token blocks 10 times without ever splitting one internally. Removing them leaves an 18-letter monographic digit substitution with zero homophones (`0=s, 1=e, 7=a, 8=i, 9=o, 05=t, 06=r, 40=u, 41=n, 45=c, 46=d, 49=f, 55=p, 58=h, 64=l, 65=m, 77=g, 78=b`), ubiquitous nulls `2` and `3` (including inside 2- and 3-token codes), isolated terminal null/stop `6`, and standalone conjunction ligature `8 9 = et`. Prefix collisions (`7` vs `77`/`78`; `0` vs `05`/`06`) require Viterbi DP rather than greedy longest-match.
- **Regular syllabary grid:** Skipping null digits `2` and `3`, the `d`, `t`, and `s` rows progress sequentially across vowels `a, e, i, o`: `17/18/19/10 4-` = `da/de/di/do`; `41/44/45/46 4-` = `ta/te/ti/to`; `48/49/40 4-` = `se/si/so`. High-frequency codes: `00 4-` / `11 4-` = `che`, `14 4-` = `non`, `58 4-` = `quel`, `64 4-` = `gli`, `85 4-` = `per` (plus single-occurrence `51 4-` = `la`, `69 4-` = `er`, `91 4-` = `co`).
- **Ciphertext-only recovery & coverage:** Separating `X Y 4-`/`X Y 5-` and running Beam-Viterbi SA on `03r` alone (0 glosses, 0 `09r`) recovers all 18 base letters (4 of 12 restarts converge to the same global optimum). Evaluated on `09r` with `decode_X.py` (`measure_1555.py` `cover()` and `lexicon_1555.txt`), the 18 base letters alone give `M = 0.7049` (129/183; 200 controls max `0.3060`), and the full `key_X.json` gives `M = 0.8048` (202/251; 200 controls max `0.4204`, mean `0.2835`). Because `09r` was burnt on 23 Dec 2026, this is a post-hoc validation backed by (1) `03r`-only automatic recovery, (2) regular syllabary progressions, (3) 13 of 18 base letters matching the contemporary interlinear glosses on native Estense IIIF crops with zero contradictions, and (4) historical/prosopographical coherence.
- **Strict counts (cipher words only, clear passages on `03r` excluded):** `03r` 98 of 114 sure (**86.0 %**; 4 probable, 1 restored, 11 open/unresolved = 16 holes; 89.5 % sure + probable); `09r` 61 of 71 sure (**85.9 %**; 4 probable, 1 restored, 5 open = 10 holes; 91.5 % sure + probable); total **159 of 185 sure (85.9 % strict; 90.3 % sure + probable)**.
- **Content:** Both folios concern **Bernardino della Croce** (1502–1568, later bishop of Casale in June 1546 and of Como in 1548), the ecclesiastical revenues of **Como** (*i fruti di Como*, `09r.02–03`), and possession (*il poseso* / *la posesione*), along with a reference to **Camillo Olivo** (*l'Oliuo*, `03r.24`). That della Croce had revenues of Como as early as 1546 is a conjecture: Kosuke Hatai has no source for it (25 Dec 2026). On `09r`, pencil `80h` (bottom left) and `112` (top right) were confirmed on the Estense IIIF image.
