# Balbases (Nijmegen) to Fuenmayor (Copenhagen), 1677–78 — DECODE R985–R998

Status: read in part (20 Dec 2026: the ten margined letters read, each at 95% of words or more, 2,235 of 2,261; R992, R996, R997, R998 decoded, not read, 746 of 933 words; every gap blocked from outside. Reading audit 22 Oct 2026; was: read)

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): **read in part**.
The ten margined letters read, from their contemporary margin decipherments. **R992, R996, R997 and R998 are
decoded, not read**: the key decrypts them only into syllable streams with groups not in the key ("ve o la p ro te s
ta que lo no ministro s ce sa re os pu b li ro n"); the gist below was summarised from those streams and is not a
reading. 5,489 of 7,784 cipher tokens (70.5%) are in letters that read. The "Status: read" and the 97% below are
withdrawn as reading claims (97% is the key's coverage of the groups).

22 Oct 2026, re-read (REREAD_BRIEF, batch b12, Claude Opus 5.5): **R992, R996, R997, R998 stay decoded, not read.**
No contemporary text exists for them: the DECODE records hold only the images and DECODE's digit transcription, the
cipher pages carry no margin, and no clear copy or edition is known. The key decodes were segmented into Spanish word
by word (`research/reading_audit/b12_bal.py` prints each tx/ line as token=value) with second values that hold across
the letters: 63 = s as well as no (los, demás, sus), 77 = t (nosotros, atraer), the r-sign = stra/tra (nuestra,
tratar), 69 = ru (prudencia), 116 = carta. Images were checked at the breaks (R992 l. 10: 42, not 48, "resolución
violenta"; `read/R992_corrections.tsv`). Partial readings `read/R*_reading.md` (English `read/R*_en.md`, logs
`read/R*_reread_log.md`) score 0.29 (R992), 0.40 (R996), 0.41 (R997), 0.13 (R998) clean sentences, below the 0.60 bar.
What does read: R992 "pues de nuestra parte no nos [85] que hacer ... resolución violenta de esos confederados,
principalmente si, después de lo de Charleroy, instaren en la junta ..."; R996 "ni nosotros ni los demás aliados
tenemos tampoco parte ... Ha sido muy prudente la diligencia de evitar V.S. este oficio"; R997 "en que excuso discurrir
por no crecerme la melancolía"; R998 "cuando [189] la pérdida de Gante estamos temiendo la de Ipre[s] [...] otras
importantes plazas". The gist paragraphs below are superseded by these readings where they differ.

Fourteen ciphered despatches of Pablo Spínola Doria, 3rd marqués de los Balbases, Spanish plenipotentiary at the
Nijmegen peace congress, to Baltasar de Fuenmayor, Spanish envoy in Denmark. They are dated 29 June 1677 to 22 March 1678.
Archives générales du Royaume, Brussels, Secrétairerie d'État et de Guerre, inv. nr. 2559. The images and DECODE's
transcriptions were fetched on 19 Sept 2026 with the cookie in `targets/bordeaux/decode/cookie.txt`. They are in `decode/`
and are git-ignored.

**Result.** No key survives. None of the eight Brussels keys in the series fits (R958–R965, "chiffres 1647-98",
checked). The key was therefore rebuilt from the ten letters that carry a contemporary decipherment in the left
margin. It then reads the other four, which **nobody had deciphered: R992 (19 Sept 1677), R996 (1 Mar 1678),
R997 (8 Mar 1678) and R998 (22 Mar 1678)**. Across all 14 letters, 97% of the 8,150 cipher groups are covered by
the key.

## Method

1. Two agents transcribed every cipher line and every margin line from the images into `tx/R*.txt`. DECODE's own
   transcriptions leave out cipher lines, and its margin readings are poor.
2. Anchors came from n-grams that repeat across letters, checked against the margin text:
   - `58 28 10 65 y uf 22 16` = lo·s b·ru·n·su·i·c ("los Brunsuic")
   - `26 67 y di ed 28` = pr·i·n·ci·pe·s
   - `xo y no 23 ic 45 e` = co·n·fo·r·mi·da·d
   - `63 41 45 e` = no·ve·da·d
3. A hard-EM monotone aligner (`align2.py`) was seeded with these anchors. Each token emits a substring of the
   margin plaintext. The table converged in two rounds. `dec.py` builds the key and `key.json` is the frozen table.
   The decryptions are in `read/R*.txt`, each with its margin text for comparison.

## The key

This is a syllabic nomenclator with homophones. Groups are separated by spaces.

- **Single letters (numbers and a few signs):** a 21, 3+; b 10, n; c 9; d e; e 2+; g 16; i 22, 67; j u+; l 8, 19;
  n y, 24, 20; o 18; p 26; r 23, 31; s 28, B; t 27; y 25; z h; f x.
- **Consonant-vowel syllables in numbers:**
  - de 46; la 55; en 76; ra 65; re 66, 153; te 71; do 48
  - ta 70; lo 58; no 63; to 73; da 45; ti 72; di 47
  - le 56; ni 62; vi 42; ne 61; in 77; ve 41; va 40
  - na 60; on 78; an 75; li 57; ga 50; go 53; tu 74
  - vo 43; ar 80; gu 54; un 79; er 81; du 49; nu 64
  - ro 68; tr 188
- **Letter-pair syllables, consonant disguised, vowel kept:**
  - c is written x, d or l: xo/do/lo = co, xi/di/li = ci, xa/da/la = ca, xe/de/le = ce, xu/du = cu
  - f is written n: no fo, ni fi, ne fe, na fa, nu fu
  - y is written r: ro yo, ra ya
  - `=` = ui
- **Vowel-first pairs, read as reversed syllables with the consonant disguised:**
  - f for s: ef se, if si, af sa, of so, uf su; also ye es, ya as, yo os
  - d for p: ad pa, ed pe, id pi, od po, ud pu
  - c for m: ac ma, ec me, ic mi, oc mo, uc mu
  - q or g for h: aq/ag ha, eq/eg he, og ho
  - others: en em, ot ch, at cha, as za
- **Word codes:**
  - que: d+ (struck d), b+
  - de: p+, q+/g+
  - V.S.: H
  - para 05; por 15, is; sobre 184; quando 148; alguno 100; congreso 120; tam(bién) 185
  - ministro `des`; materia `dus`; duque `ep`; embax(ador) `§`; -mente `dan`; nue(stro) `fe`
  - Flandes `ban`; francia `bef`; franceses `bin`; Suecia 163; Dinamarca `or`; -bourg 105
- **Nulls and start/end markers:** 13+ and 13 (mostly), 300, 200, 700, 07, 01, 18+, 16+, 35.

Open: about 3% of groups are unassigned, mostly rare 3-digit name codes (82, 83, 150, 161, 182, 187, 189…). Some
homophones are also shaky: 41 reads di and ve, 77 reads in and ot, 61 reads ne and ri. These come from 4/9 and
similar slips in the transcription.

## What the four unread letters say (read from the key; gist)

- **R992, 19 Sept 1677.** On the protest the Imperial ministers published about the dissolution of the Bremen
  assembly. He has nothing to add: "de nuestra parte no nos queda que hacer sino es … temer" what the confederates
  will do. After Charleroi (the failed siege of August 1677) they may insist at the union that the conquests be
  shared out before anything positive is settled. A rumour here about the Danish chancellor, a brother of the
  duke, and the Duke of Celle. He gives it no credit, since V.S. has not reported it. The claim that the Duke would
  take his share of the father's conquests, the duchies of Bremen and Verden.
- **R996, 1 Mar 1678.** Sweden could not undo the distrust they feel towards the allies. What causes it is the
  miserable state of their own affairs and the allies' impatience. The proceedings of the Brunswicks rest on solid
  suspicions. He comments on the ministers of the northern princes, and on the thought of writing to them with a
  protest about treaties of peace that would leave out their participation. He praises V.S.'s diligence in
  avoiding that step. Strasbourg's lack of constancy. A French gentleman has returned from France "satisfied" with
  the Most Christian King. "We need the clarity of the [court] to set down the doubts we suffer from."
- **R997, 8 Mar 1678.** In the business of the Brunswicks' claim with the Danes to the treatment of ambassadors,
  nothing has been conceded. Nor was any formal act in writing made at the first step the other days. He comments on
  the discourse V.S. reports of the Duke of Hanover and his brothers. It all seems to him very heavy, "pero yo creo
  que nada de estas intrigas llegará a fin". He writes of "the incessant dangers in which we are placed" and his
  growing melancholy.
- **R998, 22 Mar 1678.** On the dependencies between the northern princes, who are of enough calibre to keep us
  embarrassed. He writes of the evils "que nosotros estamos padeciendo", worse than anything. He comments on V.S.'s
  prudence. On the loss of Flanders: "con la pérdida de Gante estamos temiendo la de otras importantes plazas".
  Ghent fell to Louis XIV on 9 March 1678. They are still waiting on the long delays of the others while the
  illness advances.

The ten margined letters (985–991, 993–995) are read at the time. The key reproduces their margins, and the
margins in `tx/` are the fuller text.

Dates (from the clear parts): R985 3 Aug 1677; R986 28 Aug; R987 18 (or 28) June; R988 29 June (docket 24 July);
R989 21 Dec; R990 19 Oct; R991 5 Oct(?); R992 19 Sept; R993 28 Dec 1677; R994 15 Feb 1678; R995 26 Jan; R996 1 Mar;
R997 8 Mar; R998 22 Mar 1678.

## Verification 5, 23 Oct 2026

Plain-bar check (Spanish 1677): R985 and R991 had been scored as whole files (key syllable stream plus the margin
decipherment line by line). The margin decipherments are now running text in `read/R985_reading.md` and
`read/R991_reading.md` (spelling kept; R991's unread margin word before "discurso" filled from the figures: de estos
discursos; the figures give "politica" where the margin was transcribed "guerra", margin kept). Explicit 1.0 for both;
plain 0.333 and 0.417, because the es word list lacks the names, the period spellings (hazia, perjuyzio, zelos, oy) and
ordinary words (garantia, dominios, potencias, progresos). Read as a reader every sentence holds: both keep read.

## Key value al = despues, 14 Nov 2026

Brice Dudout (PR #601, on ronquillo1676) pointed out that `key.json` had no value for the code group `al`. The margin of
R986 glosses it twice: "[al] que franceses" stands under the margin's "despues que franceses", and "[r] [al] de [con]
[cun]" under "y despues de haver hecho" (`read/R986.txt`). The same value is in the margins of ronquillo1676 R980 and
R981. `al` = despues is now in `key.json`. No reading changes: R986 was read from its margin.

## Re-read and strict count, 20 Dec 2026

Swarm re-read (Claude Opus 5.5). Strict count by words (README Conventions; `research/reading_audit/v10_relabel.measure_text`
on each reading file, holes sized by words).

- **Before:** ten margined letters 2,230 of 2,260 words; R986 0.946 (read in part, the only one under the bar). The four
  letters without a margin, holes unsized, 720 of 892, decoded, not read.
- **Why the target was downgraded:** on 22 Oct the reading audit (Lasry's gate) found R992, R996-R998 to be syllable
  streams that do not build sentences, so "read" (97% of groups covered by the key) was withdrawn; on 24 Oct the
  per-document 95% bar put R986 (0.946) under it.
- **R986:** the margin read again on the image at 2-3x. aturdimiento (transcribed "sentimiento?"), "quexarnos si"
  (transcribed [?] [?]) and "Justicia" (transcribed "desafecion?") are legible; the foot line keeps only "...pondido"
  (respondido). 145 of 149 words, 0.973: **read**.
- **The four without a margin:** an image re-check found that this hand writes 4 with an f-like loop, read as 8 in R992
  (88 -> 48 three times, 89 -> 49), and 4 and 9 alike (R996 l. 24, R997 l. 3). Second values of key.json groups are now
  in `key_variants.json`, each with its evidence: from the aligner on the ten margins, from three or more words of the
  four letters, and from the margins of the sibling letters to Fuenmayor in the same key (`targets/ronquillo1676`
  keyx.py: fol ocasión, bon fuerza, fis negocio, fos ningún, on electo, 187 tiempo, 161 resolución, 17 o). Every word
  that neither file gives for the signs is marked. **After:** R992 165 of 195 (0.846), R996 272 of 346 (0.786), R997
  170 of 205 (0.829), R998 139 of 187 (0.743); 746 of 933 (0.800). New readings include "en ocasión del
  desolvimiento de la asamblea de Bremen", "la hija del Duque", "los ducados de Bremen y Verden" (R992), "de fuerzas
  propias", "la poca constancia del elector de [..]bourg", "cartas de 22 del passado" (R996, the date confirmed by
  its clear opening), "ningún acto formal", "de aquí a mayo para las respuestas", "que darán consejo" (R997).
- They stay **decoded, not read**: about one word in five is a hole, most are single-syllable slips of the
  encipherment, and the sentences clean with explicit holes are 0.19-0.59 (`v2_score`), under the 0.60 bar the audit
  used. Whole target: 2,981 of 3,194 words (0.933); fraction_read (letters that read only) 2,235 of 3,194 = 0.700.

## Remaining gaps
- R992, R996, R997, R998 (decoded, not read; 746 of 933 words): unvalued code groups (150, 30, 187 in R992; i8, 800, 93, fy in R996; 189, 2 in R998; yao in R997) that occur in no margined letter and in no ronquillo1676 margin - blocker: no-key-material; no key survives, and neither the ten margins nor the twenty sibling margins gloss them
- the same four: words carried only in part by the figures (a syllable or letter wrong or missing, about three quarters of their holes) - blocker: needs-physical-access; a sample of six checked on the 1616-px DECODE scans is as transcribed (slips of the encipherment), so only a clear minute or register copy (AGR SEG 2559, AGS Estado; not online) or the originals could settle them; R992 l. 8 lies under the archive stamp
- R986: el [?] de las de Flandes, havian [?respondido], a [?V.S.] (4 of 149 words; the letter reads) - blocker: illegible; the margin and its foot line are faded at these words on the scan

## Escalation

Added by the reading audit (22 Oct 2026). Re-read 22 Oct 2026 (b12) and 20 Dec 2026 (swarm):

- [x] siblings: the ten margined letters and Ronquillo 1676 (same key) used for second values; 20 Dec 2026: the code values glossed in the ronquillo1676 margins applied (fol, bon, fis, fos, on, 187, 161, 17, 82); catalogue.json, research/leads.json and research/*/candidates.json searched for Balbases and Fuenmayor (no other Balbases letter to Fuenmayor; the Ronquillo letters to Balbases of 1675, cat. 4027-4032, are in other systems); DECODE record pages R984, R999-R1001 open without login (metadata only; the images need an account)
- [x] clear-pages: the clear opening and closing paragraphs of each letter checked; they are not the decipherment (R996's opening confirms the date "22" of its cipher)
- [x] known-keys: the eight Brussels keys R958-R965 did not fit (19 Sept); key.json and key_variants.json used
- [x] print: none known (19 Sept); 20 Dec 2026 web search (Balbases, Fuenmayor, Nimega 1678, cartas, edición): no edition of the letters found
- [x] key-rebuild: second values found across the letters (22 Oct); 20 Dec 2026 key_variants.json with the evidence for each value
- [x] retry: 20 Dec 2026 all four re-segmented sentence by sentence with both key files, the 8x and 79 groups checked on the images, every hole sized

## Transcription doubts
- 88 (R992 l. 4, 22, 26) - read: 48; checked: image, decode; the first figure is the hand's f-like 4 (todo, llevado, dado)
- 89 (R992 l. 30) - read: 49; checked: image, decode; f-like 4 (du-ca-do-s, ducados)
- 48 (R992 l. 10) - read: 42; checked: image, decode; vi-o-le-n-ta, violenta (22 Oct)
- 88 (R992 l. 31, R996 l. 11) - read: 88; checked: image, decode; a true looped 88 (Verden, Bransviques)
- [sign] (R997 l. 2) - read: 88; checked: image, decode; the same looped double curl as the 88 of R992 and R996, in b-ra-n-s-?-i-que-s
- 79 (R997 l. 3, R996 l. 24) - read: 74; checked: image, decode; the hand's 4 and 9 are not told apart; ti-tu-lo, tu-r-va-r
- 79 (R996 l. 25) - read: 79; checked: image, decode; a-un, aun
- 28 (R997 l. 9) - read: 28; checked: image, decode; plainly 28 though acerca wants 23: a slip, kept as a hole
- 71 (R992 l. 3) - read: 71; checked: image, decode; a flat-topped 7, unlike the curved 2 of 21 in the same line: asamblea stays a hole
- 43 (R992 l. 22, 23) - read: 43; checked: image, decode; 43 or 93, not 23 or 73: tratar casamiento stay holes
- 23 (R992 l. 25) - read: 23; checked: image, decode; penetrado stays a hole
- 85 (R992 l. 8) - read: 85?; checked: image, decode; under the archive stamp, not settled ([?queda])
- 88 81 92 78 83 71 (R992 l. 15) - read: as transcribed, doubtful; checked: image, decode; the image may also be 88 81 46 74 71; neither segments, two-word hole
- 89 85 (R992 l. 16) - read: 89 85?; checked: image, decode; 49 45 (duda) is not settled, one-word hole
- 88 (R996 l. 25) - read: 88?; checked: image, decode; empeza-do wants 48, not settled, kept as a hole
- R986 margin (aturdimiento, quexarnos si, Justicia, ...pondido) - read: as given; checked: image, decode; read at 2-3x on the DECODE scan

## Maintainer decisions, 20 Dec 2026

- The four letters without a margin stay "decoded, not read", though 74-85% of their words now read: the holes are not
  scattered and the explicit-hole sentence shares (0.19-0.59) stay under the 0.60 bar of the 22 Oct audit. Their
  measured counts are recorded in profile.json but not in the extent.
- Second values enter `key_variants.json` only with two or more margin alignments, three or more independent words in
  the four letters, or a gloss in a sibling margin of the same key (ronquillo1676). Values with one attestation are
  used only where a margin also gives them (83 = or, 116 = carta, or = Dinamarca, fe = nuestro with four words).
  71 = a (four places in the four letters) is not admitted: a te/a homophone is unlike the key, and those words stay holes.
- A word with a one-syllable slip of the encipherment is a hole (the one-digit rule applies only to a surviving
  period key). Where the hand's 4/9 or 4/8 cannot be told apart, the transcription follows the sense and the doubt is
  listed; where the image settles the figure against the sense, the figure is kept and the word is a hole.
- R986 "quexarnos" is counted read: the margin's letters q.x.arnos are legible and the figures give que-?-r-no-s;
  "respondido" is not (its first letters are lost).
- 22+ in R996 is read as the date 22 (marked figures; the clear opening names the letters of the 15th and 22nd).
- "pravedad" (R998) and "desolvimiento" (R992) are read as the key gives them; "suedeses" (R992) is kept a hole.
- Status set to "read in part" (finished as a partial reading): every remaining gap has an outside blocker.
