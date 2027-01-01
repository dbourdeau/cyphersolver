# Partyet 1721: the consul at Cadiz to the Conseil de Marine, 7 April 1721 (catalogue 541)

Status: read in part, open avenues (10 Dec 2026, strict hole rule: 31 of 35 cipher words sure, 88.6%, 4 holes; the maintainer's ruling, delegated, on the replay of 10 Dec 2026: the two letters that no group gives, in ayant and incessamment, count as holes, so the floor for short texts no longer holds). Before: read by the floor for short texts (19 Nov 2026; recounted 18 Nov 2026 over cipher words, sure words only: 33 of 35, 94.3%); read (Brice Dudout, 28 Oct 2026; 35 of 35 words read in their sense, 33 certain, 2 probable; Daniel Bourdeau's 95% rule).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Published write-up:
https://bdudout.github.io/europe-chiffree/en/documents.html#partyet-1721

## Document

Archives nationales (Pierrefitte), AE/B/I/226, fols. 92v–93 (“Correspondance des consuls de France à Cadix, 1721”), image 097 of the virtual inventory room; inventory FRAN_IR_053989: “[suite en chiffre, non transcrite]”.
7 April 1721 (signed original). Cadiz → Paris (Council of Marine).
Sender: Pierre-Nicolas Partyet, French consul at Cadiz. Recipient: The members of the Council of Marine (the Regency’s Polysynody).
Register: https://www.siv.archives-nationales.culture.gouv.fr/siv/UD/FRAN_IR_053989/c-4rabgueg1--1nhmlktmav9d2 (image 097 for fols. 92v-93). Images not included.

The French consul at Cadiz reports the quarrel between the captain general of the sea, Pedro de los Ríos, the intendant Patiño and Dormay, commander of the marine guards. When he comes to judge, he switches to cipher; no decipherment of these six lines survives in the register, and the inventory of the Archives nationales still marks them “not transcribed”. The neighbouring letters in the same register, deciphered between the lines by the Council’s clerks, allowed us to rebuild the cipher table.

## System and key

Cipher of the Cadiz consulate (c. 1719–1722): a numerical table from 1 to 465, in alphabetical order, each initial giving first its syllables then its words (140 da, 141 de, 142 di, 143 do, 144 du, 145 dont, 146 dans…); several numbers for letters and syllables; code words underlined in the dispatch.

The table (`key.tsv`) was rebuilt only from the contemporary interlinear decipherments of Partyet's neighbouring letters in the same
register (31 March, 4, 11, 12 and 19 May 1721, fols. 86-118v) and frozen (SHA-256 bf94d6f5...0efb) before validation.
Values attested after the freeze, in the held-out glossed letters only (never from the target): 212 = gi ("contagion", 23 Feb 1721),
106 = comme ("com·me·rce", 6 Jan 1721), 133 = commerce, 290 = même, 215 = grand, 80 = bien ("homme de bien", 1722).

## Validation

Held-out glossed letters of 6 and 27 January and 23 February 1721 (fols. 14, 14v, 46, 46v-47, 63v-64): about 280 numbers transcribed,
then deciphered with the frozen table, then compared with the contemporary decipherment. Of the ~235 numbers covered by the table,
no disagreement; the rest are code words absent from the training letters. Caveat: the contemporary decipherment is on the same image
as the numbers, so the transcription was not fully blind.

## Reading

First published decipherment, to our knowledge. 77 cipher numbers, 35 words. Published under Daniel Bourdeau’s rule: 95% of the words read in their sense. Here: 35 of 35 words read in their sense (100%), of which 33 certain (94%) and 2 probable: dernie{r} and déci{dé}, whose endings are lost in the binding (see the notes). The code word 392 = “service” is attested by three contemporary decipherments in the same table (1725, 1730). No word unresolved.

Files: `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv`.

## Notes

- Who is “the latter”? Grammatically the last named is “this general”, Pedro de los Ríos; the reproach may also be aimed at Dormay, who has just been mentioned. The cipher does not settle it. José Patiño was then intendant general of the Spanish navy at Cadiz; the company of the marine guards (the cadets’ academy) had been founded there in 1717.
- The two probable words, and “service”. (1) dernie{r}: the last number of the line (141.42.307.8.4‹·›) is lost in the binding; 141 de, 42 r, 307 ni, 8 e are certain. (2) déci{dé}: the line ends with 141.96 (“dé ci”) at the edge of the binding; the last syllable is not visible. (3) service: the number 392, underlined like the code words, is absent from the glossed letters of 1717–1722; first published as a restoration (the phrase “pour le bien du s…” and the place of 392 among the s- words of the alphabetical table, after 385–389 sa…su, before 412 ta), it is then attested in three glossed letters in the same table (registers AE/B/I/230 and 239): “pour le bien du service” = 347.261.80.144.392 (Gibraltar, 7 June 1725, the same sequence as in our dispatch); “au service du Roy” = 50.392.144.377 (28 November 1730); “au service de Sa M. C.” = 50.80.144.392… (12 December 1730).
- The other values. All are attested by contemporary decipherments: 80 = bien (“homme de bien”, 1722; “bien”, 31 March 1721), 106 = comme (“com·me·rce”, 6 January 1721), 212 = gi (“conta·gi·on”, 23 February 1721), 285 = ment (“arme·ment”), 280.30.372.30 = Ma·d·ri·d.
- Prior work. The inventory of the Archives nationales notes “[suite en chiffre, non transcrite]”; the register holds no decipherment of this passage, whereas the neighbouring letters carry one. As of 28 October 2026 Daniel Bourdeau’s repository holds only the catalogue entry.

