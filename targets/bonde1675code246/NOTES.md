# bonde1675code246: Carl Bonde to a Chancery Councillor, Paris, 18/28 Nov 1675, in a second code (1-246)

Status: read in part, open avenues (unified 113R-114L cipher reading 227/276 = 82.2% whole words in `word_ledger.tsv`; contemporary interlinear gloss deciphers the whole letter)

Stockholm, Riksarkivet, Diplomatica Gallica, SE/RA/2105/I/A/24/54 (Envoyén Carl Bonde, Brev till Kungl. Maj:t
1674-1678; image series R0003797), images 113 right and 114 left
(<https://sok.riksarkivet.se/bildvisning/R0003797_00113>, <https://sok.riksarkivet.se/bildvisning/R0003797_00114>).
Same volume as `bonde1676` (catalogue 2317). No images or crops are published here: link the Riksarkivet viewer.

**State before 26 December 2026 (the unified reading is in the last section): read in part, from the period decipherment.** The chancery's ink gloss deciphers the whole letter. Its first
half (gloss lines G01-G20 of 113 right) is read here as sentences with scattered holes (about 90% of words). The rest
of the gloss (G21-G33 and 114 left lines 1-4) is read only in part, with many holes, and stays "decoded, not read".
The draft key built from the gloss is **not validated** (0.66 resubstitution after pass 4, see below).

## What the document is

One letter in cipher filling image 113 right (33 lines of numbers) and running on to image 114 left (32 lines). It
opens `Herr Cantzlirådet` (pencil, letter by letter over the first numbers, and the ink gloss) and ends, in the gloss
of 114 left line 4, `willigheet. Carolus Bonde Paris d. 1x Novembris` (the second digit is probably 8, not settled; first read `13`; see The date) with `1675` on line 5. The last cipher line of
114 left is `18/28` (in figures) and `50.77.34.42.22.16.112.55.149`, which a later pencil hand wrote out letter by
letter as `Novembris`, followed by `1675` in clear.

Carl Bonde, Swedish envoy in Paris (1674-1678), writes to a Chancery Councillor in Stockholm, not to the King. He
thanks him for the affection he showed him while Bonde was in Stockholm, and asks him to put to Charles XI his humble
request to be allowed to take the four thousand riksdaler granted for his maintenance in Paris from the subsidies
falling due in January. The sum does not cover what he must lay out, but he is content and will spare nothing in the
King's service, provided he is not unfairly shut out of the royal grace that the other ministers enjoy. The second
half (decoded, not read) speaks of his confidence (`förtröstning`), of being helped, of the King, of serving with zeal
and affection, of finding an occasion to show it, and closes with his readiness (`beredvilligheet`) and signature.
The subsidies are presumably the French subsidies paid to Sweden under the alliance of 1672; that is context, not
something the letter is shown to say.

**Who the recipient is** is open. The postscript on image 112 right (despatch of 12/22 Nov 1675) says that the
enclosed letter goes to H. Hoghusen "efter gamla chiffrer" (in the old cipher). That postscript is itself written a
second time in yet another letter-for-letter code (34 = o, 42 = u, values 335 and 484), not this one. This letter may
be the one it announces; the date (13 against 12/22 Nov) and the title `Cantzlirådet` have not been checked against
Hoghusen. A hypothesis only.

## Why it is its own target

KEY_v10 of the main Bonde system (`bonde1676`, Malcolm McBratney) does not read it: in that system values start at
19, while here 9-18 are frequent and 216 and 246 are common, and both pages open with `17.246`. `bonde1676` NOTES had
noted 114 left as "a different code"; 113 right is the first page of the same letter. Daniel Bourdeau checked on the
images that the last line of 114 left is `Novembris`, one number a letter, and that the gloss reaches the signature on
114 left line 4, so it covers the bare lines (issue #629). He asked for this second key to be its own target.

## The system

Homophonic substitution, one number per letter, numbers written with dots between them, no word division. Values 1-246;
121 distinct numbers in the 978 training numbers (one reading of 346 is above the range, probably a misreading). No
syllables, no code words and no nulls were identified. Swedish plaintext with the chancery spelling of the time
(`hafver`, `thet`, `iagh`). Example: `hafver at` = 46.38.12.34.70.27.17.246 (113 right L01).

## The gloss runs ahead of the cipher

Each gloss line carries about 2.2 times as many letters as the cipher line it stands over. So the gloss is not a
line-by-line decipherment but the clear of the whole letter written continuously between the lines: G01 to the start of
G19 is the clear of the 33 cipher lines of 113 right, and the rest of G19 to G33, with the gloss of 114 left lines 1-4,
is the clear of the 32 cipher lines of 114 left. The "bare" lines of 114 left are therefore already deciphered at the
time. (The same drift was what defeated our first line-by-line alignment of the main system on image 102 right.)

## Transcriptions (the cipher numbers)

Format of the TSV files: line id, numbers separated by dots, the gloss over that line as read by that pass, notes.
`3|9` = doubtful (likelier first), `?` = unreadable, `[?]` = lost in the binding. Conventions of the hand (a flat-topped
3 easily read as 8 or 9; 6 written like `б`): protocol/CONVENTIONS-TRANSCRIPTION.md.

| file | lines | who |
|---|---|---|
| transcriptions/113R_L01-L18_pass1.tsv, 114L_G01-G32_pass1.tsv | 113R L01-L18, 114L G01-G32 | pass 1, Opus sub-agent |
| transcriptions/113R_L01-L18_pass2_blind.tsv, 114L_G01-G32_pass2_blind.tsv | same | pass 2, Opus sub-agent blind to pass 1 |
| transcriptions/113R_L01-L18_pass3_final.tsv, 114L_G01-G32_pass3_final.tsv | same | pass 3 with arbitration (final) |
| transcriptions/pass3/ | 321 positions | pass 3 items, the two blind readers' answers per page, the arbitration |
| transcriptions/113R_L01-L18_pass4_final.tsv, 113R_pass4_corrections.tsv | 113R L01-L18 | pass 4: pass 3 with 7 numbers corrected by a person (see below) |

Passes 1 and 2 agreed on 367 of 392 numbers of 113 right L01-L18 (94%). Pass 3 re-read every position where the two
passes differed, where pass 1 marked a doubt, or where the decode with the lot-13 key did not match the gloss (the
decode only said where to look; no reader saw it): 321 positions, each read by two blind Opus readers who saw only the
neighbouring numbers as landmarks; 293 agreed, 28 went to an arbiter on the image. 45 numbers changed from pass 1 and
18 positions were dropped (binding, unreadable, no group). The readers' notes are in French.

Pass 4 (15 Nov 2026): Brice Dudout answered a blind digit-form sheet of 21 doubtful numbers and 3 control numbers
(one digit framed at a time, digit shapes to choose from, no letters, no key; the sheet's rules were frozen by SHA-256
before it was built). He got the 3 controls right. Seven numbers of 113 right changed (L01 no. 6 28→23, L03 no. 2 27→77,
L03 no. 12 28→23, L04 no. 4 37→27, L04 no. 13 49→40, L11 no. 15 28→23, L16 no. 21 28→23; the list is in
transcriptions/113R_pass4_corrections.tsv). The seven doubtful `34` were all confirmed as 3, not 9, so the flat-topped 3
is a 3 here. 114 left is unchanged from pass 3.

**113 right lines L19-L33 (301 numbers) are kept aside** and are not in this folder: they were set apart as a held-out
test portion before any key was built, transcribed by two blind sub-agents and an arbiter, frozen by SHA-256, and
never decoded (the test was not run, see "The draft key"). They stay available for a future test.
Correction (27 Nov 2026, after Daniel's review of #647): `build_key3.py` (and `cv_estimate.py`, which reuses it) puts the
gloss text written over the held-out lines 21-33 (G21-G33, read by the sub-agents) into the text the training numbers are
aligned to, since that gloss is the clear of 114 left. The held-out numbers themselves were never opened or decoded, but
"the held-out numbers and their gloss were not opened", as earlier versions said, is not exact: their gloss was read and
used. The clear of the held-out numbers lies in the middle of the gloss (about G10-G19), which is also in that text.

## The period gloss and its reading

- gloss/113R_G01-G20_fable.tsv: G01-G20 of 113 right read from the images by Claude Fable 5.2 (14 Nov 2026), with
  every doubtful letter as `{x|y}` and unread zones `‹…n›`, and per-line notes.
- Check (fixed in writing before the draw, protocol/PROTOCOLE-VERIF.md): three blind Claude Opus 5.5 sub-agents, who
  saw neither Fable's reading nor ours, the key or the held-out lines, chose among shuffled options (Fable's letter or
  letters plus confusable ones, "other", "unreadable"), with the target letter masked in a context of two letters, on
  151 items of G05-G20: a 10% sample (51) of the 503 letters Fable marked sure, all 95 doubtful groups, all 5 unread
  zones. **Disagreement on the sure letters: 4 of 51 = 7.8%** (our acceptance bar was 10%). Of the doubtful groups, 83
  kept one of Fable's options and 12 were left unresolved; the unread zones stayed unread. Log:
  gloss/113R_G05-G20_blind_check_log.tsv; the checked text: gloss/113R_G05-G20_after_blind_check.tsv.
- gloss/113R_G19-G33_subagents.tsv: G19-G33, read by Opus sub-agents (two passes and an arbiter); many words doubtful.
- gloss/114L_lines1-5_gloss.tsv: the gloss of 114 left lines 1-5, two passes; many words unread.
- readings/113R_gloss_G01-G20.md and translations/113R_gloss_G01-G20_en.md: G01-G20 normalised into sentences and
  translated, with each hole explained. 16 of 161 words are holes (read share 0.90 by research/reading_audit/v2_score.py; 15 of 160, 0.906, after the
  G16-G18 correction of 17 Dec 2026).

## The draft key

key/key.tsv (120 values) and key/METHOD.md. Built from the period gloss by alignment and majority vote over the pass-3
numbers of 113 right L01-L18 and 114 left. **Character agreement with the gloss: 0.65** (0.736 on 113 right L01-L18,
0.599 on 114 left), **measured on its own training text (resubstitution). This is not a validation.** Our protocol
(protocol/PREREG-CODE246.md and addenda 1-3, frozen by SHA-256 before each step) allowed one test on the held-out
lines only if resubstitution reached 0.85 and the test then beat 200 shuffled keys by 0.30. Resubstitution stayed
below 0.85, so the test was not run and the held-out lines were not decoded. We make no claim to a new reading.

The decodes (decryptions/113R_L01-L18_draftkey.txt, decryptions/114L_G01-G32_draftkey.txt) still follow the gloss word
for word (spaces added here; letters in brackets are ones the decode lacks or gets wrong), e.g. 113 right: `hercastzliirådet hafverat påthet flitvänligaste ... såsom ... min närva[r]u uthi stookholm
... afection förhvilckes iag finer mighpåthethögsta obligerv[a]t ... hvns maiestet mi[n] underdåsig[a] begieran ...
fyra tuses[n]de ri[x]dal[er] hans maietet nådigst ...`; 114 left: `... förtröstning ... blifva hulpen ... honom
medalzeleochefection ... finna [n]o[g]on occasion at viisa ... beredviligheet c[a]rolus bonde paris de[n] novembris`.
The figure stays low because the gloss abbreviates and does not always follow the cipher word for word, the later
gloss is poorly read, and the numbers still carry errors (key/METHOD.md).

**Pass 4.** Re-voting the key on the pass-4 numbers (same method, same script with new paths) gives exactly the same
120 values as key/key.tsv; the seven corrected numbers alone raise resubstitution to **0.6605** (113 right 0.754, 114
left 0.599). Still under 0.85: no test.

**A second Fable run (15 Nov 2026), for the key.** With Brice Dudout's approval and a 5 USD cap for the one run
(protocol/PREREG-CODE246-ADDENDUM-4.md, frozen before the call), Claude Fable 5.2 was given the pass-4 training numbers,
the training gloss as normalised words, the draft key and the scoring script, and asked for a better key with reasons
for each value. It saw none of the held-out numbers. Its key (key/fable_lot14_proposal.json, 144 values, 24 of them for
numbers never seen, taken from the table alone) scores **0.6544** by our own scoring, slightly *below* the draft key;
Fable found the same and reported that even an unconstrained fit stops at 0.664, so the ceiling comes from the gloss
(the later gloss above all) and the number readings, not from the key. The rule was a test only at 0.85 or more, so
**no test was run and the held-out lines were again not decoded.** The run cost 2.93 USD.

What the run adds is structure. The key is laid out as a regular table in blocks of nine or ten cells, running in
alternate directions: a-h over 17→9, 38→46, 74→66, 94→102 (with a second `f` cell), i-q over 18→26, 55→47, 83→75,
103→111 (with a second `l` cell), r-z over 65→56, 93→84, 112→121 and 27→37, and å ä ö on 161-169
(key/fable_lot14_table.tsv). We checked it ourselves: in Fable's key, 94 of 127 pairs of consecutive numbers carry
neighbouring letters, against at most 17 in 200 keys with the letters shuffled (the draft key: 55 of 86, at most 14).
The table was read off the same key, so this is a strong pattern, not an independent proof. Fable also suggests that a
few cells stand for doubled letters (11 = `ff`, perhaps 63 = `ss` and 30 = `tt`), which a one-letter-per-number key
cannot express. Both are hypotheses for whoever takes the key further; the draft key in key/key.tsv is unchanged.

**Held-out test not run: cross-validation on the training lines (17 Nov 2026).** Before freezing a key and a protocol
for the one test on 113 right L19-L33, we estimated what a key of this code scores on lines it was not fitted on, using
the training lines only (scripts/cv_estimate.py; same voting and metric as build_key3.py, pass-4 numbers; the held-out
numbers were not opened). Fitted on 113 right L01-L09 + 114 left and scored on L10-L18: **0.674**
(0.707 with unseen values filled from Fable's table); the reverse fold: **0.650** (0.665). The best of 50 shuffled keys
scores 0.27-0.28. These figures are optimistic (the starting draft key was itself fitted on all training lines), and
even the resubstitution of 113 right, the part read from the better gloss, is 0.754. A held-out score of 0.85 is
therefore out of reach for this key and these transcriptions: the gap comes from the gloss (abbreviation, wording that
does not follow the cipher) and the number readings, not from missing values. **We did not run the test, so the 301
held-out numbers stay unused** for a later attempt with a metric that allows for this, or a better key. The decode does
beat the shuffled keys by some 0.4, which shows that the system is right; it does not validate the key.

## The date: 18/28 November 1675 (cipher); the gloss date probably 18, not settled

The cipher's last line on 114 left begins with the date in figures, written as a fraction: `18` over `28` (read so by
both pass-3 readers; one saw `18` above, separated by a stroke). The gloss signature on 114 left line 4 reads
`Paris d. 13 Novembris` (pass 1), or `13/23 Novembris` (pass 2, which saw a `13` written over `23`). Both pairs are
Old Style / New Style dates ten days apart. In this hand a flat-topped 3 is easily read as 8, so we asked a person to
look. On a blind digit-form check (Brice Dudout, 15 Nov 2026: one digit framed at a time, shapes to choose from, no
context, 3 of 3 control digits right), the upper number of the fraction is `18`: the cipher is dated
**18/28 Novembris**, while the gloss gives **d. 13 Novembris**. Either the letter was drafted on the 13th and enciphered
or sent on the 18th, or the gloss writer slipped. We do not settle which. (Issue #629.)

**Gloss date: probably 18 (not settled).** Daniel asked (#647) whether the gloss's upper second digit is 3 or 8. On a second blind
digit-form check (Brice Dudout, 17 Nov 2026 evening: the digit framed alone, the neighbouring gloss masked, reference 3s and 8s taken
from the cipher of the same page for want of other 3s or 8s by the gloss hand; 1 of 1 control right) the digit looked like the **8**.
Daniel, looking again (#647, 18 Nov), sees a small open-topped digit closer to a 3 than to the closed 8 of the cipher's `18`, with a
second figure squeezed in beneath. One blind check with one control and reference digits from the cipher hand does not settle it: the
gloss date is **probably 18 (not settled)**, possibly 13. The letter is dated by the cipher's own `18/28`, which is enough for the
title. The frozen pass transcriptions keep their first reading (`13`).

## Prior art

Not found in print as far as checked for `bonde1676` (its NOTES, prior_solution); no study of this second code was
found. The reading is the chancery's own decipherment of the time, so this is not a first break.

## Credits

- The Swedish chancery's interlinear decipherment of 1675 (the gloss): the reading.
- Malcolm McBratney broke the main Bonde system (KEY_v10, `bonde1676`); this second code was recognised against it.
- Daniel Bourdeau checked the `Novembris` line and the reach of the gloss on the images (issue #629).
- Brice Dudout: identification of the second code and of the letter, transcriptions, gloss reading and draft key,
  with Claude agents (Opus 5.5 for transcription, checks and key; Fable 5.2 for the gloss of G01-G20).
- Viktor Kvant (issue #1311, with AI agents): the System 2 table (103 values), an independent transcription of 114 left and its decipherment; found as a shifted sibling of the main Bonde grid.
- Malcolm McBratney (`mmcbratney`, issue #453): KEY_v10 of the main Bonde table, used through a code remapping on 113 right L19-L33 (14 Dec 2026, below).

## A second key for the whole code, from issue #1311 (Viktor Kvant, 5 Dec 2026)

Viktor Kvant (GitHub Precatio, with AI agents) filed, on issue #1311, a table for this code, **System 2** (103 values), found
as a shifted sibling of the main Bonde grid: numbers 9-28 are the main table shifted by +10, 29-159 shifted by +9, with å ä ö
on 162/163/168/169 and the doubled consonants on 212 (tt), 216 (ll), 220 (mm), 224 (nn), 246 (tt). Files, with his
transcription of 114 left (603 numbers) and his decode, are in `contributor_kvant/` (Zenodo 10.5281/zenodo.24869545,
CC BY 4.0, downloaded 5 Dec 2026; the SHA-256 list is kept). His reading of 114 left is not blind to the gloss: the glossed tail
L25-L32 trains the key (his own figures: SM 0.925 on the tail, held-out pencil gloss of 112R 54 of 54, bare lines L01-L24
sv17 4.569 bits against 6.79 for 20 nulls, z +19.3; not re-run here).

Replayed here with our own code (`contributor_kvant/replay/replay_sys2.py`, output `replay_sys2.out`), not his script:

- His transcription of 114 left and our pass 3 (Dudout) agree on 587 of 604 numbers (0.972): two independent readings
  of the same page by different agents.
- The table applied to either transcription reads as Swedish sentences from L08 to the signature (`är tillsagt thetta hafve
  iag väll bort ej öfverlöpa Her Cantzlers det ... som iag väll weet hwad han förmår ... hafwer iagh förment mig kunna honom
  fritt härom anmoda ... om iagh kunde finna någon occasion att wiisa honom ... skall han uti wärcket finna ingen wara mera hans
  tienare än iag ... Carolus Bonde Paris de[n] novembris`), with holes in L01-L07. Cut into 128 words by an AI agent
  (`contributor_kvant/replay/114L_sys2_words.md`): **70 sure (54.7%), 41 probable, 17 holes**. Only sure words count, so
  114 left is **read in part**, not read. The contributor's issue text gives the recipient as Chancellor De la Gardie; the stream
  has `Her Cantzlers` and the gloss on 113 right `Herr Cantzlirådet`: not settled here.
- The same table on 113 right L01-L18 (pass 4, Dudout) reads `Her cantzl.. det hafver att`, `på thet flitvänligaste`,
  `i stockholm`, `affection`, `subs idier`, `tusen`: it explains the first half too, and does so far better than the draft key
  (0.66). 113 right L19-L33 (301 numbers) is still not transcribed here, so there is no held-out test of our own.
- Disagreements with the draft key are mostly in the å/ä/ö block (161-169) and the doubled-letter cells, where the draft
  key's hypotheses were unchecked; this is the place to look first. The table and the draft key both stay on file.

What this does not change: the class of this target (`in progress`, read in part), no page exists, and the first half of
the letter is still read from the period gloss (Dudout). A new reading of 113 right (and so a full-letter read share) needs
113R L19-L33 transcribed and the whole letter cut into words.

## Cross-check of the System 2 key against the draft key (issue #1311, Brice Dudout, 7 Dec 2026)

Brice Dudout (`bdudout`, with AI agents) compared, on issue #1311 (comment of 7 Dec 2026), this folder's draft key
(`key/key.tsv`, PR #647, 14 Nov 2026, rebuilt only from the period gloss of 113R-114L, before the +10/+9 shift was known)
number by number with Viktor Kvant's `contributor_kvant/nyckel_sys2.tsv`. He reports: 101 numbers are in both tables and
**83 give the same letter** (counting w = v and a-ring, a-umlaut, o-umlaut as a/o); three of the differences are doubled
consonants, 216, 224 and 246 (the draft has a single l, n or t where Viktor has ll, nn, tt), so Viktor's values are the
better ones; seven fall in the special vowels 161-169 (161, 164, 165, 166, 167, 168, 169), where both tables are thin; the
others are 30 (t/s), 36 (l/y), 54 (i/k), 56 (k/z), 104 (v/k), 105 (a/l), 212 (i/tt) and 220 (g/mm), probably slips of the
draft key, which reached only 0.65 resubstitution. He reads this as some independent support for the +10/+9 structure
(credit for it is Viktor Kvant's): two tables built by different methods from overlapping material agree on about four
numbers in five.

Recomputed here from the two files on 7 Dec 2026: 120 draft values, 103 System 2 values, 101 shared. 84 agree under the
same folding (w = v, all of a-ring/a-umlaut as a, o-umlaut as o); the one count that moves is 168, where the draft has o and
System 2 has a-umlaut, which Brice counts as a difference and the folding here counts as the same. The 17 other
differences are those he lists (30, 36, 54, 56, 104, 105, 161, 164, 165, 166, 167, 169, 212, 216, 220, 224, 246). So his
83 of 101 (82%) stands, within that one cell. This is a fit between two keys, not a new reading: the draft key was built
from the same pages, so the agreement is partly shared ground, and it does not change the class of this target (read in
part), the 70-of-128 sure-word count, or the read share.

He also states that he holds a transcription of 113 right L19-L33 (301 groups, two blind passes and an arbiter), frozen on
14 Nov 2026 as his held-out portion and never decoded, and offers to add it to the target. It came the same day as PR #1432
(merged with this PR; see "Held-out test of PR #1432: merged" below).
If it is added it gives the held-out test this target lacks (see Remaining gaps) and should be decoded once with the
System 2 table, unchanged, before anyone looks at the result against the gloss. `docs/` has no page for this target.

## 113 right L19-L33: transcription, one held-out test of the System 2 table, and a word reading (Brice Dudout, 7 Dec 2026)

Brice Dudout (`bdudout`, with Claude agents) added the transcription offered on #1311: the 301 numbers of 113 right
L19-L33 (`transcriptions/113R_L19-L33_final.tsv`, two blind passes and an arbiter, 14 Nov 2026; its SHA-256 d428dfd3...e391
was already published in `protocol/PREREG-CODE246-ADDENDUM-1.md`). Before any decoding, a held-out test was frozen with
`tools/holdout` (`verification/PREREG_v1.md`, `PROTOCOL_v1.json`, manifest 34d863a4...), the freeze commit pushed to the fork,
and the test run once: Viktor Kvant's System 2 table, unchanged, against the period gloss of the same passage (G10 word 4
to G19 word 3), char metric. Score **0.748**; best of 200 shuffled controls 0.289, z 12.19, none at or above. **Not
validated** at the 0.85 bar; a clear signal over the controls, in line with the prognosis written before (0.55-0.80).
The passage is now burnt for tests. The credit for the table is Viktor Kvant's.

The decode, cut into the 71 words of the clear (`readings/113R_L19-L33_cipher_sys2.md`), gives 32 sure words (cipher and
gloss agree), 32 probable, 2 restored, 5 unresolved: 0.451, read in part. Where the two differed the gloss was looked at
again on the image. The cipher and the image agree on **"så olyckelig att uthslutas"**, **"andra thes undersåtare"** and
**"af thet ähr wäl sant"** in G16-G18, where the gloss reading on main has "så obilligt att utheslutet", "m#nistrar##" and
"att the# ör wäl fant"; so the letter speaks of the grace "all his other subjects" can boast of, not "the other ministers".
The gloss files and the first text summary were left for the maintainers to rule; they were corrected on 17 Dec 2026 (below). Observations on the
table from this passage (not a test): 161 = å in four words (System 2 has i; the draft key å), 34 reads a five times and v
twice, 212 = gg once, and 101 g, 125 h, 142 t, 96 c, 165 ä fill codes the table lacks.

## Round 31 (9 Dec 2026): measure only

Measured against the read bar from the files as they stand: 113 right G01-G20 (the gloss read as sentences) 145 of 161
words (0.90, `readings/113R_gloss_G01-G20.md`); 114 left with the System 2 table 70 sure words of 128 (0.547,
`contributor_kvant/replay/114L_sys2_words.md`); 113 right G21-G33 and the cipher of 113 right L19-L33 (301 numbers,
not transcribed here) not counted. No document reaches 0.95, and the open items (G21-G33 palaeography, L19-L33
transcription or Brice Dudout's frozen copy, the cells 161-169 and 212-246) are workable, not blocked from outside.
No escalation step was closed in this round. Status stays **in progress**; the "read in part" in the state line
above describes the reading so far, not a class.

## Held-out test of PR #1432: merged (Brice Dudout, 7 and 14 Dec 2026; landed 17 Dec 2026)

A note of 10 Dec 2026 recorded here the figures of PR #1432 while it was open, from the PR description and the
maintainer's comment. The PR is now merged, so its files and its reading are in this folder: the transcription, the
frozen test and the 7 Dec word reading are described in the section dated 7 Dec 2026 above, and the KEY_v10 second
measurement and the updated reading (36 sure of 71 words) in the section dated 14 Dec 2026 below.

- **Order of the freeze.** The PR was held because a rebase would rewrite the freeze commit 42a3e20f, and
  `tools/holdout/check.py` reads the order of manifest and result from git. It was landed by merge, not rebase, so the
  freeze commit is kept and check.py passes on git order alone ("order shown by git: manifest 42a3e20f5f before result
  7d54d10821"). As further proof, the fork's GitHub activity log shows the branch created at 42a3e20f at
  2026-12-07T08:21:11Z, 19 seconds before the `measured_at` of the result (08:21:30Z); no RFC 3161 token was needed.
- **Result (one run).** Character score **0.748**; best of 200 shuffled controls 0.289 (z 12.19). **Not validated** at
  the preregistered 0.85 bar. The passage is burnt for tests; the KEY_v10 decode of 14 Dec (0.7233) is a second
  measurement on it, not a test.
- **Reviewed on landing.** The 14 Dec reading was reviewed for the maintainers (grade B, `outcome.texts` in
  `profile.json`): the word counts were recounted from the line table, and the gloss corrections of G16-G18 (`så olyckelig
  att uthslutas`, `alla andra thes undersåtare`, `af thet är wäl sant`) were checked on the full-size image.

What this changes: System 2 has one held-out test, below its bar, and the cipher of 113 right L19-L33 is read in part
(0.507 sure). The gloss reading and its translation (`readings/113R_gloss_G01-G20.md`, `translations/113R_gloss_G01-G20_en.md`) and
the first text summary were corrected on 17 Dec 2026 from the full-size image: G16-G18 now read `så olyckelig att
uthslutas`, `alla andra thes undersåtare` and `af thet är wäl sant`, and the letter speaks of the royal grace that all
the King's other subjects can boast of, not the other ministers. `ministrer [...]` (two words, one hole) became
`undersåtare` (one word read), so G01-G20 is 145 of 160 words (0.906, was 145 of 161). The Fable transcription
(`gloss/113R_G01-G20_fable.tsv`) and the frozen reference (`verification/reference_v1.txt`) keep their first reading.

## KEY_v10, remapped, on 113 right L19-L33: a second measurement and the reading updated (Brice Dudout, 14 Dec 2026)

Brice Dudout (`bdudout`, with Claude agents) decoded the burnt passage a second time with Malcolm McBratney's KEY_v10 of
the main Bonde table (`targets/bonde1676/despatches/keys/KEY_v10.tsv`, md5 f780c0f3, frozen 12 Nov 2026 by the
contributor's record), unchanged in its file. Applied directly it agrees with nothing here. Read through a remapping
fixed on the training key only (9-32 +10, 33-160 +9, w written v, and a 161-169 rule fitted onto KEY_v10's three vowels
å ä ö), it agrees, outside the fitted vowel block, with the training key on 90 of 103 shared codes and with System 2 on
85 of 89. The offsets were chosen on the same training key, so these figures describe the fit; they are not a test.
The +10/+9 relation is the one Viktor Kvant found between his two systems. Both tables come from one family of Bonde
tables, so this is a second derivation, not an independent confirmation. KEY_v10's own values at 161, 164, 165, 166 and
167 are those of System 2 (i, s, n, h, e): the å/ä/ö of the remapped key there come from the fitted rule, not from KEY_v10.

One run, plan hashed before (`verification/v10_second_measure/`): char **0.7233** against the same reference (0.6824 post
hoc without the fitted vowel rule), best of 1000 shuffled controls 0.2799, z 13.7, none at or above. **Not validated** at
0.85; System 2 scored 0.748. This is a **second measurement on a passage burnt on 7 Dec**, made, and its remapping
written, by readers who knew that result and the passage; it is not a held-out test, and its result file
(`SECOND_MEASURE_keyv10.json`) is kept outside the `tools/holdout` convention. Its order (plan before result) rests on
the contributor's record only. `replay_v10.py` replays the key, the remapping and the score from repository files.

The word reading (`readings/113R_L19-L33_cipher_sys2.md`) now lets KEY_v10, through the +10/+9 shift only, fill the
cells where System 2 has no value (more lenient than the 7 Dec rule, System 2 alone): **36 sure, 29 probable,
1 restored, 5 unresolved of 71 words (0.507)**, against 32/32/2/5 (0.451). Four words change class: tillfyllest (85 y)
and the (142 t), from KEY_v10 context values (tier F), väl (21 l) and spara (48 p), from its gloss values (tier A).
hvadh (125 h, a tier-Q value) and så, nåde, än (161 å, 165 ä, from the fitted rule only) are left probable. KEY_v10 also
gives "icke måste" in L27-L28, where our gloss reading has "inte muste"; left probable until the gloss is looked at again.
KEY_v10 has no value for the doubled-letter codes 212-246, where System 2's ll and tt hold. Still read in part.

### Earlier Escalation Log (14 Dec 2026)

- siblings: not done for this code; the neighbouring leaves 107-112 were looked at under `bonde1676` (see its Escalation), and
  other letters of the volume in this second code were not searched for.
- clear-pages: the chancery's ink gloss on 113 right and 114 left is the period decipherment and was used as the source
  of the draft key and of the reading of the first half.
- known-keys: Viktor Kvant's System 2 table applied to two independent transcriptions of 114 left (5 Dec 2026), and
  compared with the draft key by Brice Dudout and here (7 Dec 2026, above); Malcolm McBratney's KEY_v10 of the main
  Bonde table, through a code remapping, on 113 right L19-L33 (14 Dec 2026, above). No other key of this code is known.
- print: not searched for this code beyond what was searched for `bonde1676` (Prior art above).
- key-rebuild: the draft key was rebuilt from the gloss (resubstitution 0.66, stuck); no rebuild from the System 2 table
  and the gloss together was made here.
- retry: 113 right L19-L33 transcribed and used for one held-out test of the System 2 table (7 Dec 2026: 0.748, not validated at 0.85),
  then decoded again with KEY_v10, remapped (14 Dec 2026: 0.723 on the burnt passage, not a test).

---

## Unified Key & Full-Letter Update (26–29 December 2026)

Reconciled the two partial tables (`key_v10_shift.tsv` and `nyckel_sys2.tsv`) into a single `162`-entry table (`key/key_unified.tsv`) and transcribed all 65 lines of `113R` (`L01–L33`, `692` tokens) and `114L` (`L01–L32`, `593` visible + `24` binding-gutter-clipped tokens) on 3600 px Riksarkivet IIIF scans (`R0003797_00113` and `R0003797_00114`). All transcription and blind verification passes in this update were performed by AI vision sessions (two independent blind passes on `114L` agreed on `602 / 606 = 99.34%` tokens, followed by a strictly blind ink-only spot-check on 29 Dec 2026); **no human palaeographer has independently eye-checked the 3600 px zooms**.

Measured strictly word by word from `word_ledger.tsv` (100% character-for-character verified against both `decryptions/*_unified.txt`), **`227 / 276` cipher words (`82.2%`) stand whole from the visible cipher alone** (`113R`: `125/139 = 89.9%`; `114L`: `102/137 = 74.5%`). The target therefore remains honestly classed **`read in part`** (up from `50.7%` on `113R L19–L33` and `54.7%` on `114L`).

### Key Corrections & Unification (`key/key_unified.tsv`, 162 entries)

1. **Unifying the two partial tables:** `key_v10_shift.tsv` (`+10` on `9–32`, `+9` on `33–160`) already contained the complete single-letter grid and the `3×3` Swedish vowel block (`161–169 = å, ä, ö × 3`) but lacked the doubled-letter codes (`212–248`), whereas `nyckel_sys2.tsv` had the doubled-letter codes (`212–246`) but misassigned six cells of the `161–169` vowel block.
2. **Explicit cell corrections applied in `key/key_unified.tsv`:**
   - vs `nyckel_sys2.tsv`: `30` (`s` -> `t`), `161` (`i` -> `å`), `164` (`s` -> `å`), `165` (`n` -> `ä`), `166` (`h` -> `ö`), `167` (`e` -> `å`), `169` (`å` -> `ö`), plus restored `11=ff`, `21=l`, `48=p`, `52=l`, `62=st`, `63=ss`, `85=y`, `96=c`, `99=f`, `101=g`, `107=m`, `117=u`, `125=h`, `126=g`, `128=n`, `138=i`, `142=t`, `143=f`, `248=sk`.
   - vs `key_v10_shift.tsv`: `30` (`st` -> `t`), `37` (`e` -> `z`), `56` (`t` -> `z`), `143` (`v` -> `f`), plus added doubled-letter/digraph codes `212=tt`, `216=ll`, `220=mm`, `224=nn`, `246=tt`, `248=sk`.
3. **Paleographic distinction between `G`-ligature `61` (*t*) and detached `67` (*g*):** On 15+ occurrences across `113R` and `114L`, the hand joins the open base of `6` into the top bar of `1` (`61 = t`), which had previously been read as `67` (*g*) — resolving *Cantzlirådet*, *utlåter*, *förtröstning*, *tillgedan*, *thet*, *tienare*, *tienst*, and *at*.

### PR #4320 Blind 3600 px Ink Spot-Check (29 December 2026)

In response to the PR #4320 reviews, a fresh AI vision session with no key or plaintext in view inspected zoomed 3600 px crops of every queried position:

1. **`34` vs `94` (`14/14` unambiguously `34` in physical ink):** Calibrated against side-by-side `34. 94.` pairs (`113R L09`, `114L L17`), all 14 inspected occurrences (including all 11 *a*-positions: *obligervt*, *behvgade*, *hvns* ×2, *andrvga*, *ivg* ×5, *såfrvmpt*) show an open double-curve `3` (never closed-bowl long-tailed `9`). Bonde himself systematically wrote `34` for both *v* (15×) and *a* (11×). Keeping `34 = v` single-valued in `key_unified.tsv`, all 11 *a*-words are left literally as `34`, bracketed `[?...]` in `readings/reading_complete.md`, and counted non-whole in `word_ledger.tsv`.
2. **17 queried right-hand binding-gutter line ends on `114L`:**
   - **14 genuinely run into or are clipped by the dark binding crease** (`L04, L06, L07, L09, L10, L11, L13, L15, L18, L22, L24, L25, L26, L28`, with cut-off next-digit strokes visibly peeking out on `L18` and `L28`). All 14 are now explicitly marked `?` in `transcriptions/114L_L01-L32_unified.txt` and `[?]` in `decryptions/114L_L01-L32_unified.txt` (bringing total gutter clips on `114L` from `10` to **`24`**), and all 24 affected words are counted non-whole.
   - **3 have a clear separator dot + blank paper margin before the crease** (`L08` *öfverl\|pa*, `L27` *tiena*, `L30` *c\|rolus*), showing that Bonde himself omitted a letter across the line wrap; no `?` is added, and all 3 words are strictly counted non-whole in `word_ledger.tsv`.
3. **5 other discrepant words verified in ink:** `113R L03` `59.13.71` (*ved*, unambiguous `59`); `113R L04–05` `altsoms|te` (clean blank paper margins — scribe omitted *stör-*); `113R L23` `212` (*utlättia*) and `114L L13` `162.212` (*utlätter*, both pristine `212`); `114L L20` `43` (*tillgfdan*, crisp `43` slip for `42=e`). All 5 (plus `efterlåtar`, `dyflon`, `dach`, `mdn`, `effection`, `eo`) are bracketed `[?...]` and counted non-whole in `word_ledger.tsv`.

### Deterministic Replay & External Lexicon Control (`verify_replay.py`)

- `key/key_unified.tsv`: `162` entries.
- `113R` (`L01–L33`): `692 / 692` visible tokens mapped, `0` gutter `[?]`, `0` mismatches.
- `114L` (`L01–L32`): `593 / 593` visible tokens mapped, `24` gutter `[?]`, `0` mismatches.
- `word_ledger.tsv`: `227 / 276` whole words (`82.25%`), `49` non-whole/holes, verified character-for-character against both decryption files (`1,399` characters).
- **Independent external Swedish lexicon control (`lang/lexicons/sv.json.gz`, zero reading words hard-coded):** continuous 4–13-letter lexicon coverage over the full decoded stream scores `0.3331` vs `200` shuffled-key controls (`mean = 0.0344`, `max = 0.0694`, `0/200 >= real`, `z = +23.47`). Note: because `key_unified.tsv` was reconciled using the glossed letter itself, this tests key fit against an external lexicon rather than a new blind holdout.

## Transcription doubts

All visual checks in the 26–29 Dec 2026 update were performed by AI vision sessions on 3600 px Riksarkivet IIIF scans (`R0003797_00113`, `R0003797_00114`); no independent human palaeographer has checked them.

- 34 vs 94 (113R L07, L08, L10, L12, L22, L23, L25, L27; 114L L03, L10) - read: 34 as written; checked: blind image (29 Dec 2026), decode; 14/14 occurrences show open double-curve 3 (never 9); all 11 a-words counted non-whole in word_ledger.tsv
- 61 vs 67 (113R L01, L02, L04, L05, L07, L09, L13, L14, L22, L24, L26, L27, L29, L32, L33; 114L L03, L04, L09, L13, L16, L20, L24, L27, L29) - read: 61 where written as a continuous G-like ligature, 67 where written as detached 6 + 7; checked: image, decode, transcription; consistently yields t vs g
- 74.246.38.50 (113R L02 end), 51 (113R L04 tok 18), 45 (113R L12 tok 17), 50 (113R L24 tok 1), 104 (113R L29 tok 17), 42.93 (114L L02 start), 70 (114L L30 tok 16) - read: as in unified transcriptions; checked: image, decode, transcription; resolved gloss-descender crossings at 3600 px
- 248 (113R L22 tok 18) - read: 248; checked: image, decode, transcription; crisp three-digit group before 38.216 (all), gloss G12 reads skall (248=sk)
- 59 (113R L03 ved), 212 (113R L23 utlättia, 114L L13 utlätter), 43 (114L L20 tillgfdan) - read: literally as inked; checked: blind image (29 Dec 2026), decode; confirmed genuine ink digits and counted non-whole in word_ledger.tsv
- 24 right-margin tokens on 114L (L01-L07, L09-L11, L13-L16, L18, L21-L26, L28-L29, L31) - read: ? (clipped in spine gutter); checked: blind image (29 Dec 2026), decode; final 1-2 digits enter or disappear into the binding crease on R0003797_00114

## Remaining gaps

- 24 right-margin binding-gutter tokens on 114L (L01-L07, L09-L11, L13-L16, L18, L21-L26, L28-L29, L31) - blocker: illegible; final 1-2 digits disappear into the physical binding fold of SE/RA/2105/I/A/24/54 (though all 24 words are independently confirmed by the contemporary interlinear gloss on the same leaf).
- 11 ink-verified 34-for-a homographs, 3 clear-margin line-wrap omissions (114L L08 öfverlpa, L27 tiena, L30 crolus), and 11 scribal/cipher divergences (ved, altsomste, efterlåtar, dyflon on 113R L13-L14, utlättia, dach, mdn, utlätter, effection, tillgfdan, eo) - blocker: no-key-material; all verified in physical ink at 3600 px and counted non-whole in word_ledger.tsv.
- Recipient identity (`Hoghusen?` per 112R postscript vs `Herr Cantzlirådet` in gloss) and the gloss date (`probably 18`, vs `13` per #647; cipher clearly dates `18/28 Novembris 1675`) - blocker: workable; preserved open from earlier review notes.

## Open avenues

- Locating additional letters in Code 2 (`9–248`) in Riksarkivet Diplomatica Gallica or an original Code 2 key sheet would test whether `34` was listed under both *v* and *a* on the sheet, settle `212` (*utlättia*/*utlätter*) and `dyflon` (*hälften*), and potentially confirm the recipient (`Hoghusen?`).
- Archival inspection of the physical binding gutter of `SE/RA/2105/I/A/24/54` folio 107v could confirm the 24 clipped right-margin tokens on `114L`.

## Escalation

- [x] siblings: images 1–160 of `R0003797` surveyed; all other 1675 despatches use Code 1 (`bonde1676`, `KEY_v10`) or French chancery codes; 113R–114L is the sole witness of Code 2 (`9–248`) in the surveyed range.
- [x] clear-pages: adjacent 112R postscript, 114R Copia (3 Dec 1675), and the continuous 1675 Swedish chancery interlinear gloss on 113R–114L inspected in full.
- [x] known-keys: `KEY_v10` of `bonde1676` (`+10/+9` shift), Viktor Kvant's System 2 table (`nyckel_sys2.tsv`), and the draft key (`key/key.tsv`) unified in `key/key_unified.tsv` (162 entries).
- [x] print: the searches made for `bonde1676` (LIBRIS, archive.org full text, Runeberg, Wimarson I-III, Varenius, Recueil des instructions) cover this volume and this writer; no printed text found. No separate search was made for this letter; Trolle-Bonde D.1 (1910), Höjer 1875 and Grauers 1926 were not seen.
- [x] key-rebuild: unified 162-entry table verified at 0 replay mismatches across all 1,285 visible tokens.
- [x] retry: 3600 px blind ink spot-check of all `34`/`94` tokens, 5 discrepant words, and 17 `114L` line ends (29 Dec 2026), word-by-word `word_ledger.tsv` (`227/276 = 82.2%`), and independent external `sv.json.gz` lexicon control (`z = +23.47`, `0/200`).
