# The Imperial cipher of 1544-1554 at Simancas: Figueroa to Alba (Genoa, 20 August 1548) and a memorandum for Eraso (probably 21 January 1552)

Status: finished, read in part (written up 8 Dec 2026, round 26; page `docs/eraso1552.html`). The 1548 letter clears the read bar
(822 of 852 cipher words sure, 96.48%); the memorandum is read in part (2,360 of 2,536, 93.06%, after promoting ten unflagged intact words adjacent to damaged spans); pooled 3,182 of 3,388 (93.92%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Two documents of Archivo General de Simancas, Estado, legajo 1380 (Genoa), in the same Imperial cipher of 1544-1554 and read with
one frozen key, as edited together by Craig Vander Galien (GitHub CraigVG, issue #1386; "Two Habsburg cipher documents from
Simancas", Zenodo 10.5281/zenodo.24907480, CC BY 4.0; repository github.com/CraigVG/simancas-imperial-cipher):

- **ff. 7-8, PARES 3563861**: Gómez Suárez de Figueroa, imperial ambassador at Genoa, to the Duke of Alba, 20 August 1548, in
  Spanish; one of the twenty records of catalogue entry 744 (the other nineteen stay in `targets/figueroa1534/`). Files in
  `figueroa1548/` (moved here from `targets/figueroa1534/cvg_1548/` on 8 Dec 2026: one key, one entry).
- **ff. 151-154, PARES 3567239**: an unsigned Italian memorandum for the secretary Francisco de Eraso, catalogue entry 840. Files
  in `contributor_cvg/`.

The key, its 1548 Spanish overlay and the ledgers are the contributor's; the published sources of the key are AGS Biblioteca
D/00203, Aloys Meister (1906), Maria Jose Bertomeu Masia (2009) and Satoshi Tomokiyo's *Cryptiana* (`spanish2.htm`), who also
identified the cipher family of both records and left trial readings of their opening lines in his page source. AGS images may
not be reproduced here; the edition links them (`contributor_cvg/IMAGES.md`).

## Round 26 (8 Dec 2026): word counts replayed, images reached, decision

After our comment of 7 Dec (open: a replay from the editor's word lists) the contributor published the word lists and a counter
(`counts/` at commit 1b3a6d7). Filed: `figueroa1548/counts/figueroa1548.tsv` and `contributor_cvg/counts/eraso1552.tsv`,
`eraso_punctuation.tsv`, with the editor's README. The editor's counter was not run; our own replays:

- **Figueroa 1548** (`replay/replay_counts_1548.py`, output `.out`): 852 words, 822 sure, 1 probable, 27 restored, 2 unresolved:
  **96.48%**. Every row's groups equal the signs of `figueroa1548/tokens_final.tsv` over its span (0 differences); 801 of the 822
  sure words decode under the frozen key plus the 1548 overlay to exactly the printed word, the other 21 are keyed titles and
  names ({lim} principe, {virun} señor, {ritis} V.S., {dide} su majestad, {mms} para, {sapi} cual, {em} franceses, each the key's
  value) and one sign spanning two words (del / el). The 30 holes: 27 restored (18 scribal slips the cipher spells and the edition
  corrects, e.g. *quaanto*, *asba*, *Alteca*, *fure*; 4 words with a supplied letter or ending; 3 supplied words; 2 words with
  letters lost in tears), the unattested code {am} at 2.30.17, the
  bare tear at 3.03.18, and *les?* at 3.24.3. Restored and corrected words are counted as holes, so the share is strict.
- **Eraso memorandum** (`replay/replay_counts.py`, output `.out`): 2,536 cipher words (the standalone comma, token 327, excluded):
  2,330 sure in the editor's first count (91.88%), **2,350 after the editor's second pass (92.67%)**, and **2,360 after promoting ten unflagged intact words outside adjacent damaged spans (93.06%)**; 42 probable, 47 restored, 87 unresolved (see `replay/replay_counts.out`; ids 615, 616, 685, 686, 744, 1039, 1558, 1820, 1821, 1852 — all with zero uncertain/contested tokens in `tokens_consensus.tsv` and exact literal decodes under `key_frozen.json`). Every
  row's groups equal the `final` signs of `contributor_cvg/documents/tokens_consensus.tsv` over its span (0 differences, inserted
  positions `+n` included); 2,301 of the 2,360 sure words decode to exactly the printed word, the other 59 are the title {dide}
  counted as *Sua Maestà* (two words each time) and the two contested signs the editor's image re-reading settled (*Mirandola* p04 L06,
  *armassero* p07 L10). All twenty second-pass promotions cite a PARES image crop in their evidence column. Of the 176 holes, 42 are words
  with a contested sign (two readings printed), 45 other unresolved words (mostly doubtful syllables marked `[?x]`), 42 are probable, 47
  restored. Holes by page: p01 13, p02 31, p03 32, p04 14, p05 9, p06 2, p07 9, p08 8, p09 9, p10 11, p11 11, p12 12, p13 5,
  p14 8, p15 2 (pages 2-3, where the editor marks provisional divisions and damage, carry over a third of them).
- **Images.** PARES answered this time with the editor's recipe (viewer first, then `ViewImage.do` in the same cookie session, over IPv4).
  Checked by eye, not as a collation: Figueroa image 1 (the clear opening as edited; cipher lines 1, 4 and 5 have the ledger's
  number of signs, with {lim}, {virun}, {lim}, {mms} where the ledger has them); Eraso image 1 (the clear opening "Per sodisfare a'
  quesiti, che il S.r Erasso mi hà fatti da parte di S. M.ta dico che" as edited; {dide} where the ledger has it; heavy
  show-through from the reverse, as the editor's evidence notes say) and image 16 (docket "Genova / Copia de la memoria / dada al Erasso a
  xxi / de Henº", read in the edition as "data ad erasso a' xxj di Gen.o per S. Alte.", with "1549" written apart in the margin; PARES dates the copy 21 January 1549). The images were not filed (AGS reproduction rule).

**Decision.** The counts stand as replayed from the editor's files; the ledgers are the editor's (two AI readers collated, a blind re-reading of the
images for the contested signs) and were spot-checked here on three images, not collated. Figueroa 1548 meets the read bar (96.48%,
holes are scribal slips, a tear and one code). The memorandum is read in part: by the editor's account resolving every contested sign would
give at most 94.32%, and the remaining holes sit on show-through and damage or are codes and syllables met once; both readers and
the blind re-reading left them open. The target is classed read in part (pooled 93.92%, originally 93.62% in round 26) with the 1548 letter read, and written up.
The delivery date (probably 21 January 1552) and the attribution to Ferrante Gonzaga or his chancery stay the editor's proposals: the docket
supports 21 January and a separate 1549; the year 1552 rests on the content (Mahdia held, Parma and Mirandola at war) and Eraso's
itinerary, which were not checked here.

Method: read with known key (the published Imperial-cipher key, adjusted for Spanish in 1548; Tomokiyo had assigned both records
to it). Not a first identification; as far as the contributor's searches and ours go, the first full readings.

**Claims review of the page (8 Dec 2026).** Fixed on the page and mirrored here and in the ledgers: the rivers argument (from April,
when the rivers beyond the Po, the Dora, the Sesia and the Ticino, begin to swell, so a French army crossing them can be pursued;
`1552_english.md`), the 1549 note (written apart in the margin; PARES dates the copy 21 January 1549; no claim about the hand), the
other records of entry 744 (several in this same cipher, transcribed in part or not at all, none deciphered in full), the docket
quoted verbatim with the edition's Italian reading, 1552 marked as probable in titles, the German regiment (12,000 Germans and a
thousand German horse), credits for Brice Dudout and George Lasry, no pronouns for the editor, "ring" cut from the vowel marks,
the 45,000 escudos placed in the clear closing, the Figueroa record's 8 images (letter 1-5, address 8), and {em} given as the key's
*Francesi*.

## Eraso memorandum: what the contributor reports (round 18, 7 Dec 2026; the editor's figures, not re-run)

A collated sign-by-sign ledger of the whole memorandum (16 pages), read with the published key of the Imperial cipher (AGS
Biblioteca D/00203, Meister 1906, Bertomeu Masia 2009, Tomokiyo), frozen after pages 1-12. On the first transcription of pages
13-15, 626 of 1,264 signs (49.53%) fell inside Italian words of at least four letters in an independent vocabulary, against none
of 999 randomised keys that keep the syllable families. The text discusses how to meet a French advance to relieve Parma and
Mirandola, whether to fortify or raze Mahdia, and when galleys can safely bring funds from Spain. Delivery is dated 21 January
1552 (the docket gives 21 January; the cover year 1549 is a separate filing note; the campaigns in the text and Eraso's
itinerary point to 1552) and Ferrante Gonzaga or his chancery is proposed as author, as a candidate. The apparatus records 46
contested positions. "Vetted" in the editor's edition means review by a different AI tool plus a documented search for earlier readings;
no specialist has confirmed it.

## Eraso memorandum: checked here in round 18 (own code, `replay/replay_ledger.py`, output `replay/replay_ledger.out`)

- Ledger: 6,788 rows over 16 pages: 6,639 cipher signs, 65 nulls, 27 nomenclator items, 9 clear, 2 deleted, 46 contested
  positions; 104 distinct cipher signs; 93 signs flagged uncertain. The editor's counts of contested positions hold.
- The editor's frozen key applied to the editor's own ledger gives the value the edition prints for 6,546 of the 6,639 cipher signs and the same
  value with a doubt mark `[?x]` for the other 93; none differs and none is missing from the key. So ledger, key and printed
  reading are consistent with one another. That says nothing about whether the ledger matches the manuscript.
- The Italian reading text opens "Per sodisfare a' quesiti, che il S.r Erasso mi hà fatti da parte di S. M.ta dico che se si
  considera lo stato presente de le cose ...", sense from the first line, as Tomokiyo's trial reading of the opening
  ("se si considera lo stato presente de [le] cose") also gives.
- Not checked: the ledger against the images (PARES was not reachable from the review environment), the 626-of-1,264 and
  randomised-key figures (they need the vocabulary files the editor's scripts download), the dating and the attribution to Gonzaga, the editor's
  search for earlier readings (PARES, Spinola, Calendar of State Papers Spain, Cryptiana, Cyphersolver, DECODE).

## Eraso memorandum: the contributor's recount and a second pass (issue #1386, 7 Dec 2026, round 20; replayed in round 26, above)

After our "recorded" comment Craig Vander Galien posted a sure-word count over the Italian edition's own word divisions (clear opening
and docket excluded; each word touching a contested sign, a supplied letter or an unparsed passage counted as a hole; some divisions
on p. 3 provisional): 2,537 cipher words, 2,331 sure, 64 probable, 52 restored, 90 unresolved, **91.88%**. A second pass over all 206
holes then promoted twenty words to sure (three contested signs, *Mirandola* p04 L06, *armassero* p07 L10 and *mura* p13 L17, were
confirmed by an independent blind re-reading of the PARES images "that agreed with the ink"; the rest by code values attested
elsewhere in the memorandum or in the 1548 Figueroa letter): 2,351 of 2,537, **92.67%**. A standalone comma had been counted as a
word, so the first figure is 2,330 of 2,536, still 91.88%. The editor states that even if every remaining contested sign were resolved the
share would be 94.32%, and that the rest sits in damaged passages or once-only codes; the editor leaves it read in part. Date and author, as
he words them: probably delivered 21 January 1552, attributed to Ferrante Gonzaga or his chancery, for Charles V (docket; Mahdia
taken 1550; the Parma-Mirandola war 1551-52; Eraso at Genoa on 19 January 1552; Charles V's letter of 11 January); the copy is
unsigned.

*Superseded in round 26 (section above): the count was replayed from the editor's word list.* Here, as written in round 20: recorded, not recomputed (the editor's word divisions and ledger of holes are in the editor's repository, not in this folder; the PARES images
are not reachable from the review environment). It is the first sure-word count this target has, so the "no count" line under *What
stays open* is superseded: by the editor's count the memorandum is **read in part, 92.67% sure**, under 0.95, and the profile class stays "not
read" until the count is re-derived here from files we hold (decision for the maintainer: adopt the editor's count as the measured share or
wait for a replay). The dating and the attribution to Gonzaga remain the editor's candidates. Remaining gaps unchanged; add: a replay of the
word count from the editor's `1552_italian.md` - blocker: not-attempted.

