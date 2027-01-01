# Herman Wrangel to Gustav II Adolf, 20 August 1628: six unglossed cipher lines in a German letter from the Prussian campaign (catalogue 5304)

Status: read in part (31 of 33 cipher words, 0.939, with the Sadler dispatch of 2 Oct 1628 (8/8) added by PR #2895; the 1628 Wrangel lines alone 23 of 25, 0.92; key recovered based on adjacent plaintext); written up 9 Dec 2026
(docs/wrangel1628.html; claims review owed)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Stockholm, Riksarkivet, *Skrivelser till Gustav II Adolf*, SE/RA/1133/1133.07/34, fol. 56r-v (image series R0002229,
Public Domain Mark), images 334 right and 335 left. Viewer: https://sok.riksarkivet.se/bildvisning/R0002229_00334;
IIIF `https://lbiiif.riksarkivet.se/arkis!R0002229_00334/full/max/0/default.jpg`. A letter of Field Marshal Herman
Wrangel headed "20 Aug: 628", almost all in dot-separated numbers; the chancery wrote its decipherment over most lines.
Catalogue 5304 is the six consecutive lines in the middle of 334 right, from 60·14·53·46·74 to 73·70·28·74, which carry
no gloss of their own.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1572, 9 Dec 2026**, with a Zenodo deposit
10.5281/zenodo.25003755 (CC BY 4.0; shared with issues #1573 Banér and #1574 Johan Casimir; downloaded 9 Dec 2026,
SHA256SUMS checked for the files copied; PDF report not copied). His gist (gist.github.com/Precatio/8883dc1c...) could not
be reached from here. Files in `contributor_kvant/`.

## The system (his table, `key.tsv`)

- Groups 10-112 for letters, two halves side by side: a-m on even groups, n-z on the odd groups next to them (10, 12, 14 a
  and 11, 13, 15 n; 16, 18, 20 b and 17, 19, 21 o; ... 102, 106, 110 m and 104, 112 z), two to four homophones a letter;
  u and v share 61, 65, 66, 67; w is 73, 78. No x or y seen.
- Rebuilt by him from the glossed lines of 334 right with zero-seed EM, tested on the glossed 335 left (his figure: raw EM
  SM 0.658, then the regular two-half structure filled the rest).
- Three-digit groups above the letter range occur elsewhere in the letter (words or names; the gloss writes a word over
  some of them); none in the six lines, and they are not collected here.

## Checked here (round 29, 9 Dec 2026)

- **Replay.** `key.tsv` applied to the 121 groups (`decryption.txt`, unedited) gives his German letter for letter.
- **Image check** (IIIF, full size): the six lines agree with `transcription.txt`. In line 4 the group after 30 is heavily
  overwritten; he reads 34 (e, *derff*). In line 5 the l-groups look like 94·94 rather than his 94·98 (both l; no change to
  the text).
- **The gloss runs on into the six lines.** The chancery gloss over line 2 reads (round 29, from the image, not
  letter-checked) "Ich [...] compagnie Dragoner nach Liebenau geschicket hat sich zugetragen dz vier Compagni", and over
  line 3 "Cosacken und dreij compagnie Dragoner in dorff vol versteckt": more than lines 2-3 hold. The glossator gave a
  condensed rendering of the six lines there ("in dorff vol versteckt" for the cipher's *hinten dem Dorff in einer Hülle
  forstecket*). So the six lines were deciphered at the time in summary; the word-for-word text is the key's.
- **The last words.** His reading ends "und wi die Draguner widr a[nkommen ...]". The cipher continues on the next line
  (glossed "und wie die Dragoner") with 51 61 13 34 35 70 102 28 17 35 42 = *guner im dorf*, then *kommen* in clear: line 6
  ends "wi die draguner wi dra-", the phrase written twice. Corrected in `reading.txt`.
- **Recount** by the read bar (corrected letters are holes): 25 cipher words, 23 read, 2 holes, read share 0.92
  (`research/reading_audit/v10_relabel.py` measure_text). His count was 25 of 25 with the two letters supplied. Below
  95%: read in part.
- **Statistical test** (`docs/_validate.py`, de-modern): reading -2.866 per letter, random keys -6.528 (z 7.6), shuffled
  refit best -2.885: underdetermined, as expected for 121 groups. His de17 permutation test (z +14.88) is his figure; it
  does not test a fitted key against the shuffled text. The gloss on the neighbouring lines is the verification of the
  key.

Outcome: **key recovered based on adjacent plaintext** (the gloss of the same letter), class read in part (0.92), key
recovered, codes open 0.

## Independent check (issue 2455, 14-15 Dec 2026)

Brice Dudout, a maintainer, with Claude drafting, made a blind transcription of the six lines (121 groups, Riksarkivet R0002229_00334) and applied the key unchanged: all 121 groups agree with `transcription.txt` and the key gives `decryption.txt` letter for letter, except one group its blind pass could not read (L4 g13, the blot). Doubtful signs were put to a human reader on shape plates with control questions (3/3 and 3/3 right, shapes only, values converted afterwards): L4 g13 is 34 (see above), [h]inten is 36 (not 63, three crops), and L4 g17 = 70, L1 g20 = 46, L5 g7 = 98 are confirmed. The questions were chosen where a count could move, so agreements are informative and a "change" answer is no error rate. Not strictly blind: the transcription was made before the detailed reading of `transcription.txt`, but the verifier cannot rule out having seen it. The count stays 23/25 (92.0%); 95% is not reachable. Checked here from the issue; the scan was not opened.

## Prior art

The chancery gloss on the leaf (above). DECODE, editions and literature not searched here; his plan records no target
folder or PR for the item on 9 Dec 2026.

## Remaining gaps

- [h]inten (line 4): the cipher has 36 (e) where the sense wants h - blocker: illegible; a writer's slip, read as written
  and counted as a hole
- D[o]rff (line 4): the group after 30 reads 34 (e), where the sense wants o - blocker: too-short; a writer's overwriting or
  slip kept as a hole; both digits were readable to a human on a shape plate (14-15 Dec 2026, issue 2455), so it is no
  longer illegible, and 21 (o) is not supported

## Escalation

- [x] siblings: the glossed lines of 334 right and 335 left are where the key comes from; the gloss over lines 2-3 gives
  the six lines in summary.
- [x] clear-pages: the clear opening and the clear words between groups read as context.
- [n/a] known-keys: the table is rebuilt from the gloss of the same letter.
- [x] print: one web search (9 Dec 2026: Wrangel, 1628, Liebenau, Cossacks, dragoons, cipher): no edition or decipherment found; the printed series of letters to Gustav II Adolf not searched by hand.
- [x] key-rebuild: every group of the six lines has a value.
- [x] retry: both holes re-read on the image in round 29; the overwrite was not read then; a human plate answer (issue 2455) reads it as 34 (e), a slip kept as a hole.

## Transcription doubts

- the group after 30 in line 4 (*derff*) - read: 34 (e); checked: image, decode; heavily overwritten; a human reader (Brice Dudout, shape plate, 14-15 Dec 2026, issue 2455) read the first digit as 3 and the last as 4, so 34 as read here, and 21 (o) is not supported; the sense wants o (17, 19 or 21), so a writer's slip counted as a hole.
- 36 in line 4 (*einten*) - read: 36 (e); checked: image, decode; clearly 36 on the image; the sense wants h (60, 62, 63);
  a writer's slip, counted as a hole.
- 94·98 in line 5 (*hulle*) - read: 94 98 (his); checked: image, decode (94 and 98 are both l); the second group looks like 94 on the image; both are l,
  no change to the text.
- 70 in line 4 (*in einer*) - read: 70 (i); checked: image, decode; the 7 is open at the top; i by the sense and the key.


## Second document: Philipp Sadler to Axel Oxenstierna, Wormditt, 2 October 1628 (added 20 Dec 2026, Viktor Kvant / Precatio, with AI agents)

Stockholm, Riksarkivet, *Riksregistraturet*, `SE/RA/1112.1/B/161` (1628), `A0038656_00159`, fol. 269 (Public Domain Mark 1.0; Zenodo `10.5281/zenodo.25375526`). Completely bare German field dispatch (zero contemporary glosses) relaying King Gustav II Adolf's operational orders during the autumn 1628 Prussian campaign.

- **Exact key match, 0 conflicts:** All 64 existing entries of `key.tsv` match cleanly, and the bare dispatch adds five newly attested values: `52 = g` (*uberzug*), `57 = g` (*coniungiren*), `107 = z` (*uberzug*), `105 = null`, and nomenclator code `203 = Ihro Maj:t` (confirmed verbatim by the parallel clear-text clause six words later: *mit den meisten trouppen sich mit Ihro Maj:t zu conjungiren*).
- **Replay & ledger (`verify_sadler_1628.py --perm`):** `38/38` letter/null tokens (`37` active, `1` null) + `{203}` decoded; `word_ledger_sadler_1628.tsv`: `8/8` bare cipher words (`100.0%`). Seeded in-repo `de-1640s` (order 4 nospace, `n = 500`, `seed = 1628`): `real = -1.956`, `null = -6.922 +/- 0.920`, **`z = +5.40` (`500/500` beaten)**.
- **Combined target count:** Wrangel 20 Aug 1628 (`23/25 = 92.0%`) + Sadler 2 Oct 1628 (`8/8 = 100.0%`) = **`31/33` (`93.9%`, stays `read in part`)**.
- **Transcription doubts (Sadler 1628):** AI reader only (Gemini agents directed by Viktor Kvant; no human eye check yet); all 39 tokens clear on `A0038656_00159`.
