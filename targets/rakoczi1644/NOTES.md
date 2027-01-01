# George I Rákóczi to Queen Christina of Sweden, Sárospatak, 22 February 1644 (catalogue 4022)

Status: read in part (102 of 118 cipher words, 86.4%: 16 holes, under the 0.95 bar; measured 10 Dec 2026 and changed on 23 Dec 2026, when *ordines* closed one hole; the PR called it read). Every gap left has an outside blocker. Two independent readings agree: this folder's (PR #1435) and CraigVG's (issue #1407), see `COMPARISON_issue1407.md`.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by **minimumnz** (https://github.com/minimumnz), 7 December 2026; primary transcription and decryption by an AI session, independently blind-verified on fresh manuscript strips + codebook pages by an independent AI session (see `VERIFY.md`). No human palaeographer checked the text.

## Document and images

- **Archive**: Riksarkivet (Sweden), Diplomatica Transsylvanica, SE/RA/2119/2119.5/4, item 3.
- **Scans**: Public Riksarkivet IIIF scans (no image files committed here; public domain / open IIIF):
  - Cipher text: <https://sok.riksarkivet.se/bildvisning/R0003533_00008> (`R0003533_00008` right, 24 physical lines containing cipher).
  - Dateline and signature: <https://sok.riksarkivet.se/bildvisning/R0003533_00009> (`R0003533_00009` left: *Datum in Arce nra Sarospatak, die 22. Februar. Anno Dni 1644*, signed *G. Rakocy m.p.*).
- **Key source**: Surviving Swedish–Transylvanian Latin nomenclator facsimile on Wikimedia Commons: <https://commons.wikimedia.org/wiki/File:Racozy-Chiffer-Transsylvanica.pdf> (public domain; alphabet table on p. 14 right, nomenclator vocabulary on pp. 2–10 and 13–14).

## Cipher system and key

A 24-letter Latin homophonic substitution (`a–z` omitting `j, v`) combined with a sequential alphabetical nomenclator (`115–1995`). On p. 14 right of `Racozy-Chiffer-Transsylvanica.pdf`, every letter has five homophones: three two-digit numbers in arithmetic progression (`+8`), one reverse-alphabet capital letter (`Z→a ... A→z`), and one graphic symbol (`θ=a`, `♁=u`, `♀=n`, `π=m`, `λ=e`, `§=s`, etc.). Nomenclator words carry superscript Latin case/tense endings (`943^to`, `813^em`, `1916^ibus`). Plain numeric quantities (`136000`, `3000`) appear inline with overbars.

`python decode.py` reads `key.tsv` and `transcription_f08.txt` and deterministically writes the unedited mechanical output to `decryption_f08.txt`.

## Summary and historical significance

Written from Sárospatak at the exact opening of George I Rákóczi's 1644 campaign in the Thirty Years' War:
1. Rákóczi announces he has entered Upper Hungary against the Habsburg Emperor (*contra Imperatorem Romanorum*) and brought the entire Trans-Tisza province (*universa provincia ultra Tibiscana*) under his control without shedding a drop of blood, save for a single fortress, and will now press further.
2. Noting that the Swedish General (Lennart Torstensson) is fighting in more distant kingdoms (the Torstenson War against Denmark, which broke out in Dec 1643–Jan 1644) while the Emperor is raising a substantial force against Transylvania, Rákóczi urgently requests Queen Christina to fulfill the treaty terms—specifically dispatching **136,000 imperial thalers** (*136000 imperialibus*) and **3,000 infantry** (*3000 peditibus*).
3. Crucially, learning that the allies are already deliberating on a general peace (*de tractanda et concludenda universali pace*, the early Westphalian negotiations), Rákóczi presses Sweden to recognize Transylvania as a full confederate under the plenipotentiary letters (*literae plenipotentiales*, code `1954`) so that **the free exercise of religion may be restored** (*ut liberum religionis exercitium restituatur*) and Transylvania may **by no means be excluded** from the settlement (*nosque illinc exclusi minime habeamur*).

## Outcome method (decided 7 Dec 2026)

`outcome.method` is **read after matching with key from external sources**, not "read with known key". The README Conventions and `docs/_methods.py` separate the two this way: *known key* is a key already identified for this document or its correspondence (on its archive or DECODE record, published for it, filed with it); *external key matched* is an existing key that had not been connected with the document and was found to fit. Here:

- The codebook is a facsimile on Wikimedia Commons (`Racozy-Chiffer-Transsylvanica.pdf`). It is not filed in the volume with the letter (`vetting.key_in_volume` is empty), the Riksarkivet record of the letter does not point to it, and no DECODE record ties it to the letter. It sits in the vetting block as `key_held`.
- The match was made by the catalogue vetting of 6 Dec 2026 (the opening `60.42.63` = *cum* and `1954` = *litterae plenipotentiales* fit the table), then applied line by line by both readers. Neither reader recovered a key.
- The Latin table is evidently for Rákóczi's correspondence with Sweden (its title and contents), which is the argument for "known key". It was not settled here who made the facsimile, from which archive copy, or whether any earlier source applied it to this letter, because the PDF could not be fetched (HTTP 429). If a source is found that already ties this codebook to the 22 February 1644 letter, the method should be changed to *read with known key*.
- Extent is unchanged by this choice: read in part (17 holes in 118 cipher words, measured 10 Dec 2026, 0.856), under the 0.95 bar.

## Transcription doubts

- `694^u` (L05) - read: `[?exercitu]` (codebook `694` = *felicitas*); checked: image, decode, blind the verifier; likely scribal transposition or neighboring code slip for *exercitu*.
- `199^ros` (L06) - read: `[?processuros]` (codebook `199` = *anxietas*); checked: image, decode, blind the verifier; future participle paralleling *gesturos*, exact verb uncertain.
- `1037^e` (L15) - read: `[?mediatione]` (codebook `1037` = *medicamentum*); checked: image, decode, blind the verifier; conjectural restoration from context before *eiusdem*.
- `1554^ti` (L17) - read: *suscepti* (`1554` = *suscipere*); checked: image (enlarged strip 2), decode; the blind second pass read `1154^ri` (*nutare*), enlarged crop shows `1554^ti`, giving exact Latin *belli iam suscepti continuationem*.
- `439^ito 1562^ore` (L17) - read: `[?debito] [?tempore]` (`439` = *debilitare* next to `438` = *debere*; `1562` = *tempestas* near `1564` = *tempus*); checked: image, decode, blind the verifier; classic ±1/±2 codebook-line slip.
- `26` in `imperi{+a}libus` (L19) - read: *imperialibus* (`26` = `t` in regular series); checked: image, decode (`26` is `t`, the sense wants `a`); p. 14 right, where the third numeral under `A` resembles `26` instead of `28`, explaining the clerk's choice.
- `V 24 12 36 65 45 24 16 70 theta D 73 eight` (L20–L21) - read: `[... 2]` (decodes literally `enabsenniawsd`); checked: image, decode, blind the verifier; partly resembles *in absentia*, ending unresolved.
- `1994` (L27) - read: `[?pacem]` (codebook `1994` = *November*; `1944` = *pacem tractare*); checked: image, decode, blind the verifier; likely scribal slip `1994` for `1944` echoing L22–23 *universali pace*.
- `12 / 47 / crossbox / oval` single-letter slips (L24, L28) - read: `dili{+g}ente{+r} req{+u}irimus`, `{+u}t`; checked: image, decode, blind the verifier; single-character scribal slips in unambiguous Latin words.

- `50` (L28, 5th group before `45.70.47`; formerly `20`, *nosqae*) - read: `50` (`u`), giving *nosque* directly; checked: image, decode; full-resolution Riksarkivet scan (`R0003533_00008`) and internal single-sign visual check (24 Dec 2026), which shows the horizontal top bar of `5` meeting `0` and a detached curved lower-left belly stroke without the baseline foot of `2`, matching issue #1407; no word count change (*nosque* was already counted as read).
- `D.` (L25, before 1756^i) - read: clear *Domino*; checked: image (third look, 10 Dec 2026: a capital D with a full stop in the hand and size of the clear words *etiam juxta*, not the cipher hand), decode (issue #1407 takes it as a cipher sign, `[+a]`); unresolved until a person looks
- endings of 659, 895, 1220 (L21, under the fold) - read: `659^mur`, `895^ntes`, `1220^es`; checked: image, decode. 1220 was read `ii` until 23 Dec 2026; KubaFracek (PR #3447) read *es*, and the review saw the same shape over 895 and over 1220 on the full-size image

## Remaining gaps

- The pair after *defectum aliquem* (L20-L21; decodes `enabsenniawsd`, perhaps *in absentia* and a short run) - blocker: no-key-material (letters only, no codebook entry, no parallel text found; see the two Oxenstierna letters below)
- The 1 March 1645 letter to Johan Oxenstierna (2119.5/1 item 49, with a period decipherment) - blocker: needs-physical-access (volume 2119.5/1 is not digitized: its Riksarkivet IIIF collection `8RuzF2M0wAN2DzAOJyd2R7` lists no images, checked 10 Dec 2026)
- The same-day letter to Axel Oxenstierna (Riksarkivet E 692 item 3) - blocker: needs-physical-access (Riksarkivet's catalogue lists E 692 as not digitised, 23 Dec 2026)
- Codes whose entry gives no sense here or a word family only: 694 (*exercitu*), 199, 1037, 1994 for 1944 (*pacem tractare*), 439 and 1562 (*debito tempore*), the run `IIT`/`ita`, and the endings of 659 and 895 - blocker: open-codes (possibly slips of the enciphering or differences between the surviving codebook and the despatch)
- Fold damage at 659 and 895; the sign `D` before 1756^i (clear *Domino* or cipher) - blocker: needs-physical-access (the images at full size, by a person; the two readers differ; a third, AI look on 10 Dec 2026 agrees with this folder on all but leans only weakly to 20, see Transcription doubts)
- Ágoston Ötvös's 1848 cipher edition, not seen here (issue #1407 checked it and found no continuous decipherment) - blocker: needs-physical-access (not online)

## Comparison with the independent reading in issue #1407 (round 20 review, 7 Dec 2026)

Craig Vander Galien (CraigVG) filed a full reading of the same letter in issue #1407, five hours before this PR; his text is in `contributor_vandergalien/issue1407_body.md` and the comparison in `COMPARISON_issue1407.md`. The two transcriptions agree on every numeric group and ending but one digit (20 or 50 before *exclusi*), a `D`, three fold-damaged endings and some sign names; the Latin is the same clause by clause. His count: read in part, 91 of 120 cipher words sure (75.8%). Counted by the same rule, this folder's reading has 17 holes in 118 cipher words (101 of 118, 0.856, measured 10 Dec 2026), so the class is read in part, not read. Both readers are credited.

## Escalation

- [x] siblings: no sibling letter of the same key in the repository (the other Rákóczi targets are 1632-1711, other correspondents); Craig names Rákóczi's letter of 22 Feb 1644 to Axel Oxenstierna (E 692 item 3) and the 1 March 1645 letter to Johan Oxenstierna (with a period decipherment) as comparisons. 10 Dec 2026: 2119.5/1 is not digitized (empty IIIF collection); E 692 could not be located without the Riksarkivet search (refused here); R0003533 re-paged on contact sheets: no other letter in this key (the sign ciphers on 18, 20, 22-23, 52-53 and the 1659 numeric letter on 62 are other systems)
- [x] clear-pages: the letter's clear opening, the clear numerals and the clear close are the context used; no decipherment sits on the leaf
- [x] known-keys: the Commons codebook facsimile (pp. 2-10, 13-14) is the key; no other key tried
- [x] print: Szilágyi 1873, Wibling 1892, the 1975 calendar searched by the catalogue vetting and by both readers; Ötvös 1848 not available online to the project's sessions; issue #1407 (Craig Vander Galien) lists Ötvös (1848) among the editions it checked and found no continuous decipherment (contributor_vandergalien/issue1407_body.md)
- [x] key-rebuild: the table was read off the facsimile by both readers; the three ambiguous numerals on p. 14 (26/28, 70/76, 55/15) are used by one reader as the regular series
- [x] retry: the doubtful codes were retried against neighbouring entries (see Transcription doubts); they stay marked

## Round 37 (10 Dec 2026): the open points left by issue #1407

- **Codebook facsimile (key.tsv check):** Wikimedia answered HTTP 429 to every request from this session (API, file and page
  thumbnails; three tries over about 40 minutes). Not done; recorded as workable, not as an outside blocker.
- **Third look at the doubtful places** (R0003533_00008 right at full resolution, an AI reading): see Transcription doubts.
  It agrees with this folder's transcription on the fold-damaged endings and on a clear `D.`; on the faded digit before
  `45.70.47` it leans to 2 but does not settle it. A person's look stays open.
- **The Oxenstierna letters:** 2119.5/1 is not digitized; E 692 could not be located from here. The L20-L21 pair was not
  retried for want of a parallel text. The extent is unchanged; the count is now measured: 118 cipher words (each Latin word that comes from cipher, run by run against `decryption_f08.txt`), 17 holes, 101 of 118 (85.6%). With workable gaps open and over 80% measured, the target moves to the "read in part, open avenues" tier (README Conventions, 9 Dec 2026).

## Credits

Transcription, key table, decipherment, Latin reading and translation: minimumnz with AI sessions (PR #1435). An independent transcription, decipherment, reading and translation of the whole letter: Craig Vander Galien (CraigVG), with AI tools (issue #1407).

## Check against the codebook facsimile and the letter's image (KubaFracek, 23 Dec 2026)

Work by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it. Files in `verification_kubafracek/`; `python verification_kubafracek/compare.py` prints every number below. The main transcription, key, reading and count are unchanged.

**Blind transcription of the letter.** Made from R0003533_00008 before the existing transcription, key or reading was opened, and hashed then (`blind_transcription.txt`, SHA-256 `1aaa38088afdbd70931eeddfe8f1c6dfad12ba0a7ce98163b7173fcdf22d4be2`). Seen before it: the header and first three clear lines of `transcription_f08.txt`, and a list of the codes reported as open. The order rests on our own record. The sign names were matched to the existing ones afterwards. Against `transcription_f08.txt`: 348 of 349 groups the same (the other is a second name for the same sign Q), 43 of 48 endings. Of the five endings, three were errors or loose readings in the blind file (252, 895, 649), one is the smeared letter before *mur* over 659, and one is a correction to the main file (1220). Each is settled in `corrections.tsv`.

**`key.tsv` against the facsimile** (the Commons PDF answered at the first request, 23 Dec 2026). The 50 word codes were read on the facsimile before `key.tsv` was opened (`codebook_reading.tsv`, SHA-256 `617ff70b95419affd69e5ec5711b980f67fdf0efb2443fe9befb8588054ba379`): 49 agree in entry and page. Different: 454 is *Defectio* (p. 4), not *Defectus*; the reading *defectum* does not change. In the letter table (p. 14) 114 of 120 values agree; the other six come from the three numbers already noted above as ambiguous (26/28, 70/76, 55/15). On the facsimile they are clear, and `key.tsv` has the corrected values:

| Letter | Facsimile | `key.tsv` | In the letter |
|---|---|---|---|
| a | 12, 20, **26** | 28 | 28 is used 4 times, always a |
| c | 60, 68, **70** | 76 | 76 is used 3 times, always c |
| k | **55**, 23, 31 | 15 | not used |

26, 70 and 55 stand a second time under t, i and l, and the rows go up by 8, so these are slips of the surviving copy, and the letter confirms 28 and 76. The writer's own table was therefore better than this copy in at least two places. One 26 in the letter does want a (*imperi-26-libus*, L19); by the table as it is written, 26 may be a, so *imperialibus* needs no added letter. Whether that closes the hole is left to the maintainers.

**The surviving copy is known to have faults.** It counts 635 twice and has no 634, has no 1035, and gives *Dux* the number 599 between 568 and 570. A note in German beside 506-508 (p. 4) belongs to the bracketed words opposite, *Dissimulatio, Dissipare, Dissolvere* (540-542, each with a 6 over the 4); I read it as "In diesen 3 worten ist befunden worden 560. 561. 562 so villeicht ex errore geschehen": in these three words 560, 561, 562 were found, perhaps by mistake. So a user of the book had already met codes that were one digit off. This supports reading the open codes below as slips. It does not say which.

**Changes proposed** (in `transcription_f08_v2.txt`):

- L21, 1220: the ending is *es*, not *ii*. It has the same shape as the *es* at the end of the superscript of 895 in the same line. *Ordin-es* gives *ordines confoederatos*, "the confederate Estates", where the reading has [?ordinarios]. This differs from the third look of 10 Dec, which called *ii* clear.
- L22, first sign (`curl?`): the sign for o (as in L25) with its stem bent; *confoederat-o-s* is then complete.

**Open codes**

- 694^u: 694 and 649 differ by two digits swapped, and 649 is used in L28 for *exercit-* (*exercitium*). Of the 29 codes one slip away from 694, only 649 gives a word with *u* that fits. *Exercitu* is well supported; the slip itself cannot be shown.
- 199^ros: 50 codes are one slip away (`one_slip_neighbours.tsv`). Six give a Latin word with *ros*; the best in sense is 1099 *motus*, *motu-ros*: "cum iusto exercitu contra Imperatorem Romanorum moturos". It keeps to the way endings are joined, which *processuros* does not. With so many neighbours some fit is expected by chance, so this is a conjecture and 199 stays open.
- 1037^e: 30 neighbours, four give a word; the best is 1137 *nominare*, *nomin-e*: "quae nomine eiusdem tractata". *Mediatione* is not in the book. Also a conjecture, for the same reason; open.
- 1994: the facsimile has *November*, its last digit written over another. 1944 *pacem tractare*, one digit away, would also explain the *et* that follows: "eandem universalem pacem tractare et concludere", as in L22 *de tractanda et concludenda universali pace*. The entry is confirmed; the slip is still a conjecture.
- 439^ito and 1562^ore: 438 *Debere* and 1564 *tempus* are confirmed on the facsimile. Nothing new.
- 20 or 50 (L28): nearer 20 in my blind reading and at higher zoom; open.
- D before 1756^i: 64 pixels high, like the clear D of *Dnum* and *Deo* (64 each); the only certain cipher D (L20) is 49. As a cipher sign it is w, which gives nothing. *Domino* is now the better supported reading, on one comparison sign.
- *enabsenniawsd* (L20-L21): every sign and value is confirmed on both images. Open.

**The same-day letter to Axel Oxenstierna is not online.** Riksarkivet's catalogue API gives E 692 (*Rademacher-Rattke*, SE/RA/720701/II/01/B/I/E 692, id `8jzgGACfBg3R1OZjnoNNC7`) as not digitised, and its IIIF collection is empty; as a control, the collection of 2119.5/4 lists its manifest R0003533. The parallel text needs an order from the archive. `sok.riksarkivet.se` answered 403 and was not tried again.

**What the PDF holds.** P. 1 is a cover, "Rakocÿ Clavis". Pp. 11-12 are another key with other numbers; its cover (p. 15) says, as I read it, that it is for use between Field Marshal Torstensson and Rákóczi, presented in Stockholm on 6 October 1644, so after this letter. P. 18 is a third key with the stamps "Ridderstolpe" and "RA 8/1938". The papers are therefore, at least in part, Riksarkivet's; the shelfmark is not given.

State of the two workable gaps: the comparison of the codebook is done for every row of `key.tsv`; the Oxenstierna letter needs physical access. The maintainers accepted *ordines* and the sign for o at the merge (PR #3447): the main transcription, decryption, reading and translation are changed, 102 of 118 words (0.864). The numbers above compare with the main transcription as it was before; run now, `compare.py` finds 44 of 48 endings the same. *Imperialibus* is still counted as a hole.

## Internal single-sign check (24 Dec 2026)

An internal single-sign visual check on native Riksarkivet crops (`R0003533_00008`, 4/4 controls matched) confirmed `L21 895^ntes` (*Intelligentes*) and resolved `L28` from `20` (*nosqae*) to `50` (*nosque*, matching issue #1407). At `L21 1220`, the superscript sits on the horizontal fold crease; PR #3447's `1220^es` (*ordines*, 102 of 118 words, 86.4%) is left unchanged pending human inspection. No human palaeographer has checked these crops.
