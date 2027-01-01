# Kauderbach (The Hague) to Friedrich August II, 1754-58 — KHA Prins Willem V inv. 201

Status: read in part, open avenues (20 Dec 2026, round 30). All ten letters read in part or read by the strict read bar: 2,638 of 2,969 cipher words (0.889); R2079 reaches 0.95, R1043 is lowest (0.804); R1954 read in part (0.876, was decoded, not read). Before: 0.81 (groups in the nine letters then counted); the strict count over those nine was 0.870. Open avenues: the image check of the marked words (DECODE login) and the Dresden original for what stays garbled.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

30 December 2026: R2082 (138 of 144) and R1958 (182 of 190) set to read after a look at the DECODE images; R1044 stands at 215 of 227 (94.7%) and stays read in part. All ten letters: 2,650 of 2,968 cipher words (0.893). Three letters are now read. The count is by the key alone.

**20 Dec 2026, round 30.** (1) Key: 49 = *per* (was *sa*), item 10. (2) Re-measured: the `read_share` values stored for the nine letters (0.904-0.986) predated the 16 Nov marking of emendations; by the strict count they were 0.789-0.949. (3) Clear words of the copies that `mark_emendations.py` had bracketed (R1044's quoted clause *que l'interet de la Republique ...*, R1958 *ici*, the date line, *l'on est generalement*) marked ⟨ ⟩ with a `measure: clear_markup` line and left out of the count. (4) Reader emendations reverted where the key gives a word as written (list in profile step of 20 Dec): e.g. R1044 *que loin d'en agir ainsi elle avoit fait* (the reading had *que [l'Angleterre] agir[oit] ainsi [qu']elle*), *n'a peut etre jamais eu*, *craint que ... n'en prenne*; R2078 *qu'ont roulé*, *pour requerir*; R1958 *Il m'ajouta*, *comme [e]lles pourroient* (the reading had *iroient*); R1043 *l'ambr.* (the writer's abbreviation, three times). (5) Three transcriber-flagged doubts settled by the decode (## Transcription doubts). (6) R1954: seven stray-digit placements corrected (`trans/R1954_r30.txt`, `|` boundaries, no digit changed) and a new marked reading `read/R1954_reading.md` (English `read/R1954_en.md`); it replaces `read/R1954_partial_reading.md`, which is kept. (7) Sigla identified from context (## Sigla). Not done: no image could be looked at (DECODE answers with its login page; no copy on disk), so no transcription digit outside the flagged doubts was changed; `emendations.tsv` and `read/R*.txt` are the 16 Nov state and not regenerated.

**23 Oct 2026, re-read (REREAD_BRIEF, batch b29)**: R1954 still **decoded, not read**. The 314 digits the September
transcription marked uncertain were resolved by a French 5-gram beam over the look-alike pairs and checked by eye
(`trans/R1954_b29.txt`, helper `research/reading_audit/b29_kd_beam.py`); seven places corrected on the images
(`trans/R1954_b29_corrections.tsv`: *l'inpossible*, *le colonel Yorcke*, *deux objets*, *six mille hommes*, *de la
proteger* ...). Partial reading `read/R1954_partial_reading.md` (0.549 clean sentences; explicit holes 0.725), English
`read/R1954_en.md`, log `read/R1954_reread_log.md`. The arguments paragraph (why Holland cannot refuse the 6,000 men)
now reads; the d'Affry clause and most of f. 4 do not: copyist's slips in this intercept copy, the Dresden original
not online. Key unchanged.

**22 Oct 2026, reading audit** (George Lasry's test): nine of the ten hand readings build French sentences. read/R1954.txt (March 1756, about 65% read on a weak transcription) has holes in most sentences: *decoded, not read*. Class read -> read in part; fraction_read 0.998 (groups given a value) -> 0.81 (groups in letters that read).

Earlier status (before the 22 Oct 2026 reading audit): read (19 Sept 2026); written up as docs/kauderbach1754.html

Catalogue target: Johann Heinrich Kauderbach, Saxon-Polish resident at The Hague, despatches to Dresden intercepted
by the Dutch (copies in the Stadtholder's archive, KHA Prins Willem V inv. 201). DECODE R1043, R1044, R1954, R1958,
R1959, R2078-R2082 (10 records, 32 pp.). DECODE: "None of the encrypted messages by Kauderbach intercepted in The
Hague were ever solved"; "codegroups are not separated".

## Material

- `decode/rec*.htm` record pages; `decode/DOC_R1043/R1044/R2078_*.txt` DECODE manual transcriptions (only three).
- `img/` full-resolution PNGs (git-ignored, DECODE login images). `sm/` previews (git-ignored).
- `trans/R*.txt` new transcriptions of the other seven records (this project, 2026-09-19).

## Prior work

- Web search (2026-09-19): Sächsische Biografie entry; no printed decipherment of Kauderbach's cipher found.
  Originals in Hauptstaatsarchiv Dresden (Geheimes Kabinett, Gesandtschaften) — not online here.

## The copies

Intercept copies, clear French with cipher passages. Cipher = continuous digit runs, no separators, with clear
abbreviations inside the runs (`E.M.`, `C./.`, `Q./.`, `M./.`, `S./.`, `J./.`, `T./.`).

## Analysis log

1. Digit counts over the three DECODE transcriptions (6,096 digits): 2 1012, 1 964, 9 910, 4 825, 6 696, 3 664,
   7 411, 0 401, 5 135, 8 78. Strongly skewed successor table (6→3/9, 1→6/9/4, 0 never →0/5/8).
2. No 2- or 3-digit phase preference from segment starts (IC 1.98/1.96 and 3.61/3.59/3.61): groups are of
   variable length. Transcribers' spacing does not mark groups.
3. Long exact repeats (e.g. `02 69143116921929144424` ×4, `7969 4716419474792 13` ×4, `11696324` ×8): a fixed
   code, not a running key.
4. Digits 5 and 8 are never inside a code group: dropping them (single-digit nulls) gives a clean 2-digit phase
   (IC 2.72 vs 2.10; 4-phase 0.155/0.161 vs 0.103/0.103). Code table after re-alignment (`align.py`, Viterbi
   pair model with skip penalty): first digit in {0,1,2,3,4,6,7,9}, second in {1,2,3,4,6,7,9}, with 0 also second in 10, 20, 30, 40, 60, 90 (`key.json`; never 5 or 8); ~50 codes in real use.
   The same pair profile in every letter: one key for 1754-58.
5. Letter-homophonic solves (quadgram coordinate ascent, validated on synthetic French at 98% with 2% noise and
   through the full digit pipeline) fail on the real stream (-4.7 to -5.1 per token vs -3.9 synthetic); German,
   Dutch, Italian, word-reversed French, null codes, merged look-alike digits (4/7, 1/7, 1/4, 6/0): all fail.
6. **Sibling key found: DECODE R936**, "Kauderbach in Den Haag - Saxony 1761" (HStAD 10024 Loc. 08236/11 Bl. 5),
   transcribed on DECODE. One code per letter or syllable (a ai an au b be ... que qui ... vous), capital letters for
   names (S = la Hollande, Q = la Russie, T = l'Angleterre, U = la France, W = la Reine, Z = l'Empereur, ...),
   and "6 est faux chiffre" (a declared null). Explains our 5/8 nulls and the `S./.`, `Q./.` markers. The 1761
   numbers themselves are a different table (they use 5 and 8). Next: solve the 1754 table as a one-to-one
   assignment onto the 1761 vocabulary (`perm.py`).
7. **Solved (19 Sept 2026).** `perm.py`: simulated annealing over a one-to-one assignment of the 61 codes onto the
   1761 vocabulary (letters + syllables, `m` added after checking the R936 image, where DECODE's "30 - ni?" is m),
   char-4-gram score. Seeds 22 and 24 converged independently to the same key (-3.847/letter, synthetic French
   -3.95). Refined with an extended vocabulary (`perm2.py`, then by reading): 27 = in, 91 = ou, 33 = qu, 79 = st,
   17 = par, 22 = pas, 46 = qui, 60 = ent, 77 = nt. Key in `key.json`; decoder `decode.py`; machine readings
   `read/machine_R*.txt`; code-level lookup `codes.py`.
   First readings: R2078 (24 Dec 1754) "il n'y a pas eu depuis longtems une assemblée des etats de Hollande dont
   les objets de deliberation soient eté plus importans ... les ouvertures faites par le comte d'Affry ... le
   colonel Yorck ne s'endort pas dans ces circonstances"; R2080 (22 Jul 1755) the debate in the Estates on the
   13,000-man augmentation ("le lord Holderness l'a fait connaitre ici"; first written 30,000, see 9); R1959 (5 Aug 1758) "le bruit que [E.M.]
   est en negociation avec [P.] ne parait pas etre entierement sans fondement".
8. Lengths (measured, `cipher/R*.txt`, pairs after null removal): R1043 1054, R1044 628, R1954 1621, R1958 542,
   R1959 391, R2078 1231, R2079 558, R2080 1260, R2081 802, R2082 425; all 8,512 groups, 62 distinct, IC 0.036.
   The capital-letter names (E.M., P., J./C., Q., S., Y., M.) are clear sigla whose 1754 meanings are not those
   of the 1761 table; read from context only.
9. **Corrections (30 Sept 2026).** Four phrases in `read/R1043.txt`, `read/R2080.txt` and the write-up had been
   normalised away from the figures; each re-checked group by group in `cipher/R*.txt` with `key.json`, and against
   `read/machine_R*.txt`. R1043: "parce qu'on croit qu'il y a des articles secrets qui vont encore plus loin" is
   "parce qu'on craint qu'il n'y ait des articles secrets qui aillent encore plus loin" (43 92 12 32 29 c-r-ai-n-t;
   33 93 32 13 12 29 qu-il-n-y-ai-t; 46 12 69 07 32 29 qui-ai-l-le-n-t; "croit ... y a ... vont" was probably a
   paraphrase of the pre-swap machine text, where 12 gave "croint ... nyoit ... quioillent"); "l'on a dit aussi beaucoup de reflexions" is "l'on a
   fait aussi ..." (69 44 19 23 29 l-on-a-fai-t). R2080: "une augmentation de trente mille hommes" is "treize mille"
   (29 03 14 77 16 t-re-i-z-e, seen on image IMG_R2080_I14904_P2, line 8 of figures: 0229031477 16; 77 = z in
   `key.json` as in declarez, assez, Zelande, not the "77 = nt" of item 7), so the debate is over a 13,000-man
   augmentation; the "30,000" in the profile's verification step came from the misreading. "sacrifier jusqu'au
   dernier sol et combattre" is "... pour combatre" (66 96 94 31 19 29 03 pour-co-m-b-a-t-re; no 26 = et). Corrected
   in both reading files and in the write-up (summary, R2080 and R1043 extracts). Still to correct in the shared
   files: `decode_updates/decryptions/R1043.txt` and `R2080.txt` repeat the old wording.

10. **Code 49 = per (20 Dec 2026).** The 16 Nov audit found the readings printing *per* at five of the ten uses of 49. Rechecked over all uses: 49 = *per* gives *permissent* and *persistant* (R2078; *les pr[...] persistant toujours a ne vouloir traiter que de bouche*, read *s'obstinant* before), *esperance* (R2079), *permettant* (R2080), *desespere* (R2081), *persuadé* (R1958, *je pouvois etre persuadé*, read *assuré* before) and *s'[a]perçoit* (R1954); *sa* gives a word once (R1958 *ne s'afectiona*), now a hole. `key.json` changed, every `read/machine_R*.txt` regenerated (only the 49 places differ). The change is after the 11 Oct validation and not covered by it. The 1761 key R936 has *per* nowhere, which is why the annealer, fitted onto its vocabulary, could not find it.

## Verification 5, 23 Oct 2026

Plain-bar check (French 1754-56): R2078, R1958, R2079 and R1043 had been scored on `read/R*.txt` whole (heading line,
English summaries of the clear passages, key notes). The French cipher texts are now written out alone in
`read/R*_reading.md`: plain 0.618, 0.647, 0.75, 0.6; explicit 0.794, 0.882, 0.938, 0.68. All keep read; R1043 sits at
the bar, its failing sentences carrying unread name codes.

## Decrypt audit, 16 Nov 2026

The audit (`research/decrypt_audit/`) applies `key.json` to `cipher/R*.txt` and compares the letters with the reading. It found 346 of 2,469 compared words departing over the ten letters (R2078 42 of 352, R1958 17 of 165, R2079 19 of 174, R2080 47 of 365, R1959 10 of 118, R2081 29 of 260, R2082 13 of 124, R1044 17 of 184, R1954 106 of 442, R1043 46 of 285). Checked here with a comparison written for this purpose (read-only; no script of this folder was run):

- **The key file is the key that was used.** `key.json` applied to `cipher/R*.txt` gives the letters of `read/machine_R*.txt` exactly, in all ten letters. No code value is in the scripts or in these notes that the key file lacks. The departures lie between the machine decryptions and the hand readings (`read/R*.txt`, copied into `read/R*_reading.md`).
- **Letters changed in the readings without a mark** (nine letters that read; 291 of 2,044 words differ from the machine decryption, about 240 of them in this way). Where the decoded string is not a French word the reader printed the word meant: `dessaance` printed "d'esperance" (R2079), `neracastle` printed "Newcastle" (R2079), `tcerande` printed "grande" (R1958), `necessila` printed "necessité" (R2080). Several are a figure taken for its look-alike in the transcription and put right in the reading only: 41 (la) where 71 (te) is meant, three times; 09 (ne) where 69 (l) is meant, twice; 14 (i) where 44 (on) is meant, twice. The `Slips:` lines of `read/R*.txt` name a few of these; the reading files carry no mark at the words, and their headers explain only `[...]` and `[?]`. By letter (words differing, of words compared): R2078 53 of 352, R1958 20 of 165, R2079 20 of 174, R2080 53 of 365, R1959 11 of 118, R2081 34 of 261, R2082 14 of 125, R1044 33 of 195, R1043 53 of 289. The readings were not changed in this check.
- **Spelling normalised** (about 50 of the 291 words): a consonant doubled (`aparences` printed "apparences", `oposans` "opposans"), `in` before p or m printed "im" (`inpossible` "impossible", code 27, five times), final z printed s (`degrez` "degrés", code 77, five of its 11 uses), a plural or verb ending added (`diminue` "diminuent").
- **Code 49.** `key.json` has 49 = sa. The readings print "per" at five of its ten uses: "permissent" (R2078), "esperance" (R2079), "permettant" (R2080), "desespere" (R2081), "desesperoit" (R1958). At two more the figures fit "per" and the reading prints another word: 39 92 24 49 24 14 24 29 ... gives `prs-49-sistant`, read "s'obstinant?" in the notes of `read/R2078.txt`, and `etre 49 suade` (R1958) is printed "etre assuré". With "sa" none of the ten uses gives a word. No file of this folder states 49 = per, so `key.json` was left as it is; the value needs a decision, and the validation figures were computed with 49 = sa.
- **Code 13.** `key.json` has 13 = y. The notes of `read/R1043.txt` and `read/R1044.txt` give it a second value, re ("membres", 94 16 94 31 13 24; "reflexions"), and the readings print it so twice. `key.json` holds one value per code and was not changed.
- **R1954: transcription and reading out of step.** `cipher/R1954.txt` and `read/machine_R1954.txt` are the September transcription (`trans/R1954.txt` decoded gives the same 2,273 letters). `read/R1954_partial_reading.md` was made from `trans/R1954_b29.txt` (23 Oct), which has no `cipher/` file. Against the September state 121 of the 533 words of the partial reading differ; against `trans/R1954_b29.txt` decoded with `key.json`, 37 do. The profile lists both transcriptions and three published files for this letter, and the audit script joins them, so its figure for R1954 (106 of 442) measures nothing.

Nothing was changed in the key, the transcriptions or the readings, so the audit figures are the same after this check. Not checked: the transcriptions against the images, and whether each corrected word in the readings is right.

**Marked on 16 Nov 2026.** `mark_emendations.py` (new) aligns each of the nine `read/R*_reading.md` with `read/machine_R*.txt` and puts square brackets round every letter of the reading that the machine decryption does not give; a word with half or more of its letters not given is bracketed whole. It checks that the text without brackets is unchanged. Marked: R2078 41 places (39 words of 352), R1958 14 (13 of 165), R2079 10 (10 of 174), R2080 43 (43 of 365), R1959 5 (5 of 118), R2081 25 (25 of 261), R2082 8 (7 of 125), R1044 23 (23 of 195), R1043 42 (37 of 289): 211 places in 202 of 2,044 words. This exact alignment replaces the estimate of about 240 words above. Each file got one header line explaining the marks and the three spelling conventions that are not marked (a doubled consonant, m for n before p, b or m, s for z: 59 letters). Not markable: 378 letters of the machine decryptions that the readings leave out, some inside words and some in stretches the reading gives as `[...]`; they are listed in `emendations.tsv` as dropped. Left unmarked: `read/R1954_partial_reading.md` (37 words differ from `trans/R1954_b29.txt` decoded; the folder has no machine file for that transcription), and the older hand readings `read/R*.txt`, which carry the same wording without marks. With each marked word counted as a hole (`research/reading_audit/v2_score.py`), the hole rates are: R2078 0.065 before, 0.165 after; R1958 0.041, 0.107; R2079 0.020, 0.070; R2080 0.017, 0.126; R1959 0.015, 0.052; R2081 0.029, 0.111; R2082 0.028, 0.077; R1044 0.035, 0.132; R1043 0.096, 0.200. All nine are now over 0.05; the states in `profile.json` were not changed.

## Sigla

Clear signs inside the cipher runs (written as letters with ./.), identified from their contexts in all ten letters (20 Dec 2026).
The 1761 table R936 gives other meanings (S Holland agrees; there Q is Russia, P Denmark, T England, U France), so these are
from context only.

- [S./.] Holland, the States of Holland: *l'assemblée de S.* (R2080, R2082), *S. ne pouvant plus porter elle seule tout le fardeau*,
  *S. ne veut ni ne peut plus longtems faire les avances* (R2080); plural *les S.* the Dutch (R1954 *les S. courront ... les plus grands
  risques ... dans les fonds de C.*, R2081). Settled (as in 1761).
- [Q./.] France (DECODE's R1044 transcribes the same sign G.): *Kniphausen declame plus fortement a Compiegne contre les P. que Q. meme*
  (R2081: the Prussian envoy at the French court), *l'ambassadeur de Q.* (R1959, R2082), *humilier Q.* (R2082), *faire consentir Q. au
  secours de six mille hommes*, *de B. ou de Q.* (R1954), *n'en prenne pretexte pour tomber ... sur les Pais Bas* (R1044). Settled.
- [P./.] England (*P.I.* in R1044): *P. abandonnera le continent, et qu'elle ne sacrifiera pas ses avantages* (R2082), *tant de prises en
  Europe* (R1044), *l'exemple de P.* (Yorke, R1958), *entre ladite T. et P.* (R1954). Settled.
- [U./.] the Princess Governess (Anne of Hanover): *U. poussera l'augmentation avec la derniere vigueur* (R2082), *ils soupconnent U. de ne
  vouloir pas elle meme ... elle qui se trouve genée* (R2081), *la tranquilite de U. dans la situation ... ou elle se trouve* (R1954).
  Probable. In R1954 *infraction des [U./.]z* it is another sign (probably *traitez*).
- [Y./.] traité: *son Y. sera renouvellé*, *le renouvellement des Y. de subsides* (R2079), *un Y. de subside* (R1958, R1959). Settled.
- [Z./.] troupes (*l'augmentation des Z.*, R2079). Probable.
- [M./.] probably Prussia: *les Q. contredisent la pretendue negociation avec M.; ... quelque tentative aupres de ce prince* (R2081),
  *les partisans M. ... n'attribuent qu'à ce prince la moderation de G.* (R1044). [E.M.] probably its king (*E.M. a ecrit au roi son maitre
  une lettre de sa propre main*, R2082; *E.M. est en negociation avec P.*, R1959, Aug 1755, before the Westminster Convention). Probable.
- [J./. C./.] probably the court of Vienna (*les P. sont aussi peu contens de J.C. que des S.*, R2081). [J./.] a court (*sa J.*, R2082;
  *les dispositions de J.*, R1959). Probable.
- [E. C./.] the King of Great Britain (*une declaration formelle de la part du E.C. que ce monarque n'exigera de S. que ...*, R1954). Probable.
- [T./.], [C./.] after *sa*: the court (or sovereign) of the minister named (*Yorke ... obtenir de sa T.*, *l'ambr y attend ... les instructions
  de sa C.*, R1954); [C./.] elsewhere in R1954 England (*les fonds de C.*, *s'animera pour C.*); [B./.] England (*rompre en visiere a B., qui
  ... s'en vengera sur son commerce*; *gagner B. de vitesse*). The transcriber marked these letter forms uncertain in this hand. Not settled.
- [W./.] (R1954, *les representations ... que W. a faites au comte d'Afry*): a Dutch speaker, perhaps the Grand Pensionary. Not settled.

## Transcription doubts

Every digit the transcribers marked uncertain in the nine letters other than R1954 (`d?` in trans/ and decode/ files, outside clear text)
was tried with its look-alike against the reading (20 Dec 2026, decode check; no image could be opened: DECODE login expired).
R1954's 314 doubts were settled on 23 Oct 2026 (`trans/R1954_b29.txt`, `trans/R1954_b29_corrections.tsv`, seven on the images).

- 1 (trans/R2079.txt l. 26, 61?) - read: 64 (*dans*); checked: decode; *qui hans leurs principes* becomes *qui dans leurs principes*; image not seen
- 8 (trans/R2081.txt l. 42, 28?) - read: 20 (*rien*); checked: decode; *ne ru precipiter* becomes *ne rien precipiter*; image not seen
- 0 (decode/DOC_R1044 l. 47, 0?) - read: 8 (a null); checked: decode, transcription (DECODE's own mark); *af reres* becomes *affaires*; image not seen
- 2 (trans/R2080.txt l. 34, 2?) - read: 2 as written; checked: decode; 7 gives no word (*prein·umer*)
- 7 (trans/R2081.txt l. 43, 7?) - read: 7 as written; checked: decode; 1 gives *teoutes*, no better
- the other flagged digits (R1958 7, R2079 3, R2080 10, R1959 6, R2081 9, R2082 1, DECODE R1043/R1044/R2078 in cipher runs) - read: as written; checked: decode; the look-alike changes no word of the reading

## Remaining gaps

- Marked words in all ten readings (331 holes of 2,969 cipher words) - blocker: workable; mostly a figure taken for its look-alike (41/71, 09/69, 14/44, 1/7, 0/6) or a group miscopied, plus letters the readers supplied; each needs the DECODE image (login expired on 20 Dec 2026, no copy on disk); a slip of the copyist stays a hole (key rebuilt here, so the one-digit rule does not apply)
- R1954 unread runs (f. 2: after *d'Afry* 2 words, *qui s[…]*, *de [… 5] entre ladite*; ff. 3-4: *a son […]*, *l'autre […]*; f. 4: six short runs, about 10 words) - blocker: workable; image check of the digits first; what stays garbled needs the Dresden original (HStA Dresden, Geheimes Kabinett, not online)
- Code 21 where *inte* is wanted (R1954, four words) and 13 = *re* (R1043, R1044) - blocker: workable; a homophone or a copyist's habit; adopt only with the images or a 1754-58 sibling key
- Sigla [W./.] and the R1954 signs [T./.], [C./.], [B./.]; [E.M.], [J./.], [M./.] probable only - blocker: no-key-material; read from context (## Sigla); no nomenclator of 1754-58 known, the 1761 table R936 gives other meanings

## Escalation

- [x] siblings: all ten records of KHA Prins Willem V inv. 201 decoded with one key; 20 Dec 2026 sigla read across all ten
- [x] clear-pages: 23 Oct (b29): R1954's four DECODE images and record checked; the clear passages are the copy's own (Hessian courier, N. 21), no decipherment on the record
- [x] known-keys: Kauderbach's 1761 key R936 (vocabulary only; numbers differ); its sigla table compared with the 1754-58 contexts (## Sigla)
- [x] print: 19 Sept and 20 Dec 2026 web searches found no printed decipherment or calendar of Kauderbach's 1754-56 despatches; the originals are in HStA Dresden (not online)
- [x] key-rebuild: table recovered by annealing; 20 Dec 2026 49 = per from the readings
- [ ] retry: the image check of the marked words (DECODE login; this session had none)

## Sources that needed Chrome or a login

- DECODE (de-crypt.org) image and record pages: 302 to the login page on 20 Dec 2026 (cookie expired). Next session: a DECODE login (Claude in Chrome) to fetch `ImagesList?showmaster=records&fk_id=<rec>` for the image check.

## Maintainer decisions, 20 Dec 2026

Daniel Bourdeau delegated these decisions to the session on 20 Dec 2026 and asked that no one be contacted.

- Code 49 = per, the three doubts settled from the decode, and the open-avenues write-up are accepted as disclosed on the page (no held-out test covers 49 = per; doubts not checked on images). A held-out test of the extended key stays an open avenue.
