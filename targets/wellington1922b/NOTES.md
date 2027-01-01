# wellington1922b: three letters of the Wellington network in number-letter groups, 1922, key rebuilt from the plain-text slips filed with them

Status: read in part, two of the three letters read (Andrew Beling, with AI agents, 28 Nov 2026). The key alone gives 225 of 258 cipher words; with the
words on the slips filed with the letters (rule of #4889, recount of 30 Dec 2026, below) 247 of 258. All the work below was done by AI agents (Claude
Opus 5.5) on 28 Nov 2026. **No person has checked any of it**; every "check" below is a model's.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

30 December 2026: 6.624.1 (55 of 56) and 7.647.1 (50 of 50) set to read by the rule of issue #4889 (words given by a clear copy of the same message count). The words come from the pencil slips filed with the letters, whose writer and date are not known. 7.657.2 (142 of 152) stays read in part.

**What this is, and what it is not.** Each of the three letters has handwritten pencil slips filed with it that give,
in order, the plain text of most of its cipher groups (the groups L5.19-L5.25 of DCXXI.7.657.2 have no certain slip line).
Those slips were the cribs: the key was rebuilt from the slips of two letters, and a test frozen before it ran showed
that it reads the third letter against that letter's own slip. **This is a reading made with the help of plain-text
lists filed with the letters, not an independent break.** Who wrote the slips, and when, is not known.

**A target of its own, next to wellington1922.** These letters belong to the network of the Wellington letter in
`../wellington1922/` and of the two letters in pull request #1033 (`targets/wellington1922/letters1922/`), but their groups are a different system: a number-letter
substitution, not Narváez's key 313. The registered test in #1033 found that 313 misses on all three. Their red letter
runs are a shift of the 313 family with another key (4-3-2). This folder was first packaged as a subfolder of
wellington1922 and moved here before posting. The frozen files do not name the folder, no frozen file changed, and
every hash below still holds. After the move, five files that are not frozen were corrected (see Who did what). Nothing in `../wellington1922/` is changed.

## Registered result first

Both parts of the test were frozen in `protocol/PROTOCOL.md` before either ran. The freeze manifest
`protocol/MANIFEST.sha256` (SHA-256 5ab9bcdcca17cda17a660e8ae6b6eff3c7285ba02d2d56c4e1e670e111eb5d8c) was timestamped by
FreeTSA at 18:15:50 GMT (13:15:50 EST) on 28 Nov 2026, serial 0x0AC5C396. Each part was run once.

- **Part A, number-letter groups: pass.** The key `key_v1.tsv` was built from DCXXI.6.624.1 and 7.657.2 only and
  applied to every group of the held-out DCXXI.7.647.1 (run 13:16:03 EST). Of the 258 decoded signs (one unknown),
  **98.8% (S1 0.988)** match the letter's slip, against **at most 34.9%** for 1,000 keys with the same letters shuffled
  among the signs (99th percentile 0.283, median 0.171). Pass rule: S1 at least 0.80 and above every control.
- **Part B, red letter runs of 7.657.2: pass.** The rule plain = cipher shifted back 4, 3, 2, 4, 3, 2, ... over the
  27-letter alphabet (A-N, Ñ, O-Z), the cycle starting at the first letter of each run, was taken from four runs (L5.26-
  L5.29) paired with the first four names of slip .0001. On the other 15 runs (165 letters, run 13:16:21 EST) it matched
  **80.0% (R1 0.800)** of the letters against the best slip line, against **60.6%** for the next best of the other
  19,682 shift triples (4,3,6). Pass rule: R1 at least 0.50 and above every other triple. The 4-3-2 key was fitted by
  eye on those four runs; the 15 test runs were held out of the fit, but the main agent had already seen the L5 slips,
  which the test scores against (each run against its best slip line, unpaired).
- The frozen Part A also printed a strict word line against the whole slip: 52 clean of 129 slip words. That counts
  every word of the slip, most of which are clear words the letter does not encipher, so it is not a share of the
  cipher words; the post hoc counts below are.