## Group 392 = service (attested)

Group 392 is absent from the glossed letters of 1717-1722 (OCR sweep of 61 letters, ~6,700 numbers). It was first
restored from the phrase "pour le bien du s..." and its place among the s- words of the alphabetical table, and is now
attested in three glossed letters in the same table: "pour le bien du service" = 347.261.80.144.392 (AE/B/I/230,
Gibraltar, 7 June 1725, the very same sequence), "au service du Roy" = 50.392.144.377 (AE/B/I/239, 28 Nov 1730),
"au service de Sa M. C." = 50.80.144.392... (AE/B/I/239, 12 Dec 1730).

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

35 cipher words: 33 certain, 2 probable (dernie{r}, déci{dé}, whose endings are lost in the binding). Sure words only:
**33 of 35 = 94.3%**: class **read -> read in part** (superseded on 19 Nov 2026 by the floor for short texts, below) (was 100%). The two endings are lost in the binding, so only the
original or another copy could settle them. No image re-read. `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

## Floor for short texts (19 Nov 2026)

README rule of 19 Nov 2026 (owner's decision): a document of fewer than 40 cipher words is read when its holes are at most 5% of its cipher words or at most 2 words, whichever allows more; never for 40 words or more. Applied to the counts of 18 Nov above, nothing recounted, for the documents under 95%:

- an-ae-b-i-226-f92v: 35 cipher words, 2 holes -> **read** (floor used)

Every document is now read: the class is **read** (no change from before the recount of 18 Nov).

## Issue #938 (1 Dec 2026): counting groups, and the replay proposal

Brice Dudout (with Claude, no person has re-read the image for this) answered the replay / Lean proof proposal. Recorded here:

- **Group count.** `transcription.txt` has 10 + 13 + 13 + 15 + 15 + 12 = 78 positions: 77 legible groups and the
  damaged `4?` at the end of line 1 (42 or 44; the end of the line is lost in the binding). At least one more group
  is hidden in the binding after `141.96` at the end of line 3 and is not transcribed. Neither 77 nor 78 counts it,
  so both describe the groups visible on image 097, not the full passage.
- **Label decided by the maintainer (1 Dec 2026):** "68 of 77 legible, damaged group apart". A damaged group cannot
  be checked, so it stays out of the denominator; the 78 position figure is not used.
- **Where the 68 comes from (author's breakdown, not our replay).** The 9 legible groups outside exact passages are
  the 4 legible groups of dernie{r}, the 2 of déci{dé} whose ending is supplied, and 212 (gi), 106 (comme) and 392
  (service); the last three are in the published `key.tsv` (SHA-256 675e41bd...a6cc, checked on main) but not in the
  table frozen on 28 Oct (`key_v1.tsv`, not in the repository). With the published key 71 of 78 would be expected. Which
  key the maintainer's 68/78 replay used is not recorded in the repository.
- **Replay proof.** `tools/replay_proof/`, `table_replay.tsv` and `verify_all.py` are not on main, so no proof claim is
  made. The author's list of what such a proof does not cover (the Python hand-over, the transcription made by an AI
  agent from the images, how the key was obtained, the language, finiteness) belongs with any report of it.

## Replay with key.tsv, and the segmentation (10 Dec 2026)

`replay/replay.py` (output `replay/replay.out`), written here, applies `key.tsv` (SHA-256 675e41bd...a6cc) to the 77
legible groups of `transcription.txt` and aligns the result with the cipher passage of `reading.md`.

- **Count with the published key: 71 of 77 legible groups** have a key value and sit in a word read exactly. The 6 others
  are the 4 legible groups of dernie{r} and the 2 of déci{dé}; no legible group lacks a value. This is Brice Dudout's
  expected 71 (he wrote "71 of 78"; the damaged `4?` is outside the denominator under the maintainer's label).
- **Count with the rows above the line "values attested after the freeze"** in `key.tsv`: **68 of 77**; the three
  more groups are 212 (gi), 106 (comme) and 392 (service). These rows are our approximation of the table frozen on
  28 Oct (`key_v1.tsv`, SHA-256 bf94d6f5...0efb, not in the repository), not the frozen file; 80 = bien sits in both
  parts of `key.tsv`. The 68 matches the maintainer's label, which supports the author's explanation that the 68 came
  from the frozen table; it does not prove which key that replay used.
- **Segmentation.** The reading's letters (accents and punctuation dropped, v = u) were aligned with the 77 groups, each
  group taking any of its values (9 i/oi/y, 11 u/ou/v, 96 ci/cy, 385 la/sa, 386 s/se and so on), every alignment
  counted by dynamic programming. No alignment is exact. The best leave **2 letters of the reading that no group gives**,
  and there is **exactly one** such alignment: the second m of *incessamment* (`385.285` sa + ment gives *incessament*)
  and the second a of *ayant* (`7.240.38.44` a y n t gives *aynt*). With those two letters allowed, the division of the
  passage into groups is unique, multi-valued groups included.
- **The two letters are supplied without a mark.** Under the decryption rule (16 Nov 2026) a letter the key does not give
  is marked and counts as a hole. *incessament* may be the writer's spelling (the reading keeps old spellings such as
  *devroit*, so it should then print it); *aynt* is either a slip of the writer or a group missed in the transcription
  (a 7 between 240 and 38), which only the image can tell. If both count as holes, the strict count is 31 of 35 words
  (4 holes), and the floor for short texts (at most 2 holes under 40 words) no longer holds: the class would become
  **read in part**. First left unreclassed, pending the maintainer's ruling. **Ruling (10 Dec 2026, delegated to the
  coordinator): the strict hole rule applies.** Both letters are holes, now marked ⟨m⟩ and ⟨a⟩ in `decryption.txt` and
  `reading.md`; 31 of 35 cipher words, 4 holes, class **read in part**. The image check stays workable (the Archives
  nationales viewer is refused by this session's network only). If the image shows a 7 between 240 and 38, *ayant* is
  read and the count becomes 32 of 35; if *incessament* is the writer's spelling, the reading should print it and the
  word is read; with both, 33 of 35 and the floor holds again.
- No `replay.py` adapter for `docs/_replay.py` was added. That tool takes one value per sign and counts only same-length
  polyphony, so it would class 9 = oi (*devroit*), 385 = sa and 386 = se as unmarked as well. It would also fail the
  write-up check on the two letters above until they are settled. `replay/replay.py` handles cells with several values.

## Remaining gaps

- the binding group after 141.96 and the damaged 4? (42 or 44) - blocker: illegible; the binding hides them (the endings of dernie{r} and déci{dé}, 2 holes)
- *ayant* and *incessamment*, one letter each that no group gives (2 holes) - blocker: workable; `7.240.38.44` gives *aynt* and `385.285` gives *incessament* (replay of 10 Dec 2026). Whether a 7 was missed after 240, and whether *incessament* is the writer's spelling, needs the image; the Archives nationales viewer (siv.archives-nationales.culture.gouv.fr) is refused by this session's network only

Not a gap in the reading, but open: the frozen table `key_v1.tsv` (SHA-256 bf94d6f5...0efb) is the author's file and not in
the repository, so the replay used our approximation of it (the rows of `key.tsv` above its freeze line).

## Transcription doubts

- 4? (fol. 92v l. 1, last group) - read: 42 or 44 (r or t, the ending of dernie{r}); checked: decode; the binding hides the rest, image not seen here
- 240.38 (fol. 93 l. 2, *ay⟨a⟩nt*) - read: y n, with no group for the second a; checked: decode (replay); a 7 missed between 240 and 38 is possible, image not seen here (workable)
- 385.285 (fol. 93 l. 1, *incessam⟨m⟩ent*) - read: sa ment; checked: decode (replay); the second m may be absent from the dispatch (the writer's spelling), image not seen here (workable)

## Escalation

- [x] siblings: the neighbouring Partyet letters of AE/B/I/226 (31 Mar, 4, 11, 12, 19 May 1721) gave the table; the held-out glossed letters of Jan-Feb 1721 tested it; registers AE/B/I/223-240 swept for 392 (Brice Dudout)
- [x] clear-pages: the clear text on both sides of the passage is in `reading.md`; it does not repeat the cipher sentence
- [x] known-keys: the Cadiz consulate table (`key.tsv`) is the known key; no other table applies
- [x] print: no edition or decipherment of the passage found; the inventory marks it "non transcrite"
- [x] key-rebuild: every group of the passage has a value in `key.tsv` (the replay of 10 Dec 2026, `replay/replay.py`); the two holes are letters no group gives, not missing values
- [ ] retry (open, allowed in the open-avenues tier): the image check of fol. 93 l. 2 (a 7 between 240 and 38?) and of *incessament* - workable; the Archives nationales viewer is refused by this session's network only
