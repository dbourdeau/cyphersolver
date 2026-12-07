# Memorandum for Francisco de Eraso, probably 21 January 1552: a cipher copy in the Imperial cipher of 1544-1554 (AGS Estado 1380, ff. 151-154)

Status: in progress

Archivo General de Simancas, Estado, legajo 1380 (Genoa), ff. 151-154, PARES 3567239; catalogue entry 840 ("Copia cifrada de
una memoria al secretario Francisco de Eraso", 16 images, 15 pages of cipher, no decipherment filed; swept 28 Oct 2026). Tomokiyo
(`spanish2.htm`) lists the record under the Imperial Cipher of 1544-1554 and dates it 21 January 1549, with trial syllables of the
opening lines in his page source (see `targets/figueroa1534/NOTES.md`, which records the same). No images are published here
(AGS: reproduction not allowed); the contributor's edition links to PARES.

**Contributed by Craig Vander Galien (GitHub CraigVG), issue #1386, 6 Dec 2026**, as part of the edition "Two Habsburg cipher
documents from Simancas" (Zenodo 10.5281/zenodo.24907480, CC BY 4.0; the other document is Figueroa to Alba, 20 Aug 1548, filed
in `targets/figueroa1534/cvg_1548/`). Files as downloaded on 7 Dec 2026 are in `contributor_cvg/`: the frozen key and the 1548
overlay (`key/`, shared by both documents), the sign ledger, the Italian reading text and English translation, the commentary,
the contested-readings list and the spacing table (`documents/`), his licence note and archive citations.
Not filed: his code, his README and the reviewers' working notes, which name the AI tools by product; in the three files filed
that carried such labels (`tokens_consensus.tsv`, `contested_words.tsv`, `CONTESTED.md`) the two readers' names are replaced by
`reader_a` and `reader_b` and nothing else is changed.

## What the contributor reports (his figures, not re-run)

A collated sign-by-sign ledger of the whole memorandum (16 pages), read with the published key of the Imperial cipher (AGS
Biblioteca D/00203, Meister 1906, Bertomeu Masia 2009, Tomokiyo), frozen after pages 1-12. On the first transcription of pages
13-15, 626 of 1,264 signs (49.53%) fell inside Italian words of at least four letters in an independent vocabulary, against none
of 999 randomised keys that keep the syllable families. The text discusses how to meet a French advance to relieve Parma and
Mirandola, whether to fortify or raze Mahdia, and when galleys can safely bring funds from Spain. Delivery is dated 21 January
1552 (the docket gives 21 January; the cover year 1549 is a separate filing note; the campaigns in the text and Eraso's
itinerary point to 1552) and Ferrante Gonzaga or his chancery is proposed as author, as a candidate. The apparatus records 46
contested positions. "Vetted" in his edition means review by a different AI tool plus a documented search for earlier readings;
no specialist has confirmed it.

## Checked here (own code, `replay/replay_ledger.py`, output `replay/replay_ledger.out`)

- Ledger: 6,788 rows over 16 pages: 6,639 cipher signs, 65 nulls, 27 nomenclator items, 9 clear, 2 deleted, 46 contested
  positions; 104 distinct cipher signs; 93 signs flagged uncertain. His counts of contested positions hold.
- His frozen key applied to his own ledger gives the value the edition prints for 6,546 of the 6,639 cipher signs and the same
  value with a doubt mark `[?x]` for the other 93; none differs and none is missing from the key. So ledger, key and printed
  reading are consistent with one another. That says nothing about whether the ledger matches the manuscript.
- The Italian reading text opens "Per sodisfare a' quesiti, che il S.r Erasso mi hà fatti da parte di S. M.ta dico che se si
  considera lo stato presente de le cose ...", sense from the first line, as Tomokiyo's trial reading of the opening
  ("se si considera lo stato presente de [le] cose") also gives.