Strict word counts (post hoc, done after the test; a word with any changed, supplied, dropped or unknown letter, or a
name that no slip, margin note or catalogue entry gives, is a hole; nothing is supplied):

| | cipher words | clean | holes | share |
|---|---|---|---|---|
| DCXXI.6.624.1 (training) | 56 | 52 | 4 | 0.929 |
| DCXXI.7.647.1 (held out) | 50 | 48 | 2 | 0.960 |
| DCXXI.7.657.2 number-letter groups (training) | 117 | 108 | 9 | 0.923 |
| DCXXI.7.657.2 red runs | 35 | 17 | 18 | 0.486 |
| all | 258 | 225 | 33 | 0.872 |

- Two names that decode cleanly are holes under that rule: JIMENEZ (red run L5.28, where slip .0001 line 3 has
  "Román J. Mendo[z|za]") and BARILLAS (L5.43, where slip .0003 line 4 has "Barrios"; see below).
- The red run L5.21 (THILKERMOROSAS, 14 letters) gives no words and its word extent is unknown; it is counted as one
  place. As two or three places the red runs are 17 of 36 or 17 of 37, and all three letters 225 of 259 (0.869) or 225
  of 260 (0.865).

- These come from the marked word division (`marked_*.txt`, `scripts/count_marked.py`, `results/word_counts_marked.txt`).
- An alignment script written first (`scripts/count_words.py`, `results/word_counts_posthoc.txt`) gives **47 of 49**
  for the held-out letter. It skips LOPEZ, which is split between groups L4.09 and L4.10, and its windows leave out a
  few words elsewhere (MIO in L3.10, the groups of 7.657.2 it could not align). The marked count is the one used in
  `profile.json`.
- Red runs: 16 of 27 words clean in the 15 held-out runs, 1 of 8 in the four training runs. The main agent's hand
  count, 18 of 35 for all 19 runs, counted JIMENEZ clean; the count here makes it a hole.
- `docs/_validate.py` on the 1,083 number-letter signs (`validation.tsv`, the red runs left out): pass (reading -2.338
  per letter, random keys -7.529, key annealed onto shuffled signs -4.027).

## Count with the slips (30 Dec 2026)

