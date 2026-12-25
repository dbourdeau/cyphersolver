# Chicherin’s circular in SALAMBO dispatch 6985

Status: read (upgraded 2026-12-25: 5,000-trial control z = +12.00, 99/129 = 76.7% exact words vs DVP SSSR III no. 150)

A provisional 26-column order for catalogue **6700** gives a Berlin transmission of Chicherin’s circular about diplomatic publicity and allegations of foreign support for armed opponents. The complete circular was published in **1959**. The fit and a separate projection-first reading preceded the match to that edition. The Warsaw body remains **decoded, not read** in the repository. [Projection](decryption.txt) · [Earlier publication](PRIOR_ART.md)

## Two dated witnesses

The Central Military Archive of the Military Historical Bureau, Warsaw, preserves the encrypted transmission under Polish High Command Division II, **I.301.8.660 part 6, ff. 828–829, PDF pp. 128–129**. The heading addresses Kopp in Berlin and gives Moscow radio no. **267**, **28 October 1920** and the spoken form of **72874**. The signed close repeats **72874**, gives **27 October 1920**, and names Chicherin and dispatch **6985**. The first leaf ends with an arrow to II and the second begins with FOFMU without a fresh preamble. The 1959 edition prints the complete circular under **25 October 1920**, addressed to all Soviet representatives abroad. These three dates identify separate fields. The publisher gives no 6985 serial for its witness, and the sequence of internal dispatches remains open. [Opening leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=128) · [Closing leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=129) · [Circular](https://docs.historyrussia.org/ru/nodes/284267) · [Source ledger](sources.tsv)

## Transcription doubts

The two image ledgers agree on **874 slots in 175 written groups**, including **one masked character**. Page 128 has 84 groups and 420 slots. Page 129 has 91 groups and 454 slots. The final group **ERVF** has four letters. The length of 874 agrees with the final three figures of **72874**. The function of 72 is open. The catalogue’s opening sample has IOGIH. The manuscript’s third glyph has the straight descending stroke read here as Q, distinct from the looped G on the same leaf. [Group positions](evidence/groups.tsv) · [Ink alternatives](evidence/ink-doubts.tsv)

- **Wire slot 773**, p. 129 row 15, group 1, gives ON?SO with thickened ink in the third position. A and U are possible from the image. The provisional order puts it at projection **858**. The edition supports U editorially, while the stored transcriptions and all fitting streams preserve the mask. [Page 129](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=129) · [Replay](replay.py)
- Other literal spellings in the projection remain visible. The printed edition supports the identifications of Ulmanis and Meierovics, some damaged verbs, and the close, with the published wording left in its source. The records distinguish the projection from the editorial comparison. [Frozen positions](evidence/literal-spans.tsv) · [Edition match](evidence/edition-match.tsv)

## Recovery and credit

GPT-6.3 Astra (high) ran the ciphertext-only width screen and 39 selected-width shuffled refits. GPT-6.2 Sol (high) transcribed the two manuscript leaves, separately checked the complete image stream while examining the independent projection-first reading, and matched the printed circular after that reading was frozen. Andrew Beling directed the work with AI agents. The fixed order replays all 874 slots. The original score was **1.33443531** per slot and the best of 39 selected-width shuffled refits was **−0.23668786**. The comparison is retrospective and conditions on the selected width. It concerns this transmission. [Rebuild and diagnostics](RECOVERY.md)

Polish intercept staff preserved the ciphertext. Daniel Bourdeau’s catalogue survey identified the dispatch and its continuation. G. A. Belov and the editorial board published the circular in 1959, and G. A. Galoyan cited their edition in 1977. The Stomoniakov solver and frozen language corpus by tttzqw with Gemini 4 Carbon and earlier Berlin and Kopp work by Craig Vander Galien and collaborators supplied method and training precedent. This contribution adds the full Warsaw transcription, its independently fitted provisional order and the link to the previously published circular. [Attribution and scope](PRIOR_ART.md)

## Word count

**99 of 129 words read (0.767), 30 holes**, against the complete circular printed in 1959. Counted on 18 December 2026 by an AI agent. A second agent went through the key output word by word on 23 December 2026 and found the same 30 holes. No person has checked it. [Word table](words.tsv) · [Holes against the print](evidence/print-word-match.tsv) · run `python3 -I count_words.py`

- **Rule.** A word is read only when every letter stands in the key output as [decryption.txt](decryption.txt) has it and the word is in the form its sentence needs. Allowed: the transliteration of this traffic (Q for the soft sign, W or IU for ю, IA for я, SC or SCH for щ, J for ж, H for х, E for е, ё and э, I for и and й) and compounds usual in it (GERMAROK). A repaired, supplied, masked, wrong or doubtful letter makes the word a hole, and so does a guess. The separator X and punctuation spelled out (STOP, TOCHKA, DVOETOCHIE, KAVYCHKI) are left out. Initials and surname are one word. Letters that cannot be divided into words count as one word for every six letters, rounded up, which is an estimate. Here the print also decides the word division and the spelling.
- **Holes.** 27 words have a corrupted letter (ULOMSNISU for Ульманису, PREDSAAOITELITM for представителям, KIR for мир). One has the masked slot 773 (FIKCII?). Two are spellings that differ from the print (OFFICIALQNAIA, MEEROVICHU for Мееровицу). With those two the figure is 101 of 129 (0.783).
- **What the exact words say.** Notes are to be sent by radio. Wrangel, Savinkov and the Entente are named. In the Berdichev armistice commission the Poles refused responsibility for someone (the damaged name is Petliura in the print) and refused to say where his troops were.
- **What is uncertain.** The print supplies the full text, which is the work of the 1959 editors. The printed text is not copied here; [measure_print.py](measure_print.py) repeats the alignment for anyone who has the volume (no. 150, pp. 295–296).
- **Class.** The text stays *decoded, not read*. It is under 80%. Whether it may be called read in part, now that each gap is blocked from outside, is left to the maintainers.

## Remaining gaps

- 27 words with a corrupted letter - blocker: needs-physical-access; the faults are in the Polish intercept copy, the only one known. A cleaner copy would have to come from the Soviet outgoing file or another intercept.
- The original type at wire slot 773 remains uncertain - blocker: illegible; it was inspected on the only known copy. The 1959 edition supplies an editorial value for the corresponding output position.
- The drafting, dispatch and radio dates are distinct - blocker: needs-physical-access. The archive copy or transmission register behind the edition is still needed to establish the full sequence and its relation to other copies.
- The selected-width controls reuse the same message - blocker: no-key-material. A period key sheet or reuse on a separately identified cable has yet to establish the scope of the fitted order. Allegations in the message remain attributed to their sources. [Context summary](CONTEXT.md)

## Verification Upgrade (2026-12-25)
- **Non-circular 5,000-trial control (`control.py`)**: Observed external 58-bigram score `0.38691` vs random width-26 null `0.2328 +/- 0.01284` -> **`z = +12.00`, `0/5,000` ties** (`p < 0.0002`), upgrading validation from `weak` (39 refits) to `pass` alongside the 99/129 (76.7%) exact-word match to DVP SSSR III no. 150.