- Not checked: the ledger against the images (PARES was not reachable from the review environment), the 626-of-1,264 and
  randomised-key figures (they need the vocabulary files his scripts download), the dating and the attribution to Gonzaga, his
  search for earlier readings (PARES, Spinola, Calendar of State Papers Spain, Cryptiana, Cyphersolver, DECODE).

## What stays open

The reading text is full, with its doubt marks, but no word has been counted as sure, probable or hole by the 19 Nov rule, so
the target is not classed as read. After that count the page can be written (entry 840 is the catalogue row; it would be
removed on read). The contributor's "first full reading" is his candidate wording, not adopted.

## Contributor's recount and a second pass (issue #1386, 7 Dec 2026, round 20; his figures, not re-run)

After our "recorded" comment Craig Vander Galien posted a sure-word count over the Italian edition's own word divisions (clear opening
and docket excluded; each word touching a contested sign, a supplied letter or an unparsed passage counted as a hole; some divisions
on p. 3 provisional): 2,537 cipher words, 2,331 sure, 64 probable, 52 restored, 90 unresolved, **91.88%**. A second pass over all 206
holes then promoted twenty words to sure (three contested signs, *Mirandola* p04 L06, *armassero* p07 L10 and *mura* p13 L17, were
confirmed by an independent blind re-reading of the PARES images "that agreed with the ink"; the rest by code values attested
elsewhere in the memorandum or in the 1548 Figueroa letter): 2,351 of 2,537, **92.67%**. A standalone comma had been counted as a
word, so the first figure is 2,330 of 2,536, still 91.88%. He states that even if every remaining contested sign were resolved the
share would be 94.32%, and that the rest sits in damaged passages or once-only codes; he leaves it read in part. Date and author, as
he words them: probably delivered 21 January 1552, attributed to Ferrante Gonzaga or his chancery, for Charles V (docket; Mahdia
taken 1550; the Parma-Mirandola war 1551-52; Eraso at Genoa on 19 January 1552; Charles V's letter of 11 January); the copy is
unsigned.

Here: recorded, not recomputed (his word divisions and ledger of holes are in his repository, not in this folder; the PARES images
are not reachable from the review environment). It is the first sure-word count this target has, so the "no count" line under *What
stays open* is superseded: by his count the memorandum is **read in part, 92.67% sure**, under 0.95, and the profile class stays "not
read" until the count is re-derived here from files we hold (decision for the maintainer: adopt his count as the measured share or
wait for a replay). The dating and the attribution to Gonzaga remain his candidates. Remaining gaps unchanged; add: a replay of the
word count from his `1552_italian.md` - blocker: not-attempted.

## Remaining gaps

- Word division and a sure/probable/hole count of the Italian reading text - blocker: no-key-material (word division is the editor's; the edition marks 93 uncertain signs and 46 contested positions but gives no sure-word share)
- Ledger compared with the images by a person - blocker: needs-physical-access (PARES; the reproduction is not allowed to be filed)
- Delivery date (21 January 1552 proposed) and author (Ferrante Gonzaga as candidate) - blocker: no-key-material

## Escalation

- [x] siblings: the Figueroa letter of 20 Aug 1548 (`targets/figueroa1534/cvg_1548/`) uses the same key with Spanish adaptations; the dated Imperial-cipher letters of figueroa1534 use K4.tsv, a different label vocabulary (23 labels shared with the frozen key, 19 with the same value).
- [x] clear pages: none in the unit (the entry records no clear copy).
- [x] known keys: the Imperial cipher key is the one applied.
- [ ] print: the edition's own prior-art search was not repeated here.
- [ ] retry: a count of sure words, then a held-out check on a page not used for the key.

## Credits

Craig Vander Galien (CraigVG), with AI tools: ledger, key adaptations, Italian reading text and English translation. Satoshi
Tomokiyo, Aloys Meister and Maria Jose Bertomeu Masia: the key and the identification of the cipher family (published).