A word that stands in a clear copy of the same message counts as read (Daniel Bourdeau, #4889). The slips hold the
cipher words only, and their writer and date are not known. The 33 holes and the rule were hashed first; a hole counts
only when both blind copies of the slip (T1, T2) have the same word at the same place, with its neighbours. A blind second
reader then read 35 slip lines, under a rule hashed before (32 of 32 control words right by first choice, 29 without any
doubtful letter): *Castillo* (L5.34) came in on two copies of three, *Pomposo* (L5.38) went out. 22 of the 33 count; they
carry ° in the readings. The table above stays the count by the key alone.

| | cipher words | key alone | key, or word on the slip | share |
|---|---|---|---|---|
| DCXXI.6.624.1 | 56 | 52 | 55 | 0.982 |
| DCXXI.7.647.1 | 50 | 48 | 50 | 1.000 |
| DCXXI.7.657.2 | 152 | 125 | 142 | 0.934 |
| all | 258 | 225 | 247 | 0.957 |

6.624.1 has one word to spare over 95%. 7.657.2 is three words short. Of 20 clean words drawn at random, 16 are the same
on the slips and 4 are in groups with no slip line. Table, rule and limits: [dudout/count-3012/](dudout/count-3012/). The
recount was made by a Claude agent run by Brice Dudout, not blind; the second reader is also a Claude agent, and no person has checked it.

## Documents

CEHM-Carso (Centro de Estudios de Historia de México, Fundación Carlos Slim), Fondo DCXXI Archivo de Félix Díaz.
Images on the CEHM viewer, linked here, not committed:

- **DCXXI.6.624.1**: typed letter, images .0002-.0003, typed in purple, signed "J.W.Wellington" in ink on .0003; 5 Oct
  1922 (CEHM catalogue, as quoted in `../wellington1922/NOTES.md`). Image .0001 is the pencil slip, headed "Nº 1" and ending
  "J. W. Wellington". 11 groups, 256 signs.
  http://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/6/624/1/DCXXI.6.624.1.0001.jpg to ...0003.jpg
- **DCXXI.7.647.1**: typed letter, image .0002, typed entirely in red, dated 30 October 1922, to Jose Gonzalez ("N.O."), signed in ink J. W. Wellington (read and
  checked 15 Dec 2026, issue 2362; see the section below). Image .0001 is the pencil slip. 11 groups, 258 signs.
  http://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/647/1/DCXXI.7.647.1.0001.jpg and ...0002.jpg
- **DCXXI.7.657.2** (CEHM record 91779): typed letter, images .0004-.0006, purple with 19 runs of letters typed in red,
  Wellington, 7 Nov 1922 (catalogue). Images .0001-.0003 are the pencil slips; .0006 holds only the closing and
  signature. 48 number-letter groups (569 signs) and 19 red runs (215 letters).
  http://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/657/2/DCXXI.7.657.2.0001.jpg to ...0006.jpg

Image source: CEHM-Carso public viewer (visor.cehm.org.mx), fetched by AI agents working for Andrew Beling on 25 Nov
2026 for the letters in #1033. No image or crop is in this folder.

## System and key

**Number-letter groups: a homophonic substitution of single letters**, not a code. Each sign stands for one letter;
hyphens only separate signs.

- The letters A-N stand for A-N reversed (A=N, B=M, C=L, D=K, E=J, F=I, G=H, and back). X and Z swap.
- The numbers 24-37 stand for A-N in order (24=A ... 37=N).
- O-V have two signs each: 02-09 for O-V, and the single digits 8 down to 1 for O-V (8=O, 7=P ... 1=V).
- Two key entries come from single doubtful signs, not from the rules: 55 = L and 244 = A (see Transcription doubts).
- 12 = Y. Sign 11 is not in the key; it occurs once, in DCXXI.7.647.1, where X would fit (MÉXICO).
- `key_v1.tsv` gives each sign, its letter, whether it was voted from the pairs or filled by the rules (D, 29 and 34
  were filled; they do not occur in these letters), and the votes. Every voted sign agrees with the rules.

**Red runs of DCXXI.7.657.2: a shift cipher**, plain = cipher shifted back by 4, 3, 2 repeating over the 27-letter
alphabet, the cycle starting at the first letter of each run and running on through it. This is the manner of
Narváez's key 313 (shifts 3-1-3, the key of wellington1922) with another key. The letter itself speaks, in number-letter groups,
of "LA CLAVE ... A LA QUE YO USO" and a "NUEVA CIFRA".

## Who did what, and when (EST, 28 Nov 2026)

Every agent named here is an AI agent of ours, Claude Opus 5.5, a separate instance each time.

- **12:02-12:27:** transcriber T1, blind (`T1/`): it saw only the images and deciphered nothing.
- **12:28-12:46:** transcriber T2, blind (`T2/`), the same conditions. Both are hashed in `transcriptions_blind.sha256`,
  made before any key work.
- **12:48-13:10:** settler S settled every disagreement on the image without deciphering (`settle/`, hashed in
  `transcriptions_settled.sha256`). T1 and T2 agreed on 1,082 of 1,083 number-letter signs (`scripts/compare_T1_T2.py`);
  the one difference, 35 against 55 in L3.11, S read 5[5|3]. In the red runs they differed at 11 points, all settled but
  one.
- **About 13:00-13:14:** the main agent identified the system, paired the groups of 6.624.1 and 7.657.2 with their
  slip words (`pairs_L3_L5.tsv`) and built the key (`scripts/build_key.py` → `key_v1.tsv`, file time 13:14:03). It had
  not opened the slip of 7.647.1 or its transcriptions. `scripts/explore_decode.py` is the exploration it ran first, on
  6.624.1 and 7.657.2 only.
- **13:15:** `protocol/PROTOCOL.md` written and frozen; FreeTSA time 13:15:50.
- **13:16:03:** Part A run once (`results/partA_output.txt`). Only then did the main agent read the 647 slip.
- **13:16:21:** Part B run once (`results/partB_output.txt`).
- **13:18-13:25:** post hoc alignment counts (`scripts/count_words.py`, `results/word_counts_*posthoc.txt`).
- **14:42-15:07:** the independent reviewer, an AI agent of ours (Claude Opus 5.5) that did none of the above, read the
  images itself (below).
- **Evening, from about 17:00:** a packaging agent wrote this folder for the repository: `scripts/decrypt.py`
  (transcription and decryption files), the marked word division and `scripts/count_marked.py`, the readings with
  English, `validation.tsv` and the profile. Nothing frozen was changed.
- **18:19-18:35:** a cold check by another AI agent of ours (Claude Opus 5.5) that did not build the package reran the key
  build, both tests, the counters, decrypt.py and make_validation.py from a clean export and matched the stored outputs. After it, the folder was moved to its own target, and
  JIMENEZ and BARILLAS were made holes (225 of 258, from 227); BARRJOS was re-marked as one letter off. Nothing frozen
  was changed.
- **About 21:10-21:20:** a second cold check by another AI agent of ours (Claude Opus 5.5) reran the same scripts, and
  Part B, on the moved folder and matched every stored output; its wording fixes were then made. Nothing frozen was
  changed.

The order of key, freeze and run is shown by the FreeTSA timestamp of the manifest, which covers the key, the scripts
and the settled transcriptions; that the 647 slip was not read before 13:16 rests on the main agent's account and on
local file times.

## Transcription

`settle/groups_settled.tsv` is the settled transcription (one row per group, with the clear words before it, the ink
and notes); `settle/slips_624_657_settled.tsv` and `settle/slip_647_settled.tsv` are the settled slips.
`transcription_<doc>.txt` (one per letter) is the same groups, written by `scripts/decrypt.py`. Notation: [X|Y]
doubtful, first reading used; {X^Y?} X typed over Y; "/" a line break. `T1/`, `T2/` are the blind passes. Their
READMEs mention crops and local image folders: those stay on Andrew Beling's machine and are not committed; the files
are kept byte for byte because they are hashed.

## Transcription doubts

- L3.11 sign "5[5|3]" (image .0003, line 5) - read: 55; checked: image, transcription, decode; T1 35, T2 55, settler: first digit has the 5's stem, second shows only its bowl (doubt kept). The slip has L here; key_v1 took "55 = L" from this one occurrence, where the rules give 35 = L (T1's reading) and 55 is out of their range. So 35 is likely; nothing in the counts changes.
- L3.09 sign "24{4^?}" (image .0002) - read: 244; checked: image, transcription, decode; the final 4 is a heavy overtype; key_v1 took "244 = A" from this one occurrence; under the rules it is 24 = A with a struck 4.
- L3.11 sign "8{4^?}4" (image .0003) - read: 844, unread; checked: image, transcription, decode; the middle 4 is overtyped, perhaps over a hyphen (8-4-4 would give O S S); left unread, inside TOD?, a hole.
- L3.11 {J^?}, {K^?}, {N^?}, [24|21] (image .0003) - read: J, K, N, 24; checked: image, transcription, decode; heavy overtypes and the watermark; the decode fits the slip at each.
- L4.04 sign 11 (image .0002) - read: 11; checked: image (independent reviewer, 28 Nov), transcription, decode; plainly 11, not in the key. A hole.
- L4.03 sign 35, L4.04 sign 27 (image .0002) - read: 35, 27; checked: image (independent reviewer), transcription, decode; plainly 35 and 27, the encipherer's slips for 32 and 28.
- L5.08 "0 3" (image .0004) - read: 0 then 3, split by a space; checked: image (both blind transcribers, each on its own, read the same split), transcription, decode; 03 = P would give PERSONA as the slip has; the transcribed split leaves "?T". A hole.
- L5.09 [5|?] (image .0004) - read: 5; checked: image (independent reviewer: a faint 5), decode.
- L5.42 sign 3 [C|G] (image .0005) - read: C; checked: image (settler, not settled: a pencil stroke covers its right side), decode; the run is a hole either way.
- L5.21 X[K|Y]K (image .0004) - read: K; checked: image (settler, not settled), decode; the run gives no words either way.
- L5.65 {-^?} (image .0005) - read: a hyphen over a round character, not a sign; checked: image (settler), decode; T1 counted a sign, T2 did not; read with no sign there, L5.65 decodes cleanly as AMIGO DE LA HABANA.

