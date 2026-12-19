# Częstochowa Home Army Inspectorate, three cipher slips, 1944 (catalogue 4889, 4890, 4891)

Status: attempted, open (18 Dec 2026). No key and no reading. Not written up.

Archiwum Państwowe w Częstochowie, Inspektorat Armii Krajowej w Częstochowie, 8/399/0/-/41 (the folder is described as
1944). Three slips, separate catalogue entries, kept together here because they come from one folder and one attempt:

| catalogue | fol. (public scan) | form | transcription |
|---|---|---|---|
| 4889 | fol. 3 (scan 5) | typewritten three-digit groups, five lines | `4889.txt`: 83 groups, 75 types |
| 4890 | fol. 6 (scan 8) | handwritten three-digit groups, header "Baj." or "Bej." | `4890.txt`: 25 groups, all distinct |
| 4891 | fol. 8 (scan 10) | handwritten dotted pairs, two lines, left edge torn | `4891.txt`: 35 pairs |

No clear copy, interlinear decipherment or key sheet is on the three slips.

## The attempt (Jakub Frąckiewicz, issue #2716, 18 Dec 2026)

Jakub Frąckiewicz (KubaFracek; model assistance Grok 4.7, scripts in Python, not posted) transcribed the three slips
from the public scans and ran four ciphertext-only tests against the known Home Army square family. Each search first
had to recover a same-length control. All four fail:

1. The Sanatorium square (Marek Jedynak, *Przegląd Historyczno-Wojskowy* 2016 no. 4, documents 3 and 4), by keyword
   search: the search recovers an 83-letter and a 35-letter encipherment of Polish with its keyword; on the slips, in
   both coordinate orders, after dropping any one digit of a triple or regrouping the digits into pairs, the best scores
   (about -14 to -15) sit with a null hill-climb of random pairs; real Polish of this length scores about -9.
2. A short digit additive on that square (the October 1943 order leaves the key as "S..."; numeric codes were
   camouflaged by a short additive), periods 1-3: recovers the additive on a control; the slips score about -14 to -17.
3. A first-column window (the Iskra-Dog construction widened to ten digits): recovers an 83-letter control; the slips
   score with the null. 4890 can be driven to about -11 and still gives no Polish words; not offered as a reading.
4. No digit position is a check digit above chance. 83 tokens and 75 types are below the unicity of an unknown
   codebook, so no code values are guessed.

He reports that the printed Sanatorium table (a ten-column window on `abcdefghijklłmnoprstuwyzż.`, keyword on the
diagonal, ł omitted from the last row) reproduces Jedynak's four messages, and that the footnote "Odjeżdżam zaraz" is
the editor's spelling (cell 20 is i, so the cipher reads `odieżdżamzaraz.`). Not checked here (Jedynak 2016 is on
CEEOL, not opened). Prior art: none found for these slips; Jedynak publishes the 1943 Końskie key and one message, and
the "szyfr 436" line in the 2004 Częstochowa reprint is a radio indicator for orders to Okulicki, not a key.

Checked in review (18 Dec 2026), on the szukajwarchiwach.gov.pl `_max` scans (scan 5 3500x924, scan 8 3500x878, scan 10
3320x764): the counts recompute (4889: 83 groups, 75 types, eight groups twice: 676, 157, 496, 656, 250, 967, 259 and
545 545 consecutive, none three times; 4890: 25 distinct, only 656 shared with 4889; 4891: 35 pairs, 46 and 12 twice).
All 83 groups of 4889 and all 25 of 4890 agree with the scans. The search scores cannot be rerun (scripts not posted;
asked on #2716).

lskarada claimed 4889 on #2717 (18 Dec 2026, four minutes after this attempt). A claim holds no result back; he is
pointed to these negative tests so the same squares are not retested.

## Transcription doubts

- 4889 677 (line 2) - read: 677; checked: image, transcription; the 6 is struck over another digit.
- 4889 274 (line 2) - read: 274; checked: image, transcription; the 4 is typed over a 7.
- 4891 the first pairs of both lines - read: ?0, ?1; checked: image, transcription; the left edge is torn.
- 4891 89 24 02 58 (line 1) - read: as given; checked: image, transcription; under the archival stamp, not marked uncertain in the issue though its note says the stamp digits stay marked; 89 could be 19 on this scan.
- 4891 7? ?5 (line 2) - read: as given; checked: transcription; the contributor's own marks.

## Remaining gaps

- 4889, 4890, 4891: no key - blocker: no-key-material; the Sanatorium square, a short additive on it and a first-column window fail against same-length controls; no key sheet in the folder
- An unknown codebook - blocker: too-short; 83 tokens, 75 types, below the unicity of a codebook
- 4891 under the stamp and at the torn edge - blocker: illegible; 89 24 02 58 under the stamp, the first pair of each line torn

## Escalation

- [x] siblings: the slips of the same folder are these three; the neighbouring folders of the fonds were checked by the contributor (no key named there in his report)
- [x] clear-pages: none on the slips
- [x] known-keys: the Sanatorium square (Jedynak 2016), a short digit additive on it, a first-column window of the Iskra-Dog kind: all fail against controls
- [x] print: Jedynak 2016 (the Końskie key of 1943 and one message), the 2004 Częstochowa reprint ("szyfr 436" is a radio indicator for orders to Okulicki)
- [n/a] key-rebuild: too short for an unknown codebook
- [ ] retry: the contributor's three search scripts, to rerun the controls (asked on #2716)

## Credits

- Jakub Frąckiewicz (kubafracek): transcriptions and the four tests (issue #2716), with Grok 4.7.
