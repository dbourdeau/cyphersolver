# ostermann1737: A. I. Ostermann in the Empress's name to I. P. Kalushkin, Russian resident in Persia, 17 April 1737 (O.S.), GAAO Astrakhan f. 394 op. 1 dop. d. 11 l. 21 (catalogue 1247)

Status: written up (3 Dec 2026; page `docs/ostermann1737.html`; the class is **read** since the maintainer review of 3 Dec 2026). Contributed by pull request: the key was recovered from cipher lines 1-16 alone, frozen, and used for one decode of all 20 cipher lines (strict judge 760 of 770 letters, 98.7%; held-out lines 17-20 147 of 148, 99.3%). By the README read bar, counted in words, **148 of 152 words read as sense (0.974)** on the declared second pass of 4 Dec 2026 (PR #1221, archive PNG), accepted as the figure of record at review on 3 Dec 2026 (see "Maintainer review of the second pass" at the end); before it 144 of 152 (0.947) from 1 Dec 2026, and 140 of 152 (0.921) before four о-for-е slips were corrected as transcription errors on Daniel Bourdeau's decision (issue #1061). The page, the ledgers and the catalogue removal were done on 3 Dec 2026 (24 Nov 2026: the DECODE queue entry, a held skip, and the catalogue 1247 edit).

Contributed by Malcolm McBratney (Brisbane), working with Claude (Anthropic): Claude Fable 5.2 the solver session, Claude Opus 5.5 the strict judge and the assembly of this folder.

Provenance tags: [measured] = counted or hashed from the files in this folder; [derived] = worked out from them; [sourced] = from a named source; [stated] = given by the contributor's working session, not checked here; [unverified] = a reading of the text not checked by anyone else.

## The source

GKUAO GAAO (State Archive of Astrakhan Oblast), f. 394, op. 1 dop., d. 11, l. 21. The Commons file page describes it as "Рескрипт вице-канцлера ... Остермана русскому резиденту в Персии И. П. Калушкину, 17 апреля 1737 г." and gives the Astrakhan archive's virtual exhibition as its source [sourced: Commons file page, PRIOR_ART.md 4]. The catalogue dates it 28 April 1737 N.S. [sourced: catalogue.json 1247]. The rescript speaks in the Empress's voice ("по указу нашему", "нашего вице канцлера") [derived: the decode].

One leaf: a clear opening, then 20 lines of cipher (the clear words "Въ цѣлости" stand before the cipher in line 1). Line 20 breaks off in mid-sentence ("тебе всячески"); the text goes on on a leaf that was not imaged [derived: DECODE.txt].

Image: **none is committed.** Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Шифрованное_письмо_вице-канцлера_Остермана_резиденту_в_Персии_Калушкину,_1737.jpg (714x1021). The original file returned HTTP 429 four times and the 500px thumb 429; the working image is the rendering from `https://commons.wikimedia.org/w/thumb.php?f=<file>&w=713`, 713x1020, md5 992c3531700364eeca36943e86b9d1a1, a re-encoded thumbnail one pixel short of the original. The archive's own PNG (archive.astrobl.ru/.../f-394-op-1-dop-d-11-l-21.png) and exhibition page were unreachable (proxy tunnel closed) (`FETCH_LOG.txt`) [measured]. Licence: the Commons page tags the file PD-Art (PD-old-100-expired), public domain [sourced: the saved copy of the file page in the working folder, 24 Nov 2026; not re-checked].

Length [measured]: `python docs/_check_profile.py --measure transcription_l21.txt --drop-first` gives 896 whitespace tokens = 787 sign tokens + 101 group gaps (`|`) + 1 illegible sign `[...]` + 7 tokens of clear text and marks in braces. Of the 787 signs, 17 are the divider S26 (12) and the flourish S33 (5), leaving 770 letter signs (`shuffle_out.txt`, `judge/judge.tsv`). 33 sign labels (`SIGNS.md`).

## The system (`KEY.tsv`)

One-to-one substitution of 31 signs for Russian letters. The signs are Cyrillic letters, digits and marks given other values [measured: KEY.tsv]:

| sign (mnemonic) | value | sign | value | sign | value | sign | value |
|---|---|---|---|---|---|---|---|
| S01 (В) | к | S09 (8) | и | S17 (а) | л | S25 (є) | х |
| S02 (б) | п | S10 (4) | д | S18 (п) | в | S27 (ψ) | я |
| S03 (ш) | о | S11 (2) | с | S19 (n) | у | S28 (У) | **от** (ligature ѿ) |
| S04 (two minims) | е | S12 (ӡ) | б | S20 (р) | г | S29 (o) | ф |
| S05 (ц) | р | S13 (5) | з | S21 (Ф) | ы | S30 (x) | ь |
| S06 (w) | н | S14 (9) | ч | S22 (ϑ) | ю | S31 (X) | ж |
| S07 (+) | а | S15 (ч-like tick) | м | S23 (Д) | ш | S32 (Л) | щ |
| S08 (ꙋ) | т | S16 (т) | ъ | S24 (Г) | ц | | |

- S26 (a long slanted stroke) is a divider and S33 (a line-end flourish) a stop or filler; neither is a letter (assumed before solving, decoded as / and //).
- The key does not tell ѣ from е or і from и (the solver's model folded them) [stated: SOLVE_LOG.md].
- Weak values: S29 ф and S32 щ have one training use each; S28 has two uses and was set by hand (below).
- No order was seen in the table (В = к, ш = о, 8 = и ...) [derived].

## Method

The pipeline is the contributor's (prior art first, frozen transcription and key, one decode, a separate strict judge, a shuffle control). Times are UTC on 24 Nov 2026 from the sandbox clock.

1. **Prior art** before transcription: `PRIOR_ART.md`. No key, decipherment, gloss or printed reading of this leaf found. See "Prior art" below.
2. **Transcription** from 5x crops of each line of the thumbnail, by one Claude Fable 5.2 session, one pass, blind to any key (none exists): signs by shape, gaps between groups, 7 doubtful signs marked `?`, one blot `[...]` (`TRANSCRIPTION.tsv`, conventions and doubtful pairs in `SIGNS.md`). Frozen with the split at 10:46 (`FREEZE_TX.txt`: sha256 of `TRANSCRIPTION.tsv` 34096000... and `SIGNS.md` 9fc9e0d6..., both matching the files here) [measured].
3. **Held-out design.** Training = lines 1-16 (622 letters); held-out = lines 17-20 (148 letters, 19.2% of 770). There is one leaf, so the held-out block is the last four lines of the same leaf. **Blindness:** the held-out lines were seen as images during transcription (unavoidable on one leaf), but no decode of them existed before the key was frozen [stated: SOLVE_LOG.md].
4. **Key from lines 1-16 only** (`SOLVE_LOG.md`, `scripts/`):
   - Statistics on 637 training signs: IC 0.0552, top sign S03 14.4%: one-to-one substitution on Russian.
   - Simulated annealing (`scripts/solve.py`) with an own Russian 5-gram character model with spaces (`scripts/rulm.py`), 30,000 steps, 8 seeds: 8 of 8 gave the same key (corpus at 143 pages); 6 of 6 again with the corpus complete at 160 pages; the same key with a 4-gram model without spaces (4 seeds).
   - **Language model:** `lang/` has no Russian model. The solver built one from 160 ru.wikisource pages of 1700-1749 documents in pre-reform spelling (mostly the Полное собрание законов), about 0.6 M characters, normalised to 31 letters (й, і to и; э, ё to е; ѳ to ф). Page list and hashes in `lmsrc/FETCH_LOG_lm.txt`, hash of the concatenated corpus in `lmsrc/CORPUS_SHA256.txt`. The genre is decrees, not diplomatic rescripts. The pages themselves are not committed.
   - **The one hand edit (disclosed):** S28 occurs twice, both in training lines. The solver gave it ѣ; it was set by hand to the ligature ѿ = "от" from the two training contexts "онъ _ себя" (line 8) and "_править" (line 14) (`SOLVE_LOG.md` 5, note in `KEY.tsv`). Nothing else in the key was set by hand.
5. **Key frozen** at 10:55 (`FREEZE_KEY.txt`: `KEY.tsv` sha256 6895d478..., matching the file here) [measured]; then **one decode** of all 20 lines (`decode_once.py` -> `DECODE.txt`, sha256 cf6cfcb5... as recorded in `FREEZE_KEY.txt`). No emendations: the first pass is the figure of record.
6. **Separate strict judge** (Claude Opus 5.5): saw only `judge/BRIEF.txt` and `judge/decode.txt`; scored every decoded letter S (sense), E (one-letter slip in a readable word) or N (no sense), the ligature as one letter (`judge/judge.tsv`). `judge/count.py` re-adds it [measured, re-run here; the script reads `/tmp/judge_ost/judge.tsv`, a copy identical to `judge/judge.tsv`].
7. **Shuffle control** (`shuffle.py`, `shuffle_out.txt`): 5,000 shuffled keys per seed (letter values permuted among the letter signs), same model, score of the whole rendering.
8. **Time-stamps** (`stamps/`): a sha256 manifest of the working folder (234 files) at 11:01:34, stamped by RFC 3161 at Sectigo and FreeTSA (both 11:01:35 GMT); OpenTimestamps failed (`stamps/STAMP_LOG.txt`).

The scripts keep the working folder's paths (`/home/claude/keyless/ostermann1737/`) and do not run from this folder as they stand. The corpus pages, the line crops and the image are not committed.

### The solver's report

The solver session's own report was not saved to disk, and no `REPORT.md` is included. This section and the Method above were written from the files by the assembling session.

## Figures (first pass of record)

Strict judge, letters (`judge/judge.tsv`, re-added by `judge/count.py`) [measured]:

| line | split | S | E | N | letters | S share |
|---|---|---|---|---|---|---|
| 1 | training | 29 | 0 | 0 | 29 | 100.0% |
| 2 | training | 41 | 1 | 0 | 42 | 97.6% |
| 3 | training | 40 | 1 | 0 | 41 | 97.6% |
| 4 | training | 41 | 0 | 0 | 41 | 100.0% |
| 5 | training | 36 | 1 | 0 | 37 | 97.3% |
| 6 | training | 38 | 2 | 0 | 40 | 95.0% |
| 7 | training | 37 | 1 | 0 | 38 | 97.4% |
| 8 | training | 41 | 0 | 0 | 41 | 100.0% |
| 9 | training | 39 | 0 | 0 | 39 | 100.0% |
| 10 | training | 37 | 0 | 0 | 37 | 100.0% |
| 11 | training | 42 | 0 | 0 | 42 | 100.0% |
| 12 | training | 37 | 0 | 0 | 37 | 100.0% |
| 13 | training | 33 | 2 | 0 | 35 | 94.3% |
| 14 | training | 41 | 0 | 0 | 41 | 100.0% |
| 15 | training | 41 | 1 | 0 | 42 | 97.6% |
| 16 | training | 40 | 0 | 0 | 40 | 100.0% |
| 17 | held-out | 36 | 1 | 0 | 37 | 97.3% |
| 18 | held-out | 36 | 0 | 0 | 36 | 100.0% |
| 19 | held-out | 35 | 0 | 0 | 35 | 100.0% |
| 20 | held-out | 40 | 0 | 0 | 40 | 100.0% |
| lines 1-16 | training | 613 | 9 | 0 | 622 | 613/622 = 98.6% |
| lines 17-20 | held-out | 147 | 1 | 0 | 148 | 147/148 = 99.3% |
| all | | 760 | 10 | 0 | 770 | 760/770 = 98.7% |

Sums: training 29+42+41+41+37+40+38+41+39+37+42+37+35+41+42+40 = 622; held-out 37+36+35+40 = 148; 622+148 = 770 [measured].

The judge's 10 E (one-letter slips), none emended:

- о for е, 6 times: подтворждаютца (l.2), спорсицкимъ (l.3), случао (l.6), имоешъ (l.6), порсицкои (l.7), имоешъ (l.13). S03 (three minims) = о and S04 (two minims) = е are a doubtful pair at this resolution (`SIGNS.md`), so these may be misreadings here or a confusion of two key cells by the clerk.
- хъъ (l.5, extra ъ; которыхъ), сосланось (l.13, н for л), разведыъа (l.15, ъ for в), изконстянтино (l.17, я for а).

The judge scored "писа" (l.8) and "происходи[...]ъ" (l.16) as sense; the reading counts both as holes (below).

Read share by words, the README read bar (`reading.md`) [measured with `research/reading_audit/v10_relabel.measure_text`]: 152 words; holes are the 9 one-letter slip words, marked `(?)` (the 10 judged slips less хъъ, which joins которы into one word), and 3 words with a letter not in the cipher (писа[л], разведыъа[ть], происходи[т]ъ). **Read share 140/152 = 0.921** (24 Nov 2026); 149/152 = 0.980 if the slips were counted as read. **Since 1 Dec 2026: 144/152 = 0.947** (four о-for-е slips corrected as transcription errors; see the section on the blind shape check), still under the 95% bar. The slip rule of README Conventions applies only to a surviving period key, and this key is rebuilt, so the slips are holes. The text builds coherent sentences throughout, so it is **read in part**. Word division in `reading.md` is today's (prepositions split off, line-end breaks joined); the count on the clerk's own gaps was not made.

Shuffle control (`shuffle_out.txt`) [measured]:

| split | letters | real key (per sign) | shuffles mean (sd), seed 20261112 | best shuffle | z | shuffles at or above real |
|---|---|---|---|---|---|---|
| whole text, lines 1-20 | 770 | -2237.6 (-2.906) | -6988.1 (286.0) | -5991.3 | 16.6 | 0 / 5,000 |
| held-out lines 17-20 | 148 | -486.5 (-3.287) | -1344.7 (63.7) | -1086.7 | 13.5 | 0 / 5,000 |
| training lines 1-16 | 622 | -1750.3 (-2.814) | -5637.6 (230.4) | -4857.2 | 16.9 | 0 / 5,000 |

Seed 7 gives z 16.9, 13.8 and 17.2, 0 / 5,000 each.

Repository validation: **not run.** `python docs/_validate.py ostermann1737` stops with "no model: add "# model: <id>" to the pairs file": `lang/` has no Russian model (24 Nov 2026). `validation.tsv` (787 sign tokens with their `KEY.tsv` values, S26 and S33 as nulls, the blot unread) is ready for a run once one is added. `profile.json` records verification as none for this reason.

## Reading and translation

`reading.md` gives the 20 lines as Russian sentences in the decode's spelling, holes marked; `translation.md` gives the English. Both were made by Claude Opus 5.5 for the contributor and are **unchecked** by a person or a reader of Russian [unverified].

Russian (reading.md, abridged marks):

> на которые тебе в резолюцию ничего иного не находитца, толко подтворждаютца(?) прежние указы. А что после того здесь с порсицкимъ(?) посломъ происходило в конференцияхъ, о техъ прилагаютца при семъ протоколы ... Но понеже порсицкои(?) посолъ не однократно домогался у нашего вице канцлера, чтобъ онъ от себя к шаху писа[л] ... Ты имоешъ(?) оное писмо пристоинымъ образомъ к шаху отправить, а в протчемъ бденно смотреть и прилежно разведыъа[ть], что между шаха и турокъ происходи[т]ъ, и какъ и с чемъ возвратился из констянтинополя(?) посолъ его абдулъ бакы ханъ ... На обращения же того турецкого посла тебе всячески

English [unverified: the contributor's translation]: "... to which nothing further is found [to give] you by way of resolution; only the former decrees are confirmed. And as to what has since passed here with the Persian ambassador in the conferences, the protocols are enclosed herewith, by which you are to act in case of need. But since the Persian ambassador more than once pressed our vice-chancellor to write to the Shah himself, and although no need for it was seen, nevertheless, to please the ambassador, the vice-chancellor did so by our order; a copy is sent to you herewith, where you will see that in everything reference is made to him, the ambassador, and to you. You are to send that letter to the Shah in a fitting manner, and for the rest to watch vigilantly and diligently find out what is going on between the Shah and the Turks, and how and with what his ambassador Abdul Baki Khan has returned from Constantinople, with whom, as is known here, the Turkish ambassador too has gone to the Shah. And as to the dealings of that Turkish ambassador, you [are] in every way ..."

The names and the historical setting (Nadir's embassy to Constantinople, the Turkish envoy) were not checked against any source.

## Prior art

`PRIOR_ART.md` (copied unchanged). Searched 24 Nov 2026, before transcription: Cyphersolver issues and PRs (`issues_index.tsv`, `issues_bodies.tsv`: ostermann, kalushkin, astrakhan, остерман, калушкин, 0 lines each; 1247 also 0 lines, checked again for this PR), the repository (only the sweep and vetting records of this lead), DECODE public (gate record: Ostermann 0, Kalushkin 0, Astrakhan 0; not re-run), the Commons file page (no transcription or decipherment), web searches in Russian and English, and after the decode two plaintext phrases (no hit). **No earlier key or reading was found.**

Flag: the SPbII RAN finding aid for f. 178 op. 3 (Astrakhan prikaznaya palata) lists 1739 rescripts to Kalushkin as "Шифр и дешифрант" and "Частично зашифрован, и дешифрант" (units 178-3-6, -7, -10): other documents, two years later, unpublished, with no key listed; whether they use the same alphabet is unknown [sourced through a fetch summary, unverified at page level].

Not checked: the Astrakhan archive's virtual exhibition page and caption (unreachable; Prizmic's paper of 14 Nov 2026 quotes it as describing d. 11 as a cipher letter "с расшифровкой", with its decipherment, so a contemporary decipherment is reported in the file but has not been seen); Soboleva, Тайнопись в истории России / История шифровального дела в России, at page level; AVPRI f. 77 "Сношения России с Персией" (the Collegium's clear draft of this rescript should be there); HathiTrust and Google Books full text. For the prior-art sheet: "бденно смотрѣть и прилѣжно развѣдывать", "Абдулъ Бакы ханъ", "Калушкину" 1737.

## Catalogue corrections for 1247 (not edited here)

- Extent: **20 cipher lines, not "about 17"** (vetting.seen.extent and .cipher). Count: 787 sign tokens (33 labels), of which 770 letter signs and 17 dividers and flourishes, giving 770 decoded letters; one illegible sign.
- The text runs on past l. 21 ("тебе всячески ..."): the next leaf of d. 11 holds the rest.
- Status: key recovered from the ciphertext alone, read in part, in `targets/ostermann1737/`.

Edited by the maintainers at the integration, 24 Nov 2026: catalogue 1247 now gives 20 cipher lines and 770 letter signs, the known and open pieces and a link to this folder. The entry stays in the catalogue until the write-up.

## Check by the project (PR #935, 24 Nov 2026)

Checked by a model session for the project (an AI agent, not a person) on the pull request as filed (head 37ddd5dbbe). No person has checked the transcription, the decode, the reading or the translation. Class, counts and credits are unchanged.

- Decode: a decoder written here (label to value from `KEY.tsv`, divider and flourish dropped, groups as transcribed) gives the text of `DECODE.txt` and `judge/decode.txt` on 20 of 20 lines: 787 sign tokens = 770 letter signs + 17 marks (S26 12, S33 5); 33 labels; 7 doubts; 1 blot. S28 (от) has 2 uses, both in training lines; S29 1; S32 2 (1 training, 1 held-out).
- Judge figures re-added from `judge/judge.tsv`: training 613 of 622, held-out 147 of 148, all 760 of 770; per line as in "Figures" above.
- Words recounted from `reading.md`: 152 words, 9 slip words marked (?) and 3 with a supplied letter: 140 of 152 (0.921), 149 of 152 with the slips. The reading's letters, the supplied letters taken out, equal the decode's letters exactly (only capitals differ): no unmarked departure.
- Read as sentences: coherent chancery Russian from end to end, breaking off at line 20; the translation follows it. Read in part by the README bar. The `reading_review` signed by the contributor's assembling session was replaced by the project's (grade B, 24 Nov 2026): the review is recorded by a reader who is not the author.
- Hashes: `FREEZE_TX.txt` and `FREEZE_KEY.txt` match their files; 25 of 25 committed entries of `stamps/MANIFEST.sha256` match; the manifest hashes to 5f924682..., as `STAMP_LOG.txt` says, and both RFC 3161 tokens carry that digest (11:01:35Z).
- Order of events: `FREEZE_KEY.txt` line 6 lists the sha256 of `DECODE.txt`, so that file was written after the decode existed and cannot show that the key was fixed first. Everything came in one commit; the order (transcription freeze 10:46Z, key freeze 10:55Z) rests on the contributor's record.
- Image: the Commons thumbnail (md5 992c3531..., as `FETCH_LOG.txt`) compared with the transcription at four places, line 1 whole, the right halves of lines 2 and 3 and the left of line 17 (with S27 я in "констянтино"): all agree. Counted on the full leaf: 20 cipher lines from "Въ цѣлости" on, not "about 17".
- Three minims: at two of the о-for-е places (подтв-о-рждаютца, line 2; сп-о-рсицкимъ, line 3) the thumbnail shows a clear three-minim sign (S03), so at this resolution they are as written, not misread here. Whether the original has two minims there needs a better image.
- The marks above the line (a model's reading of the thumbnail, not checked by a person): above the end of line 8 an a-shaped sign, the shape of S17 (л); above the end of line 15 the y-shaped S08 (т), as the gap line below suggests. Letters written above the line at line ends are normal in this hand (the clear opening has them). Read as signs they give писал and разведыват[ь] from the key, so the blocker "illegible" given for these two marks under Remaining gaps is in doubt; a second pass that reads them as signs is the next step. The frozen transcription is unchanged.
- Better image: the Commons original is 714 x 1021 (Commons API, and `FETCH_LOG.txt` line 3), one pixel more than the 713 x 1020 thumbnail that was read, so it settles nothing. The archive's own PNG has a Wayback copy (snapshot of 2 Aug 2021, `web.archive.org/web/20210802062718/https://archive.astrobl.ru/sites/archive.astrobl.ru/files/300-let/f-394-op-1-dop-d-11-l-21.png`, from the availability API). The project could not download it (the direct host reset the connection; the Wayback fetch gave an empty reply), so it is not shown to be larger.
- Method stays "key recovered from ciphertext-only": annealing with the solver's own Russian model; the one hand edit (S28 = от) is disclosed and comes from two training contexts; no crib or outside plaintext. The statistical validation cannot run (`lang/` has no Russian model), and the shuffle control could not be re-run here (the solver's model and corpus pages are not committed).
- Prior art, the project's pass: Sbornik IRIO vol. 114 (Cabinet of Ministers papers, 1736; archive.org full text) grepped, no Kalushkin; the 1737 volume was not found online in a quick search. Nothing contradicts "no earlier key or reading found".
- Not checked: the 7 doubts and the blot sign by sign, the four other о-for-е places, the archive's PNG, the shuffle control and the annealing, the times in the freeze files, the names and setting against a source.

## Remaining gaps

As of the second pass accepted on 3 Dec 2026 (figure of record 148 of 152 words):

- The о/е signs of подтворждаютца (l.2) and порсицкимъ (l.3) - blocker: illegible; not settled on the archive's 798 x 1200 PNG either (second pass); the blind human check (28 Nov 2026) saw е, the project's check (24 Nov 2026) a three-minim sign; held as holes. A full-resolution scan from GAAO would settle them (needs-physical-access).
- сосланось (l.13, н for л) and констянтинополя (l.17, я for а) - the clerk's slips, clear on the PNG; held as holes, nothing to settle.
- The text continues on an unimaged leaf after line 20 - blocker: needs-physical-access; only l. 21 is imaged.
- Weak key values: S29 ф and S32 щ (one training use each), S28 от (two uses, set by hand) - blocker: too-short.
- Prior-art gaps: the exhibition caption (Prizmic's paper quotes the archive's 2017 exhibition describing d. 11 as "Шифрованное письмо с расшифровкой", a cipher letter with its decipherment: a contemporary decipherment is reported in the file, not seen by Prizmic or by us), Soboleva at page level, AVPRI f. 77, the 1739 rescripts with "дешифрант" in SPbII RAN f. 178 op. 3 - blocker: needs-physical-access (unreachable from the sandbox, in print or not online).
- No person has checked the five second-pass sign calls against the image - not a blocker; the image is public (Wayback copy of the archive PNG), a blind human check would be welcome.

Settled by the second pass (3 Dec 2026 review): которыхъ (l.5, one S16), писал (l.8, raised S17), разведыват (l.15, S18 and raised S08), происходитъ (l.16, the blot an inked S08); the better-image gap (the archive's PNG was obtained through its Wayback copy).

Not a gap in the text, but open: the repository's statistical validation (`docs/_validate.py`) has not run, because `lang/` has no Russian model; a corpus and model would have to be added there.

## Transcription doubts

Each doubt of the first pass, with what settled it. Where: the second pass on the archive PNG (4 Dec 2026, not blind, an AI reader, `second_pass_2026-12-04/SECOND_PASS_OBS.md`), or, for the four it did not re-examine, a look at the Commons thumbnail enlarged x5 by Claude (AI agent) at the write-up of 3 Dec 2026, with no overlay and no person involved; the thumbnail is 713 x 1020 and these are shape calls at 10 to 15 px.

- S16? (l.5 end) - read: one S16, the doubled sign deleted; checked: image (archive PNG), decode; three legs under one bar running on to the divider, so которыхъ, not хъъ.
- S09? (l.8 end) - read: S09 = и, a closed full-height 8; checked: image (archive PNG), decode; gives писа, to which the mark above the line adds л.
- {sup. flourish} (l.8) - read: S17 = л, raised, with a trailing flourish; checked: image (archive PNG), decode; same shape as the S17 at the end of l.7.
- S16 (l.15 g5 s8) - read: S18 = в (two legs, not three); checked: image (archive PNG), decode, transcription (Prizmic has разведывать).
- {sup. y} (l.15) - read: S08 = т, raised; checked: image (archive PNG), decode, transcription (Prizmic has разведывать); the ь is the scribal convention, not a sign.
- [...] (l.16) - read: S08 = т, a heavily inked sign; checked: image (archive PNG), decode; gives происходитъ.
- S03 (l.2 подтв-о-рждаютца and l.3 сп-о-рсицкимъ) - read: unsettled, held as holes; checked: image (Commons thumbnail and archive PNG), decode; a minim sign on a base bar, neither a clear three-leg S03 nor the narrower S04; the blind human check of 28 Nov 2026 saw е, the project's check of 24 Nov a three-minim sign.
- S06? (l.4) - read: S06 = н; checked: image (Commons thumbnail x5, write-up look), decode; a two-hump w-shaped sign like the clear S06 in the same group; gives вконференцияхъ.
- S02? (l.6) - read: S02 = п; checked: image (Commons thumbnail x5, write-up look), decode; the open-bowled б-shape, not the closed bowl of S01; gives впотребномъ.
- S04? (l.14) - read: S04 = е; checked: image (Commons thumbnail x5, write-up look), decode; two minims on a base bar, the S04 shape; gives оное.
- S01? (l.17) - read: S01 = к; checked: image (archive PNG, second pass: dark filled bowl, S01 or S02 by shape), decode; к gives изконстянтинополя (the slip in that word is the я, not this sign).
- S01? (l.20) - read: S01 = к; checked: image (Commons thumbnail x5, write-up look), decode; a closed-bowl sign before the final и; gives всячески.
- Pairs W/U, V/b, 8/y, x/X, D/A, p/n, q/Y (`SIGNS.md`) - read: not marked sign by sign in the first pass; checked: image, decode; the six о-for-е places on W/U were each examined (four corrected on 1 Dec 2026 after the blind human check, two unsettled above); the other pairs gave no word that does not read, and the second pass compared each changed sign with sure signs of its label on the same leaf.

## Escalation

- [x] siblings: only l. 21 is imaged; the 1739 rescripts to Kalushkin with contemporary decipherments (SPbII RAN f. 178 op. 3) are recorded as a lead, not reachable
- [x] clear-pages: the clear opening of the leaf is the rescript itself, not a decipherment; it gave no key material and was not used
- [x] known-keys: no Russian Collegium key of 1737 is held in this repository or was found online (catalogue vetting key_check); none to compare
- [x] print: web searches in Russian and English, before and after the decode; Soboleva and AVPRI not reachable from here
- [x] key-rebuild: every sign valued; weak values listed above
- [x] retry: a declared, not blind, second pass on the archive's PNG (4 Dec 2026, PR #1221) settled four words (the extra ъ, the two line-end marks, the blot); the l.2 and l.3 о/е signs stay unsettled on that image (needs a full-resolution scan)

## Files

Copied unchanged from the contributor's working folder (sha256, first 16 hex) [measured]:

| file | what | sha256 |
|---|---|---|
| `PRIOR_ART.md` | prior-art searches | b5f7de8ea80fa2fa |
| `FETCH_LOG.txt` | image URLs and failures, md5 | 56b8aee179c9b742 |
| `TRANSCRIPTION.tsv` | the frozen transcription | 340960006dbffafc |
| `SIGNS.md` | sign shapes, counts and conventions | 9fc9e0d6be748d56 |
| `FREEZE_TX.txt` | transcription freeze and split | 55fe0216a9890b6f |
| `SOLVE_LOG.md` | every solving attempt and the hand edit | 30cce95c7ce0a877 |
| `KEY.tsv` | the key of record | 6895d4783e6fa653 |
| `FREEZE_KEY.txt` | key freeze | 86e250a5e1530a75 |
| `decode_once.py`, `DECODE.txt` | the one decode (the decryption) | b15ecc7274b7fd04, cf6cfcb59ebe7775 |
| `shuffle.py`, `shuffle_out.txt` | shuffle control | 5f1d45f3d7fb32ef, 5253f78408ce0e82 |
| `judge/BRIEF.txt`, `judge/decode.txt`, `judge/judge.tsv`, `judge/count.py` | the strict judge's packet, scores and adder | 55522cc9e6d965f0, 2eb9839b8ca40b37, 1e3120c29f8a0efd, 55bbc44b82c52c36 |
| `scripts/common.py`, `crawl.py`, `crawl2.py`, `crop.py`, `mk_tx.py`, `rulm.py`, `solve.py` | helpers, corpus crawl, line crops, transcription builder, language model, annealer | 85ea8633d81d5370, 42fba7d2c278792a, 9417613d364cbb0c, 8949ec0335f8871d, 9015a73bccde6abb, 00662ef596c26557, a28d55a94c34b977 |
| `lmsrc/CORPUS_SHA256.txt`, `lmsrc/FETCH_LOG_lm.txt` | corpus hash and page list | 67879c036397b6c0, abd652a3ab704422 |
| `stamps/` (6 files) | manifest of the working folder and its time-stamps | MANIFEST.sha256 5f9246820d5722d9 |

The manifest in `stamps/` lists the working folder, including files not committed here (the corpus pages, crops and image).

Made here (24 Nov 2026): `transcription_l21.txt` (the 20 rows of `TRANSCRIPTION.tsv`, unchanged, with a header line), `reading.md`, `translation.md`, `validation.tsv` (input for `docs/_validate.py` once a Russian model exists), `profile.json`, this file. No images.

## Limits

- Model sessions did all the work: transcription, key recovery, decode, judge, reading and translation. No person read the signs or the text without AI.
- One transcription, one reader, one pass, from a thumbnail. The held-out lines test the key, not the transcriber.
- The held-out block is 148 letters on the same leaf as the training lines, and was seen as an image before the key was frozen.
- The judge was a model session scoring sense by its own lights.
- The reading, the translation and the historical setting are unchecked.


## Later prior art (27 Nov 2026): an earlier independent solution exists

[sourced] Mark Vladimir Prizmic (Anaheim, CA) published "An independent solution of Vice-Chancellor A. I. Ostermann's cipher rescript to I. P. Kalushkin, Russian resident in Persia, 17 April 1737" as a Zenodo working paper on **14 Nov 2026** (v1, CC BY 4.0, https://doi.org/10.5281/zenodo.24234135). Its record says it works from the public web image, identifies a monoalphabetic substitution with a few homophones and a line-end continuation mark, gives the key and reads all 144 cipher words; it discloses AI assistance (Claude) and says the archive's file includes a decipherment the author has not seen.

[derived] That is ten days before this project's reading (key frozen 24 Nov 2026 10:55Z; Sectigo and FreeTSA stamps 24 Nov 11:01:35Z). **This entry is therefore not the first solution.** Our 24 Nov prior-art search covered Cyphersolver, DECODE, the Commons page and web searches but not Zenodo; that was a gap, and the paper was found on 27 Nov by a search for later work. It was not seen or used before or during our reading, so the two solutions are independent of each other.

Credit for the first solution goes to Prizmic; this entry stays as an independent second reading with its frozen files, controls and stamps. The two keys were compared on 27 Nov (below).

The checks were done with AI tools and no person checked each record by hand.

## Key comparison with Prizmic (27 Nov 2026)

[derived] Prizmic's paper (Zenodo 10.5281/zenodo.24234135, v1, 14 Nov 2026) was read on 27 Nov and compared with our frozen KEY.tsv, TRANSCRIPTION.tsv and DECODE.txt (hashes unchanged). His sign labels differ from ours, so the mapping was made by aligning his raw sign-by-sign decode with our 787 transcribed tokens (same sign count on 14 of 20 lines, within one on the rest) [measured].

- [derived] Same system (monoalphabetic substitution, invented signs and digits, word division kept, final ъ). 29 of our 31 letter signs have the same value in both keys. Differences: S28 (2 tokens) ours ѿ "от", his у ("у себя", "управить"); S22 ours ю, his key и/й (his text prints ю in 3 of its 5 places).
- [derived] He merges look-alike pairs we keep apart (S01/S02, S08/S09, S30/S31, S27/S28), has two м signs where we have one, and treats our S26 as the conjunction и inside a line and as a hyphen-like continuation mark at line ends; he reads our S33 as и in 3 of 5 places. We read S26 and S33 as non-letter marks.
- [derived] About 20 of 787 sign tokens (2.5%) are read differently, in 16 places; most come from S26/S33. Examples: L01 "иного" (ours) against "и того"; L15 "разведыъа" (ours) against "разведывать" (his is the better sense there). None changes the content of the rescript.
- [unverified] Neither reading has been checked by a Russian reader or against the archive's decipherment (GAAO f. 394, op. 1 dop., d. 11). Credit for the first solution stays with Prizmic; the comparison corroborates both solutions.

The checks were done with AI tools and no person checked each record by hand.

## Blind human shape check of 28 Nov 2026 (issue #1061, Brice Dudout with Claude)

Source: one of five plates, each showing only the framed sign and reference shapes with no reading or gloss and 3 hidden controls (all controls passed on all five plates). The selection rule and what each answer would change were hashed before the thumbnails were made; the answers are kept unedited with their SHA-256 (the hashes are with the contributor, not in the repo). The plates were made by Claude; the shape answers are by Brice Dudout. This only settles what the sign looks like. It is not a validation of a key, and whether to change a reading is the maintainers' decision, so the reading, key and counts below were NOT changed by this entry.

- Result: the six 'о for е' slips (подтвержд... l.2, спе... l.3, случае l.6, имеешъ l.6 and l.13, перс... l.7) are **е** on the page, not о; all six signs were judged the same way. So these look like transcription errors (the S03/S04 minim count), not encipherer's slips, and the six words would read without any fault (+6 words of about 152 by our count; the issue says about 144).
- Caution: the Wikimedia Commons image used is only 714 x 1021, so the signs are 10-15 px; no 'blurred' remark was made.
- Open for the maintainers: whether to re-transcribe S03/S04 on those six signs and re-run the frozen decode (the frozen decode was not re-run). The target has no page yet.

**Decision by Daniel Bourdeau, 1 Dec 2026 (issue #1061).** Only the four о-for-е places that the project's own look did not
contest are taken: случае (l.6), имеешъ (l.6), персицкои (l.7) and имеешъ (l.13) are read with е, as transcription
errors (S03 written for S04 here, not the clerk's slip). The two places where the check of PR #935 saw a clear
three-minim sign on the same thumbnail, подтв-о-рждаютца (l.2) and сп-о-рсицкимъ (l.3), stay as doubts and holes.
Applied by Claude (AI agent) for Daniel Bourdeau:
- `transcription_corrections_2026-12-01.tsv`: the four signs (line, group, sign, S03 -> S04), a layer over the frozen
  `TRANSCRIPTION.tsv`, which is not edited; `DECODE.txt` and the judge are frozen and not re-run (with the four signs
  as S04 the key gives е there, S04 = е in `KEY.tsv`).
- `reading.md`: the four words without their `(?)` mark and with е; the reading now departs from `DECODE.txt` at those
  four letters only, as its header says.
- Recount with `research/reading_audit/v10_relabel.measure_text` on `reading.md`: **144 of 152 words (0.947)**, before
  140 of 152 (0.921); holes now 5 one-letter slip words (подтворждаютца, порсицкимъ, которыхъъ, сосланось,
  констянтинополя) and 3 words with a supplied letter. Still under the 95% bar: **read in part**, no class change.
  The strict judge by letters would be 764/770 if re-scored with the four signs; it is not re-run.

## Second pass on the archive's PNG (4 Dec 2026; declared second pass, accepted as the figure of record on 3 Dec 2026)

Made by Claude Opus 5.5 (AI agent) for Malcolm McBratney; not checked by a person. Folder `second_pass_2026-12-04/`.
The first pass (`TRANSCRIPTION.tsv`, `KEY.tsv`, `DECODE.txt`, the judge) and the 1 Dec 2026 layer are not edited. The
figure of record stays **144 of 152 (0.947)** unless the maintainers accept this pass.

- Image [measured]: the Astrakhan archive's own PNG of l. 21, through its Wayback copy of 2 Aug 2021
  (`web.archive.org/web/20210802062718id_/https://archive.astrobl.ru/sites/archive.astrobl.ru/files/300-let/f-394-op-1-dop-d-11-l-21.png`),
  fetched in a Chrome tab (curl from the sandbox was reset at both hosts): 798 x 1200 px, lossless PNG, 1,360,238 bytes,
  sha256 ec57c80508574ed4b587489259e2e6cefc8ee22de5784896342e8ca928711eb2. Hashed in the browser; not committed.
- The pass is **not blind**: the reader knew the key, decode and reading. Each change is a shape judgement against clear
  signs of the same label on the leaf (`SECOND_PASS_OBS.md`), written as a layer
  (`transcription_corrections_2026-12-04_secondpass.tsv`) and frozen before the decode
  (`FREEZE_SECONDPASS.txt`, clock 2026-12-03T14:28:56Z; `FREEZE_SECONDPASS_DECODE.txt`, 2026-12-03T14:30:55Z; md5 and sha256 lists
  with a clock line, no RFC 3161 token or other external time-stamp for this pass). The files name the pass 4 Dec 2026 but the
  freeze clocks read 3 Dec 2026; the discrepancy is unresolved (probably a date typed in the files against the clock).
- Changes (5 signs, 4 words):
  - l.5 `S16 S16?` is one S16 (three legs under one bar): которыхъ.
  - l.8 the mark above the line end is S17 (the а-shaped л), with a trailing flourish: писал.
  - l.15 group 5 sign 8 is S18 (п, two legs), not S16 (т, three legs); the mark above the line end is S08 = т: разведыват
    (a letter raised at a word end stands for it with its ь or ъ in this hand; the ь is not written).
  - l.16 the blot is a heavily inked S08 = т: происходитъ.
- Not changed: подтв-о-рждаютца (l.2) and сп-о-рсицкимъ (l.3), the о/е signs are not settled at this resolution;
  сосланось (l.13, S06 н for л) and констянтинополя (l.17, S27 я for а) are clear on the page, so they are the clerk's
  slips and stay holes.
- Decode [measured]: `decode_secondpass.py` (frozen `KEY.tsv`, both layers) -> `DECODE_secondpass.txt`, 772 letter signs
  (770 - 1 deleted + 2 raised letters + 1 blot now read); it differs from `DECODE.txt` at exactly the 4 + 5 layered places.
- Count [measured]: `reading_secondpass.md` with `research/reading_audit/v10_relabel.measure_text`: words 152, holes 0,
  doubtful 4, share 0.974. Per word (`WORD_LEDGER.tsv`, 152 rows; the 774 letters of the reading, the ligature от as two,
  equal the second-pass decode in order): 152 - 4 = **148 of 152 = 0.974**. Bar: 0.95 x 152 = 144.4, so 145 needed.
  If only the two line-end marks named in the gaps are taken (писал, разведыват): 146/152 = 0.961; писал alone: 145/152 = 0.954.
- Remaining holes: 4 words (l.2, l.3: illegible at this resolution; l.13, l.17: the clerk's slips, clear on the page).
  The continuation leaf and the archive's reported contemporary decipherment are still needs-physical-access.

## Maintainer review of the second pass (3 Dec 2026, review round 5)

By Claude (AI agent) for Daniel Bourdeau, maintainer review (round 5); not a person. The pass (PR #1221) was integrated through PR #1225.
The two figures on the page are crops from the Commons image; the crop source (thumbnail or original) is not recorded, no md5 or script for them.

- **Accepted as the figure of record: 148 of 152 words (0.974), class read.** Each of the five changes is a re-read of a
  sign on a better image (lossless archive PNG instead of a re-encoded thumbnail), with its shape compared against sure
  signs of the same label on the leaf (`SECOND_PASS_OBS.md`); none adds a key value, none supplies a letter, and the
  layer was frozen before the decode. Under README Conventions a misreading here is corrected in the transcription and
  needs no rule ("One-digit slips", 14 Nov 2026), and doubts are settled against the image and the decode ("Doubtful
  signs are checked", 20 Nov 2026). Two of the calls had support before this pass: the project's own check of PR #935
  read the line 8 and line 15 marks as S17 and S08 and named reading them as signs the next step, and Prizmic's
  independent reading has разведывать at l.15. The pass left unchanged the two places the image does not settle and the
  two the image shows to be the clerk's slips.
- Robustness: the bar is 145 words; any one of the four word changes reaches it (the l.5 deletion alone, of a sign the
  first pass already marked doubtful, gives 145/152).
- Re-run here: `decode_secondpass.py` reproduces `DECODE_secondpass.txt` byte for byte; the freeze md5s match the two
  frozen files; `v10_relabel.measure_text` on `reading_secondpass.md` gives words 152, doubtful 4, share 0.974.
- Not checked here: the image itself (web.archive.org refused from this sandbox), so the five shape calls rest on the
  contributor's AI reader; the pass is not blind and no person has checked it.
- `reading.md`, `DECODE.txt` and the first-pass files stay as they are; `profile.json` now points the text entry at the
  second-pass decode and reading.
