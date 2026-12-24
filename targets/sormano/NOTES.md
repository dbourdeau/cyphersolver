# Sormano and de Vaulx to François I, Ferrara, February 1529

Status: in progress (12 Nov 2026: no. 63 from f. 115r l. 28 and no. 65's doubtful words re-read sign by sign by Brice Dudout; no. 63 ff. 115-116 read in part, 94.5% of words in the re-read stretch, under the bar). Read in part.

23 Oct 2026, re-read (batch b23, Claude Opus 5.5, REREAD_BRIEF): **no. 66 now reads** (`no66_reading.md`,
`no66_en.md`, log `no66_reread_log.md`, `no66_corrections.tsv`). Every cipher stretch of ff. 121r-122r was re-read sign
by sign on the IIIF master (the same 8.6k-px master as `raw/`; no better image exists, but the signs are legible at
1-1.8x). The old f. 121r strings were misreadings; f. 121v L21-43 and f. 122r had never been transcribed. Values that
hold across no. 66: the crossbarred long-s is a **null** (~20 places, as on f. 123r; KEY.md's "= e" to recheck), a
looped b-shaped sign = **rr** (*ridure*, *Ferara*, *l'errore*), a looped Ʒ = **z**; code sign ⊬7 read *Papa* (four
contexts) and a curled saltire *?Imperatore* (one), both flagged. Score 0.316 -> 0.753 (HOLES=1 0.989). No. 63
ff. 115-116: f. 115r lines 1-27 re-read (`no63_reading.md`, partial; `no63_reread_log.md`); the rest not reached,
so it stays decoded, not read. fraction_read 0.5 -> 0.64 (estimated from xml/ glyph counts).

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): **read in part**. No. 65
reads as Italian sentences (`n65_reading.md`, continuous reading) and the three runs of no. 63 f. 123r read glyph by
glyph. **Decoded, not read**: no. 66's own cipher stretches (letter strings that mostly make no words; their content is
known from the twin no. 65) and no. 63 ff. 115-116, whose cipher is read only in patches. About half the cipher glyphs are in text that
reads (estimated from `xml/`).

BnF français 3096, nos. 63, 65 and 66 (Gallica `btv1b9060015d`). The letters
concern Ferrara's defection from France before the Peace of Cambrai.

