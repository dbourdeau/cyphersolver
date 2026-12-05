# Frederick II of Prussia to Queen Lovisa Ulrika, 1764-1765: his personal French nomenclator in K 259, and a misfiled letter on 00059R-00060R (Riksarkivet A0073297)

Status: in progress

Stockholm, Riksarkivet, Kungliga arkiv, Drottning Lovisa Ulrikas utgångna skrivelser, SE/RA/710003/02/008/b/K 259 (image
series A0073297, 223 images; manifest `https://lbiiif.riksarkivet.se/arkis!A0073297/manifest`), images 00051-00071. Same volume
as `duben1764` (C. W. von Düben's *Chiffre n° 1* and *n° 2*, images 107-124), but a different cipher: King Frederick II's
own hand ("Federic") to his sister the Queen of Sweden. Catalogue 450 lists the volume; `duben1764` NOTES (line 140) already
cite Frederick's letter of 3 March 1765 as printed in the Politische Correspondenz. No images are published here.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1313, 5 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24869535, CC BY 4.0): key tables, a four-reader corpus, a decode of the misfiled leaf, the locked plan and
figures. Files as downloaded on 5 Dec 2026 are in `contributor_kvant/` (his solver script was not run). He also reports an
independent reconstruction of Düben's two ciphers (Zenodo 10.5281/zenodo.24869522, not downloaded here; see Remaining gaps).

## The letters (his names)

| his name | images | what | in the volume |
|---|---|---|---|
| F1 | 00052R-00053L | Berlin 26 Jan 1765 | cipher, with its contemporary French clear text on 00051R-00052L |
| F2 | 00058R-00059L | Potsdam 3 March 1765 | the contemporary clear text only; its cipher is not at 00059R-00060R (see U1) |
| F3 | 00067R, 00068L, 00069R | Potsdam 25 Apr 1765 | cipher, with its contemporary clear text on 00066R, 00067L, 00070L |
| S1 | 00068R | Count von Solms's dispatch from St Petersburg, 16 Apr 1765 | misfiled inside F3, matches 00071R |
| **U1** | **00059R-00060R** | **a letter signed Federic, 754 numbers, pencilled "1768?"** | **no clear text anywhere in K 259** |

## The system (his table)

405 codes in the full table. 1-99 mostly nulls (40 of 54 codes below 100 empty; the second scribe of U1 uses 2.4% nulls, the
first 18-21%); 100-722 a French syllable and word nomenclator, alphabetical (93.35% of ordered pairs for frequency 3 or more),
with adjacent homophones for single letters (255/257 = e, 469/470/471 = n, 608/614 = s/se, 629/637 = t); about 2.65 letters a
code.

## Checked here (own code, `replay/replay_u1.py`, output `replay_u1.out`)

- The F3-only table on F1 (640 numbers, 66.7% with a value) against the clear text of the volume: character-sequence ratio
  **0.7145** (his figure 0.7202); the full table, in-sample: 0.8964. His held-out claim for F1 is reproduced to two decimals.
  His own null mean for this test is 0.151 (max 0.186).
- The full table on U1 (754 numbers, 73.2% with a value) reads French (`... je comprends ... les raisons que vous pouvez avoir
  de ne point marier votre fils ... votre plus grande ennemie ... je vous avoue que pour ce qui me regarde ... votre
  établissement ...`); against the clear text of the 3 March letter it gives **0.1728**, at the noise level: U1 is not the cipher
  of that letter, as he says.
- His reading of U1, filed as `avkodning_U1_00059R_60R.txt` with unread codes in brackets, is the full table's output; it is
  not cut into words and nothing is counted. His French and English renderings in the issue reduce to: Frederick understands
  why the Queen will not marry her son (Gustav) to a princess of a nation that is Sweden's greatest enemy; he did not find
  her own establishment as advantageous as he wished; he fears the same for his niece, 13 years old, whose guardian he is (the issue names
  Wilhelmina), and speaks of negotiations in Holland; and of a niece of Schwedt, beautiful and well brought up, and his sister Sophie. That sense is plausible from the stream; the names and the 13 years are in the issue's
  excerpts and in brackets in the stream, not counted here.
- His dating argument (Wilhelmina of Prussia, b. 7 Aug 1751, 13 in late 1764 to Aug 1765; Philippine of Brandenburg-Schwedt,
  b. 10 Oct 1745) is consistent with late 1764 or the first half of 1765 for U1. It argues against the later pencilled 1768.
  Not tested by us against a printed edition.
- The misfiling of 00068R and the placement of U1 are claims about the leaves; the images were not opened here.

## Prior art

Not settled. The volume gives contemporary clear texts for F1, F2 and F3, so those letters are read already; U1 and S1 have
none in the volume. Frederick's letters to Lovisa Ulrika are printed in the Politische Correspondenz Friedrichs des Grossen
(vols 24-25 for 1764-65): a late 1764 letter on Prince Gustav's marriage may be printed there from the Prussian draft. Not
searched here; until it is, U1 is "no decipherment in the volume", not "unpublished".

## Remaining gaps

- U1 is a decode stream with 26% of numbers unvalued, not cut into words and not counted - blocker: no-key-material (needs a reader's word division and a sure/probable count; the table is partial)
- Whether U1's content is printed in the Politische Correspondenz (priority and a clear text to test against) - blocker: needs-physical-access
- S1 (the Solms dispatch on 00068R, 542 numbers): his decode is not filed here; the table reaches SM 0.72 on it (his figure, not re-run) - blocker: not-attempted
- Düben's two ciphers: his independent reconstruction (Zenodo 10.5281/zenodo.24869522) not downloaded or compared with Dudout's keys in `duben1764` - blocker: not-attempted
- Placement of the two misfiled leaves, and the images of K 259 not opened here - blocker: needs-physical-access

## Escalation

- [x] siblings: `duben1764`, same volume, different cipher family; no key shared.
- [x] clear pages: the volume's clear copies of F1, F2 and F3 are the plaintext of the table; replayed on F1.
- [ ] known keys: the key tables bound in K 259 (images 00161-00168, 00218-00220) were kept unopened by the contributor; they might hold this cipher's key and are the first thing to open.
- [ ] print: Politische Correspondenz, 1764-65, for U1.
- [ ] retry: S1 and U1 cut into words and counted once the key tables of K 259 are compared.

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of nine images, the 405-code table, the held-out tests, the decode of
U1 and the finding that 00059R-00060R is not the 3 March letter. The contemporary clear copies in the volume are the plaintext
the table is built on.