Slip readings left open by the settler (only the strict counts against the slips depend on them; the frozen scores take the first reading):

- Slip 657.2 .0001 l.3 "Mendo[z|za]" - read: Mendoz; checked: image (settler, not settled, and the independent reviewer keeps "Méndez" open too), decode (the red run L5.28 in its place gives JIMENEZ, which fits neither reading, though the slip's initial J. may stand for it; it is counted a hole either way).
- Slip 657.2 .0001 l.7 "Ba[ri|vi]los" - read: Barilos; checked: image (settler, not settled), decode (the red run L5.37 in its place gives GABRIELBARRIOS).
- Slip 657.2 .0001 l.14 "Sea[v|r]ell" - read: Seavell; checked: image (settler, not settled), decode (the red run gives SEAVELK).
- Slip 657.2 .0003 l.12 "One[cá|sí]mo" - read: Onecámo; checked: image (settler, not settled), decode (the cipher gives ONECIMO, a hole).
- Slip 657.2 .0002 l.20 "pa[rt|dr]de" - read: partde; checked: image (settler, not settled), decode (found after the count: the slip line stands between the lines for L5.18 and L5.30, so it belongs to one of the groups L5.19-L5.29; L5.20 PAPA DE (near T2's "padre de" in sense) and L5.22 APARTADO DE UD (with the settler's "rt") both end in DE; which one it is, is not settled, and the counts do not change).
- Slip 647 "fu[e|é]", "[v|V]igil", "Lop[e]z" and "[a|d]" - read: the first reading each; checked: image (settler, not settled), decode.

## Reading

- `decryption_<doc>.txt`: the unedited output of the key, one line per group, system NL (number-letter) or RED.
- `marked_<doc>.txt`: word division and marks; `scripts/count_marked.py` checks every mark against the decryption.
- `reading_<doc>.md`: one row per group with the clear words just before it, the cipher words in CAPITALS, and English
  with the same holes. **The rest of the clear text of the letters is not transcribed here**: the readings give the
  groups only, so they are not the whole letters.
- The word division, the marks and the English rest on one model reader (the packaging agent, following the slips and
  the main agent's notes). The transcription rests on two blind readers and a settler; the slips likewise.

What the groups say:

- **DCXXI.6.624.1 (5 Oct 1922):** José Siliceo; a journey to Mexico City with Ricardo Lobato and Corona; some groups in
  Mexico City and Puebla; an envoy in the name of the Junta will bring "DATOS PRECISOS ACERCA DE LOS PROYECTOS DE
  BOLSHEVIQU[E]S O QUE PREPARAN TOD[OS] LOS MIEMBROS DEL ACTUAL REGIMEN ... EN CONTRA DEL CAPITALISMO NORTEAMERICANO".
- **DCXXI.7.647.1:** the arrest of "NUESTRO AMIGO CORONA", preceded by a search of his house; he applied for amparo and
  no document was taken; a person leaves for Mexico City; our representative will meet you; the election of a
  vice-president; "NOMBRE DE GUERRA ES MATEO LOPEZ".
- **DCXXI.7.657.2 (7 Nov 1922):** an arrest on a Monday and the search of his home; nothing found on his person; the
  garrison headquarters of Mexico City; secret police; the Junta of Mexico City; Acatlán has taken the field; the
  Sierra; Isabel Guerrero at La Malinche; Federico Córdoba; the "PELAECISTA" cause; Oaxaca, Arriola, [Onésimo] González,
  García Vigil and his Congress; "LA CLAVE ... A LA QUE YO USO", a "NUEVA CIFRA", the "AMIGO DE LA HABANA". The red runs
  give names: Don Luis, Cástulo Pérez, Tiburcio Cuéllar, [Tomás Huerta], [Romualdo Flores], [Román] [?Jiménez], Agustín
  [Quiroz], Avelino Gutiérrez, Gabriel Barrios, [Pomposo] Bonilla, Abraham [Lucas], [Chilapa], M. [Seavell].

## Disagreements and limits that matter

- **BARILLAS against the slip's "Barrios" (L5.43).** The cipher plainly gives BARILLAS (MN-5-FC-35-24-06); slip .0003
  line 4 plainly reads "Barrios". Both readings are secure on the images (independent reviewer). The reviewer adds, as
  its own inference, that slip .0001 has "Gabriel Ba[ri|vi]los" where the red run L5.37 gives GABRIELBARRIOS, so the
  slip writer may have muddled two similar names. Since no slip or other source gives Barillas, the word is counted
  as a hole, though the cipher plainly has it.
- **Typing slips leave holes.** RECOGLDO (35 typed for 32) and PARAMD?ICO (27 for 28, then sign 11) in the held-out
  letter are the encipherer's, not the transcribers' (independent reviewer, high confidence). Other slips of the same
  kind are listed under Remaining gaps. No slipped letter is supplied.
- **The signature on slip .0001 of 6.624.1 is a pencil copy.** "J. W. Wellington" there is in the slip writer's own
  pencil hand, so it copies the signature of the typed letter (signed in ink, "J.W.Wellington", on .0003); it is not an
  autograph and not evidence of a second hand. Nobody has compared the slips' hand with any other.
- Words that read clean but have no slip line: CASTULO PEREZ (L5.19; the catalogue record 91779 names Cástulo Pérez and
  a pencil "C. P." stands beside the run), TIBURCIO CUELLAR (L5.25; the margin note names him), and the groups beside
  the margin note of image .0004 (L5.20 PAPA DE, L5.22 APARTADO DE UD, L5.23 NOMBRES DE GUERRA, L5.24 DOMICILIO EN).
  They rest on the key alone (but see slip .0002 line 20 under Transcription doubts).
- The notes of #1033 give DCXXI.7.657.2 20 runs typed in red; the settled transcription here has 19.
- Who wrote the slips, and when, is not known; all that is known is that they are filed with the letters and give
  their plain text.

## Independent AI check (28 Nov 2026, 14:42-15:07 EST)

An independent reviewer, an AI agent of ours (Claude Opus 5.5) that did none of the work above, read the images itself
from the files on Andrew Beling's machine. It drew 30 tokens per letter at random (Python `random.seed(1922)`, letters
in the order L3, L4, L5) and found all 90 agree with the settled transcription; it read the held-out letter's groups
L4.01-L4.10 in full. It confirmed RECOGLDO and PARAMD?ICO as the encipherer's slips, BARILLAS against "Barrios" as real,
and the copied signature; it kept Mendo[z|za] open with "Méndez" possible. Its report is kept with the project's files,
not in this folder.

## Prior work

- Repository main cb927a74 (28 Nov 2026 15:08 UTC): GitHub code search (read-only) for DCXXI.6.624, DCXXI.7.647,
  DCXXI.7.657, 91779, Siliceo and Pomposo finds only our own wellington1922 notes; `research/archive_sweep_2026-10/known.py`
  finds the same. The letters1922 folder of #1033 lists these three letters as missed by key 313.
- Open pull requests: only ours touch these records (#1033, wellington1922 letters1922; #1034, argumedo1921).
- Catalogue 1445 does not list them. Narváez 2015 and 2019 discuss the Wellington letter DCXXI.6.588.1 and Argumedo's
  letters, not these (as read for `../wellington1922/` and #1033).
- The slips themselves are the prior plain text, and were used.

## Comparison with the other 1921-22 systems of the fondo

- `../wellington1922/` and #1033 (Narváez's key 313, shifts 3-1-3): a different system from the number-letter groups; the
  red runs here are the same family with shifts 4-3-2.
- `../argumedo1921/`: Narváez's table of two-digit numbers 01-37 for the 27-letter alphabet (A=34, E=01). The
  Wellington number-letter table is a different one.

## Second look at the scan (issue 2362, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all model work internal; he reports having reviewed the check himself, so it is an AI-assisted check, not counted as a second human reader) compared the date, address, signature and all 11 number-letter runs of DCXXI.7.647.1, image .0002 (2063 x 2596), with `key_v1.tsv` and `settle/groups_settled.tsv`. The 258 signs agree with `settle/groups_settled.tsv` once separators are normalised and the last overtyped sign of L4.01 is taken as N (uncertain, x 1410, y 975); the plus-like mark between 24 and 03 (x 1035, y 895) separates two numbers; the output agrees with `decryption_DCXXI.7.647.1.txt`, with its question mark printed as `[11]`; *RECOGLDO* and *PARAMD[11]ICO* are kept as they come out; sign 11 stays open. No key value changes.

**Date and correspondents, which the Documents section above and the profile say were not recorded.** On image .0002:

- the typed date reads *30 de octubre de 1922.* (x 910-1415, y 205);
- the address reads *Senor don Jose Gonzalez,* (x 625-1180, y 325), with *N.O.* on the next line at the right (x 1420, y 395);
- the ink signature reads as *J. W. Wellington* (x 795-1290, y 2220).

**Checked here on the image (15 Dec 2026):** crops of the head and of the foot of the sheet show the typed date and the address exactly as he gives them; the ink signature is a flourish in which the initials and *llington* can be made out, which fits his reading and the other Wellington signature on this file (DCXXI.6.624.1, .0003). The date and the correspondents are therefore entered above, in the profile and in the reading header. The letter is dated 30 Oct 1922, between the letters of 5 Oct (DCXXI.6.624.1) and 7 Nov 1922 (DCXXI.7.657.2).

## Remaining gaps

- Encipherer's typing slips in the number-letter groups (MJO L3.10; TRATARAE, BOLSHEVIQUIS L3.11; RECOGLDO L4.03; MD?ICO L4.04; CNTEO, DOMICJLIO L5.06; POLICIACO L5.10; DU L5.15; YO L5.17; DECIRAR L5.62) - blocker: no-key-material; the cipher itself has the wrong or a missing sign; the slips give the intended words; those that both copies of the slip have at the same place count since 30 Dec 2026 (all but BOLSHEVIQUIS, POLICIACO and YO).
- Unread signs 11 (L4.04), 844 (L3.11) and 0 (L5.08) - blocker: no-key-material; sign 11 occurs once and is not in the key; the other two are as transcribed (an overtype, a split).
- [?ONECIMO] (L5.54) - blocker: illegible; the cipher gives ONECIMO, the slip's One[cá|sí]mo stays doubtful.
- Red runs with letters off (JUIS, TOLAS HUELTA, ROLUALDO TLORES, ROLAN, QUIRSZ, QEDRO, POLPOSO, KUCAS, BARRJOS, DHILAPA, LTIS, SEAVELK) - blocker: no-key-material; typing slips as transcribed; several are a cipher N where the shift gives a letter one off (Ñ meant? post hoc, not tested); BARRJOS (L5.42) is one letter off the slip's "Gral. J. Barrios".
- Red-run names not matched by a slip word ([?CASTIKLO] L5.34, [?MOLKANO] L5.48) - blocker: too-short; one occurrence each; the slip names (Pedro Castilla, José Mollán) differ by more than one letter. T2 and the blind reader of 30 Dec 2026 have *Castillo* on the slip, one letter from the cipher, and it counts since then.
- Names that decode cleanly but that no slip gives ([?JIMENEZ] L5.28, against "Román J. Mendo[z|za]"; [?BARILLAS] L5.43, against "Barrios") - blocker: too-short; one occurrence each; the cipher and the slip disagree, and nothing else names them.
- L5.21 (THILKERMOROSAS) - blocker: too-short; one red run, 14 letters, no words and no slip line.

## Escalation

- [x] siblings: `../wellington1922/`, #1033 letters1922 (key 313, tried on these letters in its registered test: miss), `../argumedo1921/`
- [x] clear-pages: the slips filed with each letter and the margin notes of 7.657.2 .0004 are the plain text, used as cribs and for the test
- [x] known-keys: Narváez's 313 (miss, #1033) and Argumedo's table (a different table)
- [x] print: Narváez 2015, 2019 (as read for `../wellington1922/`): these letters not discussed
- [x] key-rebuild: the key is complete for every sign that occurs but 11, 844 and 0; the holes are mostly the cipher's own slips, and two are names no slip gives
- [n/a] retry: the slips give every intended word, and supplying them would only add supplied letters, which the strict count treats as holes; since 30 Dec 2026 a second count takes them from the slips (#4889)

## Credits

Roberto Narváez (the shift system of key 313, whose family the red runs belong to); CEHM-Carso, Fundación Carlos Slim
(images and catalogue); the unknown writer of the slips filed with the letters; Andrew Beling (transcription, key, tests, reading and
translation by AI agents, Claude Opus 5.5; no person has checked them).

## Files

- `transcription_<doc>.txt`, `decryption_<doc>.txt`, `marked_<doc>.txt`, `reading_<doc>.md` (one each per letter).
- `key_v1.tsv`, `pairs_L3_L5.tsv`.
- `protocol/`: `PROTOCOL.md`, `MANIFEST.sha256`, `manifest.tsq`, `manifest.tsr`, FreeTSA's `cacert.pem` and `tsa.crt`,
  `TIMESTAMP_FILES.sha256`.
- `T1/`, `T2/`: blind passes; `settle/`: settled transcriptions and README; `transcriptions_blind.sha256`,
  `transcriptions_settled.sha256`.
- `results/`: `partA_output.txt`, `partB_output.txt` (the frozen runs, with their start times), `word_counts_posthoc.txt`,
  `word_counts_red_posthoc.txt`, `word_counts_marked.txt`.
- `scripts/`: `signs.py`, `build_key.py`, `measure.py`, `measure_red.py`, `compare_T1_T2.py`, `explore_decode.py`,
  `count_words.py` (all hashed in the freeze except `count_words.py`, written after it), and `decrypt.py`,
  `count_marked.py`, `make_validation.py` (written for this folder after the tests).
- `validation.tsv`, `profile.json`. `.gitattributes` (`* -text`) keeps every file byte for byte so the SHA-256 values hold.

Commands, from this folder (rerun in the repository worktree on 28 Nov 2026; identical output):

```
shasum -a 256 -c protocol/MANIFEST.sha256
shasum -a 256 -c transcriptions_blind.sha256; shasum -a 256 -c transcriptions_settled.sha256
(cd protocol && shasum -a 256 -c TIMESTAMP_FILES.sha256)
openssl ts -verify -in protocol/manifest.tsr -queryfile protocol/manifest.tsq -CAfile protocol/cacert.pem -untrusted protocol/tsa.crt
python3 -I scripts/build_key.py scripts settle/groups_settled.tsv pairs_L3_L5.tsv <out.tsv>    # same bytes as key_v1.tsv (on Windows, compare ignoring CRLF)
python3 -I scripts/measure.py scripts settle/groups_settled.tsv key_v1.tsv settle/slip_647_settled.tsv L4 DCXXI.7.647.1.0001
python3 -I scripts/measure_red.py scripts settle/groups_settled.tsv settle/slips_624_657_settled.tsv heldout   # about 3 minutes
python3 -I scripts/measure.py scripts settle/groups_settled.tsv key_v1.tsv settle/slips_624_657_settled.tsv L3 DCXXI.6.624.1.0001   # training dry run: S1 0.984, best control 0.250
python3 -I scripts/compare_T1_T2.py scripts T1/groups.tsv T2/groups.tsv
python3 -I scripts/count_words.py scripts settle/groups_settled.tsv key_v1.tsv settle/slip_647_settled.tsv L4 DCXXI.7.647.1
python3 -I scripts/decrypt.py scripts settle/groups_settled.tsv key_v1.tsv .
python3 -I scripts/count_marked.py .
python3 -I scripts/make_validation.py scripts settle/groups_settled.tsv key_v1.tsv validation.tsv
```

`results/partA_output.txt` and `partB_output.txt` carry a first line with the time of the run; the rest of each is
reproduced exactly. `count_words.py` takes the slip file and letter of each count (L3 and L5 with
`settle/slips_624_657_settled.tsv`, prefixes DCXXI.6.624.1 and DCXXI.7.657.2; add `red` for the red runs).