**One entry for one cipher (merged 14 Oct 2026, one-key rule).** The same three letters in the same key were also
the target `sormano1529`, Arya Sanketbhai Patel's work (PR #2, 18 Sept 2026), with its own profile, page and
outcome (read in part, 0.05, against this folder's "read"). They are now one entry: this folder, this profile and
`docs/sormano.html`. His folder moved to `targets/sormano/arya/` unchanged (NOTES, scripts, `key_lasry.tsv`,
`ct/`, `src/`), and `docs/sormano1529.html` is a stub pointing here. What his work adds is credited to him in the
profile and on the page: the third sheet of no. 63 (f. 123, numbered "3", dated *penultimo de Febraro* = 27 Feb
1529, signed Sormano and Joachin), the identification of "Ioachin" as Gian Gioacchino de Passano, seigneur de Vaux,
no. 64 having no cipher, the "de Venetiani" gloss on f. 116v, the f. 124 margin crib, an independent derivation of
22 key values (20 agree with Lasry's table) and the record of eight failed ciphertext-only methods on the microfilm.
The reconciled outcome is below (## Outcome, reconciled).

## Leaves and controls

| item | leaf / Gallica view | date | state |
|---|---|---|---|
| no. 62 | f. 113 / view 117 | 22 March 1529 | cipher with contemporary interlinear decipherment; key control |
| no. 63 | ff. 115–116, 123 / views 119–121, 127 | 27 February 1529 (*penultimo*, on f. 123r) | target; ff. 115–116 read in patches, see `n63_reading.md`; the third sheet f. 123r, bound out of order (arya/NOTES.md §1), read 14 Oct 2026, see `n63_f123r_reading.md` |
| no. 65 | ff. 119–120 / views 123–124 | 23 February 1529 | target; read, see `n65_reading.md` / `n65_transcription.md` |
| no. 66 | ff. 121–122 / views 125–127 | 23 February 1529 | target; docketed `duplicata`; read, see `n66_reading.md` |
| no. 67 | f. 124 | 1529 | Sormano's `Doppio`, cipher with decipherment; second control |

## What nos. 65 and 66 are

**No. 66 is docketed `duplicata` and is the duplicate of no. 65.** No. 63 opens
*"Il xxIII del p[rese]nte per n[ost]re **duplicate l[ette]re** a v[ost]ra M[aes]ta
al lungo scriuessimo ciò che haueuamo negociato con questo S[ignor] Duca"* —
that is, nos. 65 and 66 are the pair sent on 23 February, and no. 63 is the
follow-up written a few days later. Both bear *Da Ferrara alli 23 Febraro 1529*.

The two are **independently drafted, not literal copies, and — decisively —
they encipher different passages.** Where no. 65 puts a sentence in cipher,
no. 66 very often writes it out in clear, and the reverse. The pair is
therefore its own crib: aligning them recovers most of the text without
decipherment at all, and checks the decipherment where it is needed.

Worked example, the same moment in the audience:

| no. 65, f. 119r L5 (cipher, deciphered) | no. 66, f. 121r L6–7 (clear) |
|---|---|
| *maiesta, fato la reuerentia a madama Rainea et al signor don Hercole* | *fatta che hebbimo la reuerentia a Madama Rainea et al s[ignor] Don Hercole* |
| *…conforto… suadesimo… instantemente esortasimo et pregasimo sua signoria…* | *suadessemo confortassemo et instantementi essortassemo et pregassemo…* |

This is an independent confirmation of the decipherment: the plaintext read out
of no. 65's cipher is the text no. 66 writes in the clear hand.

## Cipher and key

One continuous homophonic substitution alphabet, special signs for `cc` and
`ll`, no transposition. George Lasry reconstructed the key in 2023 (Tomokiyo,
Cryptiana); `key_lasry3.png` is the published table and `KEY.md` the local
transcription. The hand and symbol repertoire of nos. 63, 65 and 66 are the
same as the control no. 62, so the key applies to all three — the "verify
first" step is satisfied.

Three corrections were established on the leaves and are recorded in `KEY.md`:
the fourth `e` homophone is a **crossbarred long-s** (not `f`; `f` is the
double `ſſ`); there is a **null**, a tall looped sign absent from Lasry's
table; and the **large double circle `◎` is a nomenclator for DUCA**, distinct
from the dotted circle `⊙`, which is an ordinary `i`. The first two are proved
against the glossed ground truth on f. 113r; the third resolves every context
in which the sign occurs (`con questo ◎`, `fusimo col deto ◎`, `andai dal
deto ◎`).

## Codicological note

No. 63 breaks off in mid-sentence at the foot of f. 116v (*"difficilmente
crederemo …"*). The facing leaf f. 117 is a different paper in another hand and
wholly unciphered, so the continuation of no. 63 is not there; the end of the
letter, and its date, still have to be located. `pages.json` covers only the
four sides ff. 115r–116v for no. 63.

**Superseded (14 Oct 2026):** the end is f. 123r, bound out of order after the duplicate, numbered "3" at the
foot and dated *penultimo de Febraro* 1529 (found by Patel, `arya/NOTES.md` §1); its cipher is read in
`n63_f123r_reading.md`. The image is canvas 127 (`raw/full127.jpg` in the main checkout, right half).

## Files

`n65_transcription.md` / `n66_transcription.md` — line-by-line transcriptions.
`n65_reading.md` / `n66_reading.md` — continuous readings. The no. 65
transcription and the no. 65 reading were made independently and in parallel;
they agree on the substantive lines and on the null and the `◎` nomenclator,
which is worth more than either alone. `FINDINGS.md` — results and how each
was proved. `AGENT_BRIEF.md` — crop route and output conventions.
Tooling: `extract.py` (glyph inventory), `cluster.py` (k=340, deterministic, so
`labels.py` survives a rebuild), `wstrip.py` / `gmont.py` / `chunk.py`
(reading images at three magnifications), `classify.py` + `pdec.py` (a ~77%
k-NN draft, a scaffold only), `tmatch.py` (find one glyph everywhere in
context — this is what exposed the null). Raw Gallica pages are not tracked.

## Next step

No. 65 is transcribed throughout; its remaining uncertain patches (chiefly
f. 119v L25–37 and f. 120r L01–L19) should be settled against no. 66, where
much of that matter stands in clear. Then no. 63, the longest and most heavily
enciphered of the three, including its final leaf f. 123 (found in the sormano1529 work, bound out of order).

## Outcome disagreement with sormano1529 (22 Sept 2026, site review)

This target and `targets/sormano1529/` cover the same three letters (nos. 63, 65, 66). This profile says class read, fraction
unknown; `targets/sormano1529/profile.json` says read in part, 0.05. The two records should be reconciled into one outcome
the next time either is worked; not reclassified in the review, by decision.

**Resolved 14 Oct 2026:** merged into this entry; see the head of this file and ## Outcome, reconciled.

## Glyph-level XML (24 Sept 2026, pilot for George Lasry)

`xml/no63.xml`, `xml/no65.xml`, `xml/no66.xml`, made by `python tools/transcription_xml.py sormano` from the
`n6x_transcription.md` files: one `<g>` per cipher glyph (3,131 / 3,888 / 1,249), in `<page>`, `<line>` and `<w>`,
with `cert="low"` wherever the Markdown has `{..}` or `(?)`, `type="null"` for (ɦ)/(ﬀ), `type="code"` for ◎ = DUCA,
and `<gap>` for unread stretches. The Markdown records decoded letters, not sign labels, so the XML has readings and
certainty but no sign identity. It has no coordinates either: no bounding boxes were stored.

## Outcome, reconciled (14 Oct 2026)

The two old profiles disagreed (this one "read", fraction unknown; sormano1529 "read in part", 0.05 estimated).
From the evidence in both folders, judged per document:

- **No. 65** (ff. 119–120): read. Transcribed throughout (`n65_transcription.md`, 3,888 glyphs in `xml/no65.xml`,
  205 marked low-certainty, no unread stretch); about a dozen words stay (?) or in braces (foot of f. 119r, foot
  of f. 119v, f. 120r run).
- **No. 66** (ff. 121–122): read; 1,249 glyphs in `xml/no66.xml`, 12 short unread stretches; the clear twin of
  no. 65 controls most of it.
- **No. 63** (ff. 115–116, 123): read in part. On ff. 115–116 the clear text and the shorter cipher runs are read
  but the long runs of ff. 115v–116r only in patches (252 unread stretches in `xml/no63.xml`; their length was not
  recorded, so no token fraction can be measured). The third sheet f. 123r, found by Patel, was deciphered on
  14 Oct 2026 with the same key (`n63_f123r_reading.md`): about 386 of 389 cipher glyphs give Italian, three signs
  before *ricaduto* do not. It ends the letter on Naples and the captaincy, and its postscript reports letters from
  Rome of the 18th: the Pope has relapsed, *sensa speransa di salute*, and the French cardinals should make ready
  for a conclave (Clement VII's illness of early 1529).

So the entry is **read in part** (no. 63 is not read in full), method read with known key (Lasry's key for the
volume, verified on the glossed no. 62 and on no. 67). `fraction_read` stays unknown: the transcriptions record
decoded letters with unread stretches of unrecorded length, not sign counts. Patel's 0.05 was an estimate made
before the transcription here existed.

Point to recheck: on f. 123r the crossbarred long-s behaves as a null three times (*q(f)uello*, *qu(f)elli*,
*pa(f)pa*), where KEY.md, from the f. 113r gloss, makes it a fourth *e*. The f. 123r reading drops it; KEY.md is
not changed until the sign is compared on the two leaves.

## Remaining gaps
- no. 63 f. 115r from line 28 to f. 116v, 25 unresolved groups (e.g. the reason of the duke of Calabria's claim, il marchese di Mantoa, mantener gli [?] oficio) and look-alike letters chosen by sense - blocker: illegible; the hand leaves T/b, pi/e, Y/y open (dudout/DOUTES.md). After the blind sheets of 24-25 Nov 2026: 752 of 841 cipher words sure (89.4%), under the 95% bar (sure words only); 95.24% sure or probable
- code signs R and I of no. 63 (probably Fiorentini and Imperatore) read from sense alone, not added to the key - blocker: open-codes
- no. 63 f. 115r page lines 2-23: 139 of 149 cipher words sure (93.3%; `verification_kubafracek/reading_f115r.md`, 23 Dec 2026, replaces `no63_reading.md`); the group *t u n* before *oltra ne excluse* is open - blocker: illegible; the signs are clear but give no word
- no human has compared the sign files of the 12 Nov re-reads with the images - blocker: needs-physical-access
- no. 63 f. 123r, three signs before "ricaduto" (V 7 4 = a e i, no word) - blocker: illegible; read as written they give no word, and context alone is not used to fill them

Closed (23 Dec 2026): the looped b-sign is two signs, a small plain B = rr and a large ornate B = z (last section; seen on ff. 115v, 116r and 123r by the review of PR #3446).

Closed (taken out of the open list, 23 Oct 2026): no. 66's own cipher stretches - closed 23 Oct 2026: read (no66_reading.md); two code signs ([Papa], [?Imperatore]) identified from context only

## Escalation
- [x] siblings: nos. 62 and 67 (glossed) used as key controls; nos. 65/66 crib each other; no. 64 has no cipher; f. 123 found to be no. 63's third sheet (Patel) and deciphered
- [x] clear-pages: interlinear decipherment f. 113 and marginal decipherment f. 124 aligned; f. 116v "de Venetiani" gloss noted
- [x] known-keys: Lasry's 2023 key (Tomokiyo, francis.htm) applied; the Langeac-Passano Venice cipher of fr. 3000 f. 74 compared and is a different cipher
- [x] print: Molini, Documenti di storia italiana II, does not print nos. 63, 65, 66 (Patel); Tomokiyo lists them without decipherment; fr. 2974 f. 94 (Molini's printed decipherment of Sormano's 13 April letter) not digitised, and no longer needed for the key
- [x] key-rebuild: the null, the duca sign and four letter forms added to Lasry's table (KEY.md); Patel's independent 22 values agree on 20
- [x] retry: 23 Oct 2026, IIIF full-resolution master tested (same as raw/); no. 66 re-read sign by sign and read, new values null/rr/z; no. 63 f. 115r lines 1-27 re-read, the rest not yet

## 12 Nov 2026 — no. 63 f. 115r (line 28)-116v re-read (Brice Dudout, Claude Opus 5.5)

Integration check (12 Nov 2026): an English translation of the re-read stretch was added (`dudout/no63_reread_en.md`, ours, not the contributor's); the measures and counts in `dudout/` reproduce (0.919 and 0.990; shuffled-text controls 0.853 and 0.901, so the honest margin is against the shuffles); a decode of the first lines of the sign file gives Italian. By the README rule on words the stretch is 94.5% sure or probable (88.4% sure only), under the 95% bar: no. 63 ff. 115-116 is read in part, not read. The state recorded below as "left to the maintainer" is settled that way. The sign files were made line by line with the key in mind (declared) and were not compared with the images by the project.

The first remaining gap was worked in `dudout/`. Every cipher sign from f. 115r line 28 to the foot of f. 116v was
transcribed on Gallica views 119-121, and the transcription was frozen by SHA-256 before decoding with Lasry's key
and no. 66's values. One pre-registered measure on the stretch (3787 cipher-sign tokens, the matignon1586c3 rule,
lexicon it-cinquecento) gave 0.919, against 0.717 for `n63_transcription.md`; all 400 controls fell below (shuffled
text max 0.853). The continuous reading, `dudout/no63_reading_reread.md`, has 88.4% of cipher words sure only (743 of 841; 94.5% with the 52 probable) and 97.3% of cipher letters sure + probable (89.0% sure only), with 25 groups unresolved.

Points to check:
- The curled saltire is *Venetiani* (f. 116v gloss).
- Я and Ф are probably *Fiorentini* and *Imperatore*, from sense only.
- The looped b-sign reads z in this stretch (Abruzzo, importanza, sicurezza), against rr in no. 66.

The no. 65 gap was not attempted in that pass. The state of no. 63: read in part (see the integration check above).

## 12 Nov 2026 — no. 65 gaps re-read (Brice Dudout, Claude Opus 5.5)

The cipher runs left open in `n65_reading.md` (foot of f. 119r, foot of f. 119v, f. 120r) were re-read sign by sign
on Gallica views 123-124 in `dudout/`, frozen before decoding, and measured once (1904 cipher-sign tokens): 0.990
against 0.874 for `n65_transcription.md`, all 400 controls below (shuffled text max 0.901). `dudout/no65_reading_reread.md`
has 99.3% of the cipher words sure or probable and no unresolved word. The looped b-sign reads rr twice (Ferrara,
arrivò) and z once (contenteza) in these lines. No. 65 was already read (0.993); it stays read.

## 24 Nov 2026 - no. 63, blind sign sheet (Brice Dudout, with Claude), `dudout/sign_check/`
Seven doubtful signs of the re-read stretch (f. 115r l. 28 - f. 116v) were put to Brice Dudout as a blind sheet. The
rule was hashed before the thumbnails, and the controls passed 3/3.

- **Five words become sure:** meter, rendera, lega (not lesa), oficio and deposition.
- **Italic n = e.** The reader remarked that the italic n and the n with inward tail are one form. That was adopted
  (italic n = e; pi alone carries n), which reads "in compagna et per eser qui" (probable).
- **Count.** Of 841 cipher words: sure 743 -> 748, probable 52 -> 48, unresolved 25 -> 24. Sure or probable
  94.5% -> 94.6%, so still under the 95% bar and no. 63 ff. 115-116 stays read in part.
- **Files.** `dudout/no63_signs_2411.txt` and `dudout/no63_reading_2411.md`; the frozen 12 Nov files are unchanged.
  No image is committed (Gallica).

## 24 Nov 2026 (late) - no. 63, blind sign sheet 2411-95 (Brice Dudout, with Claude), `dudout/sign_check/`
Three unread groups that hinged on a single pi / italic-n sign were put to Brice Dudout as a second blind sheet (rule
hashed before anything was shown; controls 3/3). All three are the italic n (e): *et*, *e* (sure) and *egli° era*
(probable, word cut by sense). Of 841 cipher words: sure 748 -> 750, probable 48 -> 49, unresolved 24 -> 21; sure or
probable 94.6% -> 95.01%. This is at the 95% line by 0.05 word only, it is 94.99% with a stricter tokenisation (839
words) and 89.2% on sure words alone, so we do not claim it as exceeded and leave the state to the maintainer.
Files: `dudout/no63_signs_2411_95.txt`, `dudout/no63_reading_2411_95.md`. No image is committed (Gallica).

## 25 Nov 2026 - no. 63, blind sign sheet 2411-95b (Brice Dudout, with Claude), `dudout/sign_check/`
Two single-sign doubts whose form can be seen on the image were put to Brice Dudout as a third blind sheet (rule hashed
before the thumbnails; controls 3/3): the looped B (z) gives *diligenza* (was diligen[tia]) and the barred looped delta
(o) gives *serviva o al tirar Papa in lega* (was unread), both sure. Of 841 cipher words: sure 750 -> 752, restored
9 -> 8, unresolved 21 -> 20; sure or probable 95.01% -> 95.24% (801/841, margin 2.05 words), and 95.23% (799/839) with
our stricter tokenisation, so the line is reached on both counts. Sure words alone: 89.4%. The state is left to the
maintainer. Files: `dudout/no63_signs_2411_95b.txt`, `dudout/no63_reading_2411_95b.md`. No image is committed (Gallica).

## 23 Dec 2026 - no. 63 f. 115r lines 1-27 transcribed and read; the looped b-sign is two signs (KubaFracek, with Claude)

Work of Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). Files in
`verification_kubafracek/`. No human palaeographer has checked it.

**Transcription.** All cipher signs of f. 115r page lines 2-27 (887 signs, Gallica view 119) were written down by shape
before any transcription, reading or note of this folder was opened; only Lasry's key image, the page list, the fetch
scripts, the titles of the earlier pull requests and a task note naming the look-alike pairs had been seen. `blind_transcription.txt` has SHA-256
`831bd32e6ff9062f0882c51c9fab89d28c4b32e2d53d20091c2a143876ffb893`. That it came first rests on our own record. Lines are
counted on the page: the "line 28" of the earlier notes (*-solverse*) is page line 24, so the open stretch is page lines
2-23 (750 signs), and lines 24-27 (137 signs) overlap `dudout/`.

**Overlap with `dudout/no63_signs_2411_95b.txt`, page lines 24-27.** 124 of 133 signs agree (nulls left out; his z and s
counted as one class). Of the nine others, on the image: 4 not Y, U not 1, italic n not p (*de vostra*, not *di*), italic n
not gamma, one looped f sign twice where he has the other f sign, and an italic n he leaves out (*provisione*). Two are
blotted and stay open: a V or round u in *difficulta*, and a T written over another sign in *vostra*. Only *de* / *di*
and the last letter of *provisione* touch the text, and his reading already prints *provisione*.

**Reading.** Key unchanged. 149 cipher words: 139 sure (93.3%), 8 probable, 1 restored, 1 group unread
(`reading_words.tsv`, `reading_f115r.md` with an English translation). The gaps of `no63_reading.md` close as follows:
- *l'habia mo[s]tro [...] non si voler* is **l'habiamo trovata non si voler** (we found him unwilling);
- *dovesi [...] ben risoluta* is **dovesi o fosi ben risoluta** (word cut probable);
- *da questa [...] exclusion* is **da questa mo exclusion** (probable);
- before *excluse* the signs give *t u n o l t r a n e*: *oltra ne* is probable, *t u n* is not read;
- *[?gia]* and *[?et]* are sure; *[?molte]* is written *iolte*.
Three words are misspelt in the signs themselves (*cipitaneato*, *capinaneani*, *suasiin*).

**Controls.** The letters of the reading fall in chains of dictionary words for 0.925 of their length, against at most
0.358 for 200 permuted keys and 0.383 for 200 shuffles of the signs (`check.py`, word list `lang/lexicons/it.json.gz`; this
is not the measure used in `dudout/`, whose corpus was not at hand, and the figures are not comparable).

**Look-alike pairs.** The shapes were labelled before the reading. When the labels are shuffled inside a pair (2,000 times)
the words score as high in 0 shuffles for pi/n, 0 for pi/square pi, 1 for Y/y, 2 for the ringed T/tau and 27 for T/tau. In no
word of the list does only the other member of the pair give a dictionary word. So in these lines shape alone separates the
pairs. For T/tau the test is weak (7 and 4 signs), and it says nothing yet about the later leaves.

**The looped b-sign is two signs.** All places found in nos. 62, 63, 65 and 66 were looked up on the images
(`two_b_signs.tsv`, 35 places):
- a small plain B, 12 places, always **rr**: carrica, error, guerra, rimarra, ridurre, Ferrara, errore, arrivo;
- a large B with a flourish over the top and a tail to the left, 23 places, always **z**.
The value rr does not rest on sense only: in no. 62 (f. 113r) the plain B stands under the contemporary decipherment "ala
carrica dil capitaneato". For the 26 places whose value this folder gave before the forms were sorted, form and value agree
without exception (8 rr, 18 z; 1 in 1,562,275 for a random split of these sizes). The two forms were sorted by us with the
words known, so this is not a blind test; they are easy to tell apart, and the places are listed for checking. This settles
the open point "z in no. 63, rr in no. 66": the two had been merged under one alias in `dudout/`. `KEY.md` is not edited.

**What the plain B = rr gives elsewhere in no. 63** (proposed; the earlier files and their word counts are not changed):
- f. 115v page line 17: *conoscere un [?] c'hano fato* is **conoscerebero l'error c'hano fato**;
- f. 115v page line 22: *la gue[rra]* is written out, **guerra**: the line ends in a plain B and u, missing in the sign
  file. The sign was looked for there because the value called for it;
- f. 116r page line 33: *per tal [?] lo poseva far ricercare* is **per tal carrica lo poseva far ricercare**;
- f. 123r line 5: *rima{s}a in tuto deserto* is **rimarra in tuto deserto**. The clear *sa* before it then needs no
  completion: "that plan which will have been made about His Holiness, and which Your Majesty knows, will remain wholly
  abandoned".
Also, in *de Spagna* (f. 115v page line 3) the sign is the long-tailed 3 (a), not the z sign.

**State of the gaps above.** "no. 63 f. 115r lines 1-27 read only in part": worked; one group of three letters is left
(*t u n*, legible, no word) - the signs are clear, so a better image will not help. "the looped b-sign": settled. Of the 25
groups of the first gap, two are read. `fraction_read` and the state are left to the maintainer.