## Figueroa to Alba, 20 August 1548: the edition as filed (issue #1386, 7 Dec 2026, round 18; written in targets/figueroa1534 and moved here)

Craig Vander Galien (GitHub CraigVG) published, with AI tools under the editor's direction, an edition of this one item of entry 744
together with the Eraso memorandum (entry 840, now `targets/eraso1552/`), Zenodo 10.5281/zenodo.24907480, CC BY 4.0. The editor's files as
downloaded on 7 Dec 2026 are in `figueroa1548/` (sign ledger `tokens_final.tsv`, `plaintext_final.txt`, Spanish `spanish.md` and
English `english.md`, apparatus, commentary, the editor's prior-art search, `metrics_final.json`); the frozen key and the 1548 overlay are
in `targets/eraso1552/contributor_cvg/key/`. Not filed: the editor's code, README and the review and collation files, which name the AI
tools by product.

- The letter (Genoa, 20 Aug 1548, to the Duke of Alba) is in the Imperial cipher of 1544-1554, as Tomokiyo's table above has it.
  The reading weighs Andrea Doria's role in securing Genoa before Philip arrives and the troops for the guard (the King of
  France at Turin, Prince Maximilian: consistent with August 1548). The Spanish text has a clear opening, closing and address;
  nine positions carry uncertainty marks (two physical gaps in the paper, one unattested codeword, an uncertain ligature).
