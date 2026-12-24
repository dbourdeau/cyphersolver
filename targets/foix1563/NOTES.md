# Catalogue 92 (part): Catherine de' Medici to Paul de Foix, 15 Jan 1563, BL Add MS 4136 ff. 148v-149 (DECODE R9241) — NOTES

Status: in progress

**24 Dec 2026: the letter's clear text is in print (La Ferrière 1885); the letter is 15 January 1564.** La Ferrière,
*Lettres de Catherine de Médicis* ii (archive.org `lettresdecatheri02cathuoft`), pp. 139-141, under "1563. — 15 janvier",
from a Record Office copy, prints "A Monsieur de Foix" in French: the news of Throckmorton, the
garden interview at the Bonshommes, the four hostages, "Escript de Paris le xv<sup>e</sup> jour de janvier 1563 (1564)".
The ciphered passages (1)-(4) are **not** in that text (`stevenson/`, M1: 0.00-0.11 of 30-letter windows, controls
up to 0.11; positive control 1.00). Our earlier search of La Ferrière ii looked for January 1563 and missed it.
Stevenson vii p. 16 no. 47 was now opened: it stands in the year 1564, and summarises this letter. By reading, one of its
sentences ("most anxious to take part in the negociations for peace") answers passage (1) ("... il a tousiours eu enuie
de se meler, ou pour le moins estre de la partie"); a blind word-stem count does not single it out from five control
entries (M2), and nothing in it reaches an open sign. **No new sign value; no new word read.** Separately, Larry Beck's
`beck-preliminary/CURRENT_STATUS.md` (4 Oct 2026) reports that David Potter, *The Correspondence of Paul de Foix*
(Camden Fifth Series 58, 2019), no. 65, is this letter with substantially reconstructed text of the ciphered passages
(Potter's edition not opened here). On that report the ciphered passages are **already known**, and no reading of them
here may be called new.

**1 Dec 2026, prior art found after our readings (Larry Beck, PR #27, 20 Nov 2026).** Stevenson, *Calendar of State Papers, Foreign Series, Elizabeth* vol. VII (1870), p. 16, no. 47 (archive.org `calendarofstatep07grea_0`)
identifies the intercepted copy and says "Passages in cipher, now first deciphered". By Larry Beck's report (the page
was not opened here: archive.org refused the connection), the entry summarises the deciphered passages in English
(Catherine's garden conversation with Throckmorton; the dispute over the four French hostages), with gaps, gives no
French text and no key, and does not name the decipherer. So an earlier decipherment existed in print, as a summary.
It was found after the readings of Oct 2026 and was not used for them. Credit for the find: Larry Beck. Our earlier
print search covered *CSP Foreign* vi, not vii. The comparison of the summary with passages (1)-(4) is open (Remaining
gaps). The calendar's placing of the letter in vol. VII might bear on its year (Old Style 15 Jan 1563 = 1564); not
checked, and the date here is unchanged.

**23 Oct 2026, re-read (REREAD_BRIEF, batch b19): still decoded, not read.** DECODE R9241 has only its two images (no
attachment, no decipherment). Combined re-reading `texts/R9241_reading.md` (with `_en.md`, log
`texts/R9241_reread_log.md`): Beck's transcription and key v13 plus the word signs of de Foix's 1565 cipher for the
numbers he left open (10 dict, 26 bien, 34 tant, 40 faict, 70 toute, 82 ceulx, 37 me/car), f = u twice; every trouble
spot checked on the photographs (signs as Beck has them). New: "aiant faict les [beaulx] [auancemens] de la [guere] et
ioue durant noz trouble le personnaige que vous scauez assez", "de langaige accompaignee de la dexterite de son esperit".
Passages (2)-(4) build sentences; (1) breaks twice mid-sentence. Clean-sentence share 0.361 on `_check_reading.py`,
0.609 counting explicit holes only: below the bar, kept as the partial reading (third `outcome.texts` entry).

**22 Oct 2026, reading audit** (George Lasry's test: can a reader build coherent sentences and translate them?):
R9241 is **decoded, not read** in both proposed decodes. Beck's French layer gives connected clauses in passages B and D
("son but seroit de nous faire entrer en quelque debourssement de deniers, dont nous n'avons nule intention") but
gaps or unresolved letter strings in most sentences of A and C; Nur's v5 rendering is fragments between ellipses.
Class read in part -> not read, method -> not solved (the de Foix 1565 key match kept as a part); 50.6% (letters in
corpus words) withdrawn as a reading figure.

Split 14 Oct 2026: R9238 (Coligny, a different cipher) moved to `../coligny1563/`; see below.

Session 2026-09-21. DECODE lists these as "... to unknown recipient, 2 Jan 1562 – 15 Jan 1563". They are two
different letters in Patrick Forbes's deciphering file (Add MS 4136, see `targets/smith1562/NOTES.md`). Forbes copied only
the ciphered passages, numbered, with the letter named in the margin.

## R9238: moved to coligny1563 (14 Oct 2026)

R9238 (ff. 142-143) is Coligny to Elizabeth, camp at Villefranche, 12 Jan 1563, in the graphic-sign cipher of the
Condé key R335, the same key as Coligny's letters of 2, 24 and 29 Jan 1563 (catalogue 93). Under the one-key rule
(George Lasry, 14 Oct 2026) it is now part of that entry, `../coligny1563/`, where this section's record of it was
moved; it is a different cipher from R9241's. This entry is R9241 only.

## R9241 (ff. 148v-149): Catherine de' Medici to Paul de Foix, 15 Jan 1563: attempted, open

- Margin: "La Reine-mere de France a Mr de Foix Ambass: en Angleterre. 15 Jan 1563". Passages (1)-(4), about 1.3 pp.
  Paul de Foix was the French ambassador in London. The English evidently intercepted the letter.
- Not in Forbes ii, and not in *CSP Foreign* vi (all 60 pages of the volume searched for Queen Mother or Catherine with de Foix; every de Foix
  mention), and not under January 1563 in La Ferrière i (1880). [Corrected 24 Dec 2026: La Ferrière ii pp. 139-141 prints the
  letter's clear text under 15 January 1564, without the ciphered passages; see the top of these notes.] A printed English summary of the deciphered
  passages exists: Stevenson, *Calendar of State Papers, Foreign Series, Elizabeth* vol. VII (1870), p. 16, no. 47 (archive.org `calendarofstatep07grea_0`), "Passages in cipher, now first deciphered" (found by Larry Beck, 20 Nov 2026; see the
  top of these notes). Larry Beck also reports, citing Potter's edition, a duplicate at TNA SP 70/67 ff. 82-84 (not seen here).
- Sign set: Latin letters, digits, ligatures (ch, so, t6, qs, sz, ff …), a few two-digit numbers (30, 84, 83, 93 …) and
  clear words, probably nulls: *pour*, *assez*, *car*, and one uncertain *quog*. First-pass transcription:
  `qm_tokens.txt`, 952 tokens and 71 types by `_check_profile.py --measure`, IoC 0.035; b 90, 3 71, m 55, d 44.
- Keys ruled out by sight and by spot test: Throckmorton's first cipher (R9260 p.2, which also uses Latin letters and
  digits as values), his second (R9260 p.3), his third (R9262 p.1, which has French null words) and Croft's (R9261 p.2).
- Statistics: 'b' is never adjacent to itself, and 'm' never recurs within three tokens.
- Solver: homophonic annealing (`anneal3.py`, add-0.01 joint quadgrams from `lang/corpora`) recovers a 940-token
  synthetic control with 64 homophones almost fully. On the letter it finds no language (about −9.8 per char, collapsing
  to "ereseue…") in French or English, with or without nulls. So either the transcription merges or splits too many
  signs, or the system is not a one-token-per-letter homophonic (polyphonic values, syllables). Italian, Spanish and
  Latin corpora give the same null result (r4_*.txt). A letter-pair unit is unlikely: token parity within each passage
  is flat. A syllabic variant (SYL=1: a token may stand for one letter or one of 30 common French bigrams) is
  also negative (r5_syl.txt).
- Tooling note: the shared `lang` dense model (`fr-1530-despatches`, `en-modern`, order 5, no spaces) scores "eeee…"
  at −0.26/char, so an annealer on it collapses to runs of one letter. `anneal.py` shows that failure; use a
  joint-count table as in `anneal3.py`.

## R9241: the key identified (4 Oct 2026, contributed by Feyseel Nur, PR #21)

Lawrence Beck's PR #18 (with ChatGPT, 3 Oct 2026, `beck-preliminary/`) proposed a partial decipherment from the images
first; the work below was done independently and complements it.

The sign set is Paul de Foix's own cipher, as reconstructed by S. Tomokiyo (cryptiana `henryiii.htm#Foix0`) from de
Foix's letters of 11 Oct 1565, BnF fr. 15971 ff. 21-22 (contemporary decipherment on f. 25r, marginal one on f. 26r;
Gallica ark btv1b105094409, view 2N+9 for f. Nr). Not on DECODE, hence missed by the known-key search above. Values
confirmed on the 1565 decipherments: 50 = que (the transcription's "so" = 50; "so f so" = quelque), 82 ceulx, 51 qui,
37 me/car, ny n/z, g s, f s/l/u (several signs two-valued); word signs also serve as syllables (83 30 = Le-c-est-re).

Evidence: the unfitted published key scores −1.517 against −1.759 ± 0.031 for 200 token-order shuffles (7.8 SD); an
independent Montaigne LM (OpenAI Codex, `r9241_foix1565key/codex_review/`) gives 10.7 SD (token shuffle) and 4.3 SD
(sign-identity shuffle). Coverage with a pre-specified measure (share of the 1,026 tokens in dictionary words of 4-14
letters; 200 shuffles): frozen key (independent of R9241) grade A 14.0% (shuffled 7.0%, max 10.2%), A+B 25.6% (12.7%,
max 17.1%); with values fitted on R9241 that recur in ≥2 passages 58.5% (20.7%); all fitted 69.6% (24.3%). No full
sentence is forced by the frozen key alone; phrases needing only recurring fitted values: "pour le moins estre de la
partie", "la negotiation prend quelque traict", "dexterité de son esperit", "quelque deboursement de deniers".
The two readings converge: Beck *Et en ceste uisitation passerent entre eulx quelques …* / here *Et en ceste
visitation p[..]erent d'entre eulx quelque[s] …*; Beck *que son but seroit de nous faire entrer en quelque debourssement
de deniers, dont nous n'avons nule intention* / here *… son but … faire, car entrer en quelque deboursement de deniers
… nulle intention*. Files: `r9241_foix1565key/` (graded reading.md, key_k0.json frozen, key_k1.json fitted layer,
v5_coverage.txt, v5_phrases.json, v5_rendering.txt, codex_review/).

## Proposed reading, Beck (PR #18)

Lawrence Beck, with ChatGPT, submitted a proposed partial decipherment of R9241 (`beck-preliminary/`, start with
`REPORT.md`). He made a new transcription (1,038 tokens, 96 sign types; 1,013 tokens carry a key value) and a 78-entry
key: letters, homophones, word signs (30 est, 31 pour, 50 que, 51 qui, 84 la ...) and 9 nulls. The decrypt
(`beck-preliminary/results/literal.txt`) is continuous period French over long stretches, e.g. passage (1) "... sortir
promptement la reconciliation necessaire entre ces deux royaumes" and passage (4) "... faire entrer en quelque
deboursement de deniers dont nous n'avons nulle intention".

Review, 7 Oct 2026 (`beck_control.py`, `lang` model fr-1600-letters, no spaces):

| measure | Beck key, real order | controls |
|---|---|---|
| LM per char | -2.02 | 500 value-shuffled keys -4.28 ± 0.39 (max -3.28), z = 5.8 |
| LM per char | -2.02 | key fitted (swap annealing over Beck's own 78 values) on token-shuffled ciphertext: -1.93 to -2.00 |
| letters in corpus words of 5+ letters | 50.6% | same fitted keys on shuffled ciphertext: 26.1%, 33.4%, 34.2%; Beck key on shuffled order: 4-7% |

- The per-char LM score alone does not separate the reading from overfitting: 78 free values (some whole words) can
  make shuffled ciphertext score as well, as word salad ("fairepourfaire..."). The long-word measure separates them
  (50.6% against at most 34%), and it underestimates the real text, whose 1563 spelling is not in the 1600 corpus.
- Independent confirmation: Feyseel's frozen key from de Foix's own 1565 cipher (PR #21, `r9241_foix1565key/key_k0.json`,
  from Tomokiyo's chart and BnF fr. 15971 ff. 21-26, not fitted on R9241) gives the same value as Beck for 19 of the 25
  sign names both use (a, b = e; 4, 7 = c; m = n; n, d = o; p = r; 30, 31, 32, 50, 51, 83, 84 ...), and 6 = ie/je agrees
  in effect. Differences: D, 3, 2, r, z (sign naming or homophony still to settle).
- Assessment: a real partial break, in de Foix's cipher, not overfitting. It is not at the read bar: 14 of the 78 key
  entries rest on a single occurrence, a dozen signs (RX, monograms, numbers 10, 20, 26, 34, 37, 40, 70, 82) are open,
  and no fraction of tokens read as sense has been measured against the images. Outcome left unchanged here.
  (21 Oct 2026: profile fraction_read corrected from 0.976, the share of tokens carrying a value, to 0.506, the
  long-word sense measure above; the read bar is still not reached.)
- Five-sign audit (Beck, PR #27, 8 Oct 2026; `beck-preliminary/FIVE_SIGN_AUDIT.md`): the D, 3, 2, r, z "conflicts" were partly a
  naming collision. Beck's private labels are not qm2's: his `D` is qm2 `th` and his `r` is qm2 `c`, and the 1565 key agrees on both
  (th = t, c = u). Real conflicts remain on plain `3` (Beck s, 1565 e/t; his descended form = qm2 `Z3` = s in both), `2` (l against i)
  and `z` (i against p; Beck cites the 6 June 1562 marginal decipherment, BnF fr. 6612 f. 54, for z = i, before the early-1564 key change).
  Checked here 9 Oct: pairing 31 equal-length rows of the two transcriptions gives D->th 10, r->c 13, z->z, 2->2, 3->3, THREE_CURL->3/Z3;
  `verify.py` passes with the regenerated manifest. No reading changes.
- Larry Beck's further evidence (PR #27, 18 and 20 Nov 2026, with ChatGPT; **his, not checked here**): (a) plain `3` = s in
  de Foix's letter of 6 June 1562, BnF fr. 6612 f. 54r (Gallica btv1b525069035, canvas f157), from two bounded alignments with
  the contemporary marginal decipherment, *scavoir* (first cipher row, units 20-26) and *majeste* (first row units 34-35, second
  row 1-5); he takes the January plain-3 family to be the same form, a probable graphic match needing palaeographic review, and
  not all 42 January `3` units as one sign. (b) Single *l* for the loop sign: in de Foix's letter of 27 July 1562 (same Gallica
  volume, f305) a similar loop occurs five times in four words written with *ll* in the contemporary decipherment, clearest in
  *ville*; in January the single *l* gives *reconciliation* at A17:25. Both support values already in use and add no January
  words (his replay unchanged: 1,038 observations, nine unassigned, 54 nulls). `2` = l against i stays open, as he says.
- Package: `scripts/verify.py` fails on a Windows checkout (core.autocrlf rewrites the hashed files; a
  `.gitattributes` with `-text` is added to the folder) and on `README.md`, which was edited after `manifest.json` was
  written. With LF files and README excluded it passes (17 files, 1,038 tokens replayed).

## Remaining gaps

- R9241 (passages 1-4), decoded, not read: the combined re-reading (texts/R9241_reading.md) breaks twice in passage (1) (A2 "prolizgnaulx", A14-A16 "uoulrigniuir ... desineramoii") and leaves B3 "cresin", D7 "r[N]ert" and the closing name unread - blocker: no-key-material; the signs are legible and as transcribed, but their values in this letter are given neither by the 1565 chart (Tomokiyo, BnF fr. 15971) nor by any decipherment of a de Foix letter of 1563 (he changed his key in early 1564)

- Potter 2019 no. 65 (reported by Larry Beck) not opened or compared with passages (1)-(4), and TNA SP 70/67 ff. 82-84 not seen - blocker: not-online; the edition is in copyright and the TNA leaves are not imaged here

## Escalation

- [x] siblings: R9237/R9239/R9240 (catalogue 93) viewed in part; they are Coligny letters in a different sign set, no Queen Mother material
- [x] clear-pages: no clear or deciphered page for the Queen Mother letter among the R9238/R9241 images
- [x] known-keys (4 Oct 2026): Tomokiyo's de Foix key (BnF fr. 15971, 1565) fits R9241, see above. Earlier: Throckmorton first/second/third ciphers and Croft's (R9260-R9262) compared; then every DECODE key record dated 1550-1580 with French plaintext: R335 (Condé 1562, fits R9238 not R9241), R355, R331, R3818, R3820 (Fontenay 1583); none fits R9241
- [ ] print: La Ferrière ii pp. 139-141 (clear text only) and CSP Foreign vii no. 47 (summary) compared, 24 Dec 2026, `stevenson/`; Potter 2019 no. 65 not opened
- [x] key-rebuild: no crib or sibling key exists; ciphertext-only swap annealing (one letter per sign, with nulls, pairs, syllables; 5 languages) on both transcriptions, all negative
- [x] retry (23 Oct 2026, b19): Beck's key + 1565 word signs, trouble spots checked on the photographs, partial reading texts/R9241_reading.md (0.361 / 0.609)
- [x] retry: sign-by-sign re-transcription of both pages (qm2_f148.txt, qm2_f149.txt, merged qm2_tokens.txt: 1007 tokens, 92 types, IoC 0.031); anneal3.py French, English and French-with-nulls on it: no language (r6_*.txt)

## Next steps

1. TNA SP 70/49-50 (Jan 1563): look for the intercepted original, or an English decipherment of the Queen Mother's
   letter to de Foix.
2. French side: de Foix's embassy correspondence (BnF fr. 15875-15970 range, Bibl. nat. 500 Colbert) for the clear
   letter of 15 Jan 1563 (a minute in the secretaries' registers, e.g. L'Aubespine's), or the Catherine-de Foix cipher.
3. Re-transcribe f.148v-149 with a sign table and image crops per sign, then retry with polyphony allowed.

## DECODE corrections

R9238: queued under `coligny1563` since 14 Oct 2026. R9241: f.148 top is the end of a Coligny letter (passages 15-24); the rest is Catherine de'
Medici to Paul de Foix, 15 Jan 1563, French, not deciphered.
