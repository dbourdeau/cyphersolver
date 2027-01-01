# Johan Banér to Gustav II Adolf, 6 April 1627: seven number-cipher passages in a Swedish letter, read from Banér's clear letter of 31 March (catalogue 2568)

Status: read in part (23 of 28 cipher words, 0.821; key recovered based on adjacent plaintext); written up 9 Dec 2026
(docs/baner1627.html; claims review owed)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Stockholm, Riksarkivet, *Skrivelser till konungen*, SE/RA/1133/1133.07/3 (Banér), image series R0000623 (Public Domain
Mark), images 356-357 (printed fol. 42-43). Viewer https://sok.riksarkivet.se/bildvisning/R0000623_00357. A Swedish letter
of Johan Banér to Gustav II Adolf, dated "den 6 Aprilis 1627"; on 357 left seven short runs of comma-separated numbers,
each closed by a colon, set into the clear text. Not a cipher of `baner1640` (Banér to Stålhandske, 1640): the two tables
agree on 2 of 40 shared groups.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1573, 9 Dec 2026**, with a Zenodo deposit
10.5281/zenodo.25003755 (CC BY 4.0; shared with issues #1572 Wrangel and #1574 Johan Casimir; downloaded 9 Dec 2026,
SHA256SUMS checked for the files copied; PDF report not copied). His gist could not be reached from here. Files in
`contributor_kvant/`.

## How it was read

Three leaves earlier in the same volume (images 353-354) Banér's clear letter of 31 March 1627 reports the same matters,
nearly word for word: on 353 (round 29, from the image) "Stadzens borgare Här ifrån och till Wilda[n]", "en hop
Saporossky Kasaker", "Doctor Dalings", and on the right page "skiepsfart Uppå Windo Libaou och Wäinmelen, så at Litoarne
ifrån der orter medh Salt och Sill ...". He aligned every cipher run with it. That gives 57 letter groups (1-116, one to
four homophones, no order found) and four name groups: 498 Doctor Daling, 1324 Littowerne, 1344 Wäinmelen (Memel), 1559
Windo (Windau). The group read "III" by the catalogue vetting is 111 (b) and "1559" is Windau, not a year.

## Checked here (round 29, 9 Dec 2026)

- Images 353 and 357 opened (IIIF): the clear parallel on 353 is there as he says; the seven runs on 357 left are where his
  transcription puts them (not compared group by group).
- `key.tsv` on `transcription.txt` gives his decryption (`decryption.txt`, unedited).
- **Recount** by the read bar: 28 cipher words, 23 read, 5 holes, read share 0.821. His count was 28 of 28 with the letters
  supplied from the parallel. The holes: *wildet* for Wilden (26 t), *u?fordrde* for upfordrade (a group lost in the gutter,
  no a), *stilletandet* for stillestandet, *va?or* for waror (a group clipped in the gutter), *lpggs* for ligga. The
  parallel letter gives every one of these words; the cipher does not spell them.
- **Statistical test** (`docs/_validate.py`, sv-modern): 138 tokens and 57 types; reading -3.140 per letter, random keys
  -6.202, a key fitted to shuffled text -2.452 at best (mean -2.598): underdetermined. A table with this many single-use groups cannot be judged
  by a letter model; the parallel clear letter is the evidence, and it is strong (the same names, places and phrases in the
  same order).
- The clear text between the runs is his transcription, not checked letter by letter (his "medh daler och dill" stands where
  the parallel has "medh Salt och Sill").

Outcome: **key recovered based on adjacent plaintext** (Banér's clear letter in the same volume), class read in part
(0.821), key recovered.

## Prior art

None known. Catalogue 2568 was vetted as open; the parallel clear letter was not connected with it before. DECODE, editions and the
literature not searched here.

## Remaining gaps

- Wilde[n], stille[s]tandet, [?ligga]: the cipher spells wildet, stilletandet, lpggs - blocker: illegible; the writer's slips,
  read as written and counted as holes; the parallel gives the words
- [?upfordrade] and wa[r]or: one group each in the binding gutter - blocker: needs-physical-access; the gutter hides the figures
  on the scan

## Escalation

- [x] siblings: the volume paged by him; the clear letter of 31 March (353-354) is the parallel.
- [x] clear-pages: the clear letter is the source of the values.
- [x] known-keys: the 1640 Banér key (`baner1640`) agrees on 2 of 40 groups; not this table.
- [x] print: one web search (9 Dec 2026: Banér, 1627, Windau, Libau, Memel, Doctor Daling): no edition or decipherment found; printed Swedish series not searched by hand.
- [x] key-rebuild: every group has a value; the holes are spelling, not missing values.
- [x] retry: the gutter groups re-read by both his readers; unreadable on the scan.

## Transcription doubts

- P3 L5 second group (after 34, *u?fordrde*) - read: unread; checked: image, decode, his crops; on R0000623_00357 at full size (4930 px, 9 Dec 2026) "skola wara 34," is followed only by a stroke at the edge of the gutter; counted as a hole.
- P3 L5 first group (*hop*) - read: 46 (p); checked: image, decode, ajbeling's AI readers (issue #1924): 45, 46 (full size) and 48 for the second digit, the hooked top and closed lower loop read as this hand's 6; only 46 is in the key and the clear letter (353) has "en hop"; kept as 46, read.
- P7 L18 third group (*va?or*) - read: 3? (he takes it for 36, r, from the parallel); checked: image, decode, his crops; at full size "100, 116, 3" with the second figure lost in the gutter; counted as a hole.
- P6 L15 last group (*fr|i*) - read: 78 (r); checked: image, decode, his two readers (7? / 76), the parallel *frij*; at full size "91, 7" with the second figure clipped at the gutter; 78 = r is attested in *utforda*.
- P1 L0 last group (*stadsen*) - read: 56 (n); checked: image, decode, his wider crop, the parallel *Stadzens*; at full size "96, 5" with the second figure clipped at the gutter.
- P6 L16 3 with a ring (*utgår*) - read: 3° = å; checked: image, decode; at full size the ring stands over the 3 in "30, 3, 36".