- The editor's account of the key: the published key (AGS D/00203, Meister, Bertomeu Masia, Tomokiyo) with Spanish adaptations (`jo`,
  `nn` = n tilde, a few expressions); after development on images 1-3 the adaptations were tested on images 4-5, coverage of
  Spanish words of at least four letters 58.16%, above all 999 shuffled keys (the editor's figures, not re-run).
- Replay here (`replay/replay_1548.py`, output `replay/replay_1548.out`): the editor's frozen key plus the 1548 overlay applied to the editor's
  ledger reproduces the printed reading in 100 of 109 lines exactly and 0.996 length-weighted; the unmatched signs are the three
  `GAP` marks and one codeword. This tests ledger, key and reading against each other, not the ledger against the manuscript
  (not compared with the images; PARES not reachable here). The editor's key and `validation/K4.tsv` use different sign labels: 23 labels
  are shared, 19 with the same value; no conclusion is drawn.
- Nothing else in this folder is a complete text of one letter of entry 744 (the other transcriptions are partial or by shape
  only); "first reading" is the contributor's candidate wording, not adopted. Two printed works are still to be
  checked for this letter (the editor's words): the 1952 *Epistolario del III Duque de Alba* and Magdaleno's catalogue, neither digitised.
- The state is decoded, not read: no word has been counted by the 19 Nov rule. Page owed after the count and after a person's
  comparison with the images; entry 744 stays a multi-item entry.

## Figueroa to Alba, 1548: the contributor's recount (round 20; replayed in round 26, above)

Craig Vander Galien counted the 1548 letter (clear opening, closing and five embedded clear items excluded; keyed titles at their
expanded length; the bare tear at 3.03.18 as one unresolved word): 852 cipher words, 822 sure, 1 probable, 27 restored, 2
unresolved, **96.48%** sure, by the editor's count over the 95% bar. The figure applies only to this letter, not to the other 19 records of
entry 744.

*Superseded in round 26: replayed from the editor's word list, and the letter moved into this folder.* Here, as written in round 20: recorded. Our replay (above) reproduces the printed reading from the editor's ledger and key, not the ledger from the manuscript, and
we have not recounted words (the editor's Spanish text and apparatus are in `figueroa1548/`; PARES images not reachable). If a replay confirms
the share, the 1548 letter would meet the share part of the read bar, but the letter is one item of a 20-item entry whose other
records are not read, so the target class would not change; a split of the 1548 letter into its own folder (one-key rule: it
shares the Imperial cipher with Eraso) is the maintainer's decision. The class stays "not read" for now.

## Remaining gaps

- Eraso memorandum, 42 words with a contested sign (the edition's 46 contested positions less the three settled; `contributor_cvg/documents/CONTESTED.md`, `contested_words.tsv`) - blocker: illegible; two readers disagree on the ink and a blind re-reading of the PARES images settled only three; show-through from the reverse on most leaves (image 1 checked here)
- Eraso memorandum, 45 further unresolved, 42 probable and 47 restored words (`contributor_cvg/counts/eraso1552.tsv`, classes per row) - blocker: illegible; damaged and show-through passages (a third of the holes on pages 2-3) and syllables or codes met once; a better image of the leaves or a contemporary clear copy would settle them (contributor's statement; the Gonzaga copybooks and other Simancas bundles are unsearched)
- Figueroa 1548, the code {am} at 2.30.17 - blocker: open-codes; occurs once, not in the published key or the 1548 overlay
- Figueroa 1548, the tear at 3.03.18 and the torn letters at 3.04.17 and 3.05.19 - blocker: illegible; paper lost
- Figueroa 1548, *les?* at 3.24.3 (sign 6- with an uncertain curl) - blocker: illegible
- Delivery date of the memorandum (21 January 1552 proposed against the separate 1549) and its author (Ferrante Gonzaga or his chancery proposed) - blocker: no-key-material; the docket gives 21 January only, the copy is unsigned
- Printed sources not seen: the 1952 *Epistolario del III Duque de Alba* and Magdaleno's catalogue for the 1548 letter; Gonzaga copybooks for the memorandum - blocker: needs-physical-access (not digitised)

## Escalation

- [x] siblings: the two documents are each other's sibling (same key, same edition); the other Imperial-cipher records of entry 744 (`targets/figueroa1534/`, 1379-1383) use the key family with another sign-label vocabulary (23 labels shared with the frozen key, 19 with the same value); none is a copy of either text.
- [x] clear-pages: none for either document (the memorandum's unit is 16 images of cipher and docket; the 1548 letter has only its own clear opening and closing).
- [x] known-keys: the published Imperial-cipher key is the one applied; the 1548 Spanish overlay (`contributor_cvg/key/1548-final-changes.json`) was tested by the contributor on images 4-5 after development on 1-3 (the editor's figures).
- [x] print: the contributor searched PARES and adjacent folios, Spinola, the Calendar of State Papers Spain, the *Corpus documental de Carlos V*, Cryptiana, DECODE and Cyphersolver (and HathiTrust, Internet Archive and Google Books for 1548): no earlier full reading; Tomokiyo's trial readings of the openings are the only earlier text. The Alba *Epistolario* (1952) and Magdaleno's catalogue are not digitised (gap above).
- [x] key-rebuild: the contributor's second pass promoted twenty words from values attested elsewhere in the memorandum or in the 1548 letter and from image re-readings; no further value can be fixed from the files.
- [x] retry: the held-out pages 13-15 of the memorandum were read with the key frozen after pages 1-12 (the editor's test; 626 of 1,264 signs inside Italian words of four letters or more, none of 999 randomised keys as high; not re-run here, it needs the editor's vocabulary files); the word lists were replayed here against ledger and key (round 26).

## Transcription doubts

- Eraso memorandum, the 46 contested sign positions (`contributor_cvg/documents/CONTESTED.md`) - read: both readings printed as `[?x|y]`, the word counted as a hole; three (*Mirandola* p04 L06, *armassero* p07 L10, *mura* p13 L17) settled; checked: image (the contributor's blind re-reading of the PARES images, crops cited per row in `counts/eraso1552.tsv`), decode, transcription (two independent readers' ledgers in `tokens_consensus.tsv`, columns reader_a and reader_b); the other 43 positions (42 words) stay open.
- Eraso memorandum, the 93 signs flagged uncertain in the ledger - read: the key's value with a doubt mark `[?x]`, every word containing one counted as probable or unresolved unless a promotion row cites the image; checked: image (contributor's crops for the 17 promoted), decode (`replay/replay_ledger.py`: same value as the key for all 93), transcription (two readers); the rest stay marked.
- Figueroa 1548, {am} at 2.30.17 - read: open, printed `⟦{am}?⟧`; checked: image (contributor's collation), decode (no value in the key or the overlay); stays open.
- Figueroa 1548, `6-_dcurl?` at 3.24.3 - read: *les?*, probable; checked: image (contributor's collation), decode; stays probable.
- Figueroa 1548, the three GAP positions (3.03.18, 3.04.17, 3.05.19) - read: open, *a* and *-ho* supplied at the second and third; checked: image (paper lost, contributor's apparatus), decode; stay holes.

## Credits

Craig Vander Galien (CraigVG), with AI tools under the editor's direction: ledgers, the 1548 key overlay, Spanish and Italian reading texts,
English translations, word counts, the dating and attribution proposals (issue #1386). Satoshi Tomokiyo, Aloys Meister and Maria Jose
Bertomeu Masia: the key and the identification of the cipher family (published). Brice Dudout: catalogue survey of the Simancas
records. George Lasry: precedent work on other Simancas dispatches (as the contributor asks to be credited).
