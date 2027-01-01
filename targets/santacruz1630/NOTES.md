# Philip IV's cipher A: to the Marquis of Santa Cruz, Madrid, 30 June 1627, 6 December 1630 and 29 June 1631 (catalogue 5483, 725, 5482), and to the Infanta Isabel Clara Eugenia, 15 September 1631 and 4 June 1632 (catalogue 4745, 4394)

Status: read in part (updated 24 Dec 2026: five letters in key A — Brice Dudout's D.213 1,066 of 1,178 sure [90.5%], plus Craig Vander Galien's D.214 130 of 160 [81.3%], D.60 463 of 528 conservative / 473 of 528 reconciled [87.7% / 89.6%], D.104 87 of 100 [87.0%], and D.6 69 of 78 [88.5%] — totalling **1,815 of 2,044** sure cipher words [88.8%]; prior baseline 1,801 of 2,038 [88.4%]). Earlier section counts below retain their original dates. See the section "Two more letters to Santa Cruz in key A".

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Write-up prepared for
https://bdudout.github.io/europe-chiffree/en/documents.html#santacruz-1630 (not yet online: GitHub account suspended at the time of writing).

**Two more letters in key A (27 Dec 2026):** Philip IV to the Marquis of Aytona, 26 July 1629 (BNE Mss/2361, catalogue 11985), contributed by Carlos Ortega (issue #4441), are in [aytona1629/](aytona1629/NOTES.md) with their own profile. They are not in the counts above.

## Document

Archivo Histórico de la Nobleza, Toledo, SANTA CRUZ, C.50, D.213 (PARES 12877198, images 32–38).
6 December 1630; signed original, 7 pages, “sin descifrar”. Madrid → Milan.
Sender: Philip IV. Recipient: Álvaro de Bazán, 2nd Marquis of Santa Cruz, governor and captain general of the State of Milan.
PARES record and images: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/12877198. Images are not reproduced here.

October 1630: before besieged Casale, the French and Spanish armies are about to fight when a young papal envoy, Giulio Mazarini, rides between the lines and wrests an agreement. On 6 December Philip IV answers his governor of Milan, the Marquis of Santa Cruz, in cipher: he approves the agreement, which “restored the reputation” of a discredited Emperor, wants a peace concluded before March, orders a secret inquiry into the army’s unreadiness, insists that Casale and Mantua stay guarded by the Emperor and that the Milanese be fortified — “and above all do not spend a single real badly”.

## System

the royal cipher “A” of Philip IV’s letters to Santa Cruz (1629–1632), also used by the Infanta in Brussels: a homophonic syllabary (letter groups pan = ca, fan = que, sol = por…, numbers 1–99 for syllables and letters) and a nomenclator (numbers 100–260 and groups for names: 128 Emperador, 194 guerra, 222 Italia, tus paz, hon Piamonte…).

## Key and validation

- `key_K6A.tsv`: learnt by EM alignment on 14 contemporary cipher letters of Philip IV to Santa Cruz (1629-1632) with
  their contemporary decipherments ("Descifrado de D.x", same fonds), plus D.163/164 and D.175/176 (1629-1630) and the
  Infanta Isabella Clara Eugenia's cipher letter of 14 Feb 1631 (C.51, D.31) with its plain copy (D.32). Frozen (SHA-256).
- Validation on a letter never opened before (`validation/`): D.167 (29 Jan 1630) was transcribed and frozen after the
  key, then its contemporary decipherment was opened. Result: **0.752 of words, 0.857 of characters**, against a 99th
  percentile of 0.257 / 0.591 for 200 permuted-value control keys. The pre-registered criterion (0.75 words / 0.85
  characters) is met, narrowly. The previous key K5 (without the Infanta's letter), measured on the same letter outside
  the protocol, gives 0.743 / 0.857. Earlier held-out checks of K5: D.163 0.842 words, D.175 0.871, D.31 0.705.

## Reading

The figures of this section are those of 28 Oct 2026, before the decrypt audit; the recount of 18 Nov 2026 is in the last section. First published reading, to our knowledge; the original letter is marked “sin descifrar” and we know of no contemporary decipherment and no edition; a plain-text draft may survive at Simancas, not consulted (see the caveats). Rule applied: Daniel Bourdeau’s, 95% of the words read from the sense. Enciphered part: 1,171 words. Certain: 1,112 (95.0%). Probable {x}: 28 (2.4%). Restored from the sense [x]: 22 (1.9%). Unresolved ‹…›: 9 (0.8%). Words read from the sense: 1,162 / 1,171, 99.2%. Key validation on a held-out letter: 0.752 of the words, 0.857 of the characters (threshold 0.75 / 0.85, met narrowly).

Counts follow Daniel's rule (CONTRIBUTING.md): certain 1,112; probable {x} 28; restored from the sense [x] 22;
unresolved ‹…› 9. "Certain" means every syllable or code of the word has an attested value in the pairs; the choice
between homophones that the key does not separate well is made by the shape of the word. The mechanical decoding with
K6A (`decryption.txt`) leaves 56 of 2545 groups without a value.

Files: `transcription.txt`, `decryption.txt`, `reading.md` (Spanish), `translation.md` (English), `key_K6A.tsv`, `key_K6A_additions_EM.tsv` (18 Nov 2026), `validation/`.

## Justification of the probable and restored words

- **{francés} ×2, {franceses} ×6** (unmarked since 18 Nov 2026: 155 = franceses is in `key_K6A_additions_EM.tsv`). Code 155, eight times. It occurs in no letter of Philip IV deciphered at the time, but the Infanta Isabella Clara Eugenia’s cipher letter to Santa Cruz (14 February 1631, same key) and its contemporary decipherment render it “franceses” (“que los franceses”). The context requires it everywhere: the army trying to relieve the citadel of Casale, the places held from the Duke of Savoy.
- **{Alemania} ×2.** Code 152, never seen in a pair. “encaminen las tropas a …”, “esta gente que hubiere de pasar a …”: the imperial troops are going home; no other name fits. “Alemania” is written fel (attested) elsewhere in the letter: the clerk had two forms.
- **{veinte}, {veintinueve}, o{ctub}re.** Date of the dispatch brought by Senator Vilani. The figures are hard-to-read literal numbers (the middle group ‹29› remains unresolved); the month is certain from the context (the Casale agreement dates from 26 October 1630). The PARES record speaks of the “suceso de 26 de octubre”: the exact date of Santa Cruz’s letters remains uncertain.
- **{gran} (cuidado).** Homophone attested only once in the pairs; “con gran cuidado y deseo” is a chancery formula.
- **me{dios}, vo{lve}r, enten{di}do, trin{che}ras, ad{vi}rtiendo, {fi}delidad.** One syllable of each word has a rare homophone (fewer than three occurrences in the pairs); the rest of the word is certain and only one Spanish form is possible (“los medios de paz”, “volver a tratar”, “teniendo entendido”, “las trincheras”, “advirtiendo que”, “jurado … fidelidad”).
- **{lo} ×2.** Homophone attested once; “procurar que lo que se pudiere ganar” and “que lo que se pudiere ganar”: the syntax requires the neuter article.
- **{fortificando}.** Word code seen only once in a pair, followed by “lo”: “se disponga fortificándolo con toda diligencia”; the end of the letter returns to the fortification of the Milanese.
- **{demostración}.** Code seen once; “obliga a una gran demostración” (an exemplary sanction) follows the report of the army’s shortcomings and precedes the order to investigate.
- **{ambas}.** Syllables with rare homophones; “que ambas plazas y la de Mantua” repeats “en ambas plazas”, written earlier with certain values.
- **{esos}, {pueda}, {conveniente}.** Homophones attested only once; “dentro de todos esos estados y feudos imperiales”, “que se pueda ver en los efectos”, “porque es conveniente que vos y el duque de Feria”: only one grammatical reading.
- **[despachos], [halló], [villa], [cuenta], [cuidado], [esto], [muchas], [se], [la], [y] ×3, pudiere[is].** Words left out by the clerk (no cipher group at that point) or abbreviated; restored from the construction: “hacer los despachos para la paz”, “la resistencia que allá halló en el mío”, “la ciudad y castillo de Casal” (now read from the underlined J, see the last section), “dio cuenta”, “poniendo en ello tal cuidado”, “asentado esto”, “de muchas maneras”, etc.
- **[gran] ×2.** Left out in “mirar con [gran] atención” and “es [cosa] de [gran] peso”; the same formula occurs elsewhere in the letter (“con gran secreto”, “con gran rigor”).
- **[cosa], [de hacer], re[novar la].** “es cosa de gran peso”, “la guerra que se ha de hacer”, “que no nos deje a renovar la guerra”: groups missing or truncated in the cipher; the sense is imposed.
- **[de Saboya].** Code 115 means “duque [de Saboya]” in the pair D.193↔D.194 (19 June 1630); here “Respondo al duque … a las cartas que me ha escrito”.
- **[concluido], [paz], [seguridad].** Word codes never seen in a pair (R02, N, bor), replaced by the only word the sentence admits: “como si no se hubiere concluido”, “ganar en la paz”, “mirar por la seguridad de ese Estado”. We count them as restored, not as read.
- **‹…› unresolved.** Nine words on 28 Oct 2026: ‹29› (in the date), ‹lor› ‹nat› (“dio cuenta aquí … el senador Vilani”), ‹dol› ×2, ‹dul›, ‹mur›, ‹fri›, ‹28›. Since 18 Nov 2026 dol = qual and dul = qualquier (EM table) and fri is fir = di (blind check); five remain, for which we propose nothing.

## Caveats

- Criterion met narrowly. The frozen key reads 0.752 of the words and 0.857 of the characters of the test letter, against a threshold of 0.75 / 0.85. The starting key (K5, without the Infanta’s letter), measured outside the protocol on the same letter, gives 0.743 / 0.857: the gain is marginal.
- A wrong PARES record. Image 6 of unit 12877137 bears the shelfmark D.168, which PARES describes as a cédula to the Marquis del Viso; it is in fact the contemporary decipherment of D.167 (“de que la república quería estar neutral…”), which served as our test letter.
- A possible plain-text draft, not consulted. The chancery usually kept the plain-text draft (minuta) of the King’s letters to the governors of Milan in the Estado, Milán bundles at Simancas (AGS, legajos c. 3338–3340 for 1630). These bundles are neither described item by item nor digitised; we do not know whether the draft of this letter survives. If it does, it will check the probable and restored words.

## Decrypt audit, 16 Nov 2026

The audit (`research/decrypt_audit/`) applied `key_K6A.tsv` to `transcription.txt` and compared the letters with
`reading.md`: 219 of 1,112 compared words depart from what the key gives, without a mark. A separate letter alignment
of the mechanical decrypt with `reading.md` (1,169 words) gives: 896 words as the key file gives them, 75 departing
and marked ({x}, [x], ‹x›), 57 departing by spelling only, 141 departing otherwise without a mark.

Causes, with one example each:

- Normalisation (C), stated. `reading.md` says "Spelling normalised": auer > haber (h added 38 times, u > b 20),
  exercito > ejército (9), azer > hacer (8), assi > así, quenta > cuenta. 57 words depart in this way only, and many of
  the 141 carry such a change too.
- Key file incomplete (A). `key_K6A.tsv` keeps one value per token, the commonest in the aligned pairs (columns n and
  total: `fer` de 121 of 183), and drops codes aligned fewer than twice. The reading uses other values, as the Reading
  section says ("the choice between homophones ... is made by the shape of the word"), and they are in no file of the
  folder: `fer` read do ("se na de r" printed "senador", 8 times), `X` read t ("r re gu as" printed "treguas", 8),
  `q` read b or d ("o s li ga ro n" printed "obligaron", 8), `P` "caso" printed "Casal" (7), `C` "como" printed
  "comi-", "comu-" (6), `J` "co" printed "ciudad" (2). Ten codes with no row in the key file are printed as words without
  a mark, about 19 words: 104 "despacho" (3; twice more inside "mira a despedir", decryption line 203), `xol` "fo-"
  (3), `tan` "-nar" (2), `fru` "diligencia" (2), `plo` "cuidado" (2), `hon` "Piamonte", 165 "-forme", `gli`
  "buenas", 205 "importancia", 122 "esto". The pairs the key was learnt from, and the working keys named in
  `validation/score.txt` (`working/K6A_frozen.tsv`), are not in the folder, so the statement that every such value is
  attested in the pairs cannot be checked here.
- Unmarked emendation (B). Abbreviations and letters supplied without a mark: "mi s r s" printed "ministros" (3),
  final letters added ("copia" > "copias", "veni" > "venir"), and decrypted letters left out ("que se os ‹fri› z e e n
  otra" printed "que se os ‹fri› en otro", decryption line 207). These are counted within the 141; they were not
  separated one by one from the second homophone values.
- Marked words and unresolved codes (D): 75 words, nothing wrong.

Changed: `key_K6A_additions.tsv` added and listed in `profile.json` `outcome.key_file` beside the frozen
`key_K6A.tsv`, which is untouched. It holds five values that files of this folder establish, each with its source:
`hon` = Piamonte and 155 = franceses (this file, System and Justification), and from the held-out pair
`validation/D167_cipher.txt` / `D168_plain.txt`: `X` = t (line 4, "neutral"), `fer` = do (line 11, "procurando"),
`fri` = di (line 10, "ellos dicen"). No value was taken from what the reading needs.

The pair gives `fri` = di, which bears on two places of D.213 that the reading leaves open or probable: decryption
line 93 "‹fri› do" under "enten{di}do", and line 207 "se os ‹fri› z e", which would be "se os dize". The reading was
not changed; this is for a decision.

Figures after: unchanged, 219 of 1,112, because the audit applies one value per token. Not checked: the images; the
141 words one by one (classified by pattern of replacement, not read singly); whether the transcription token 104 is
one sign.

Marked on 16 Nov 2026. The 141 words were checked one by one against the key output (`decryption.txt` lines and
both key files). `reading.md` now carries 122 new [x] marks in 119 words: codes with no row in the key printed as
words ([despacho] 4, [diligencia] 2, [cuidado] 2, ga[nar] 2, [fo]rtifica- 3, [importancia], con[forme], [buena]s,
[mira a despedir]), letters from a homophone value the key files do not hold (o[b]ligaron, a[d]virtiendo, Cas[a]l 7,
com[i]sario 4, c[iudad]ela 2, en[t]regar), and letters or words supplied ([minist]r[o]s 3, [necesidad] 3 where the key
gives "e ma ne ra", [ninguna], [provisiones], [andando], [pueda]). No letter of the text was changed. Not marked: 16
words that follow the second values `fer` = do and `X` = t now in `key_K6A_additions.tsv`; the 57 words that differ by
the stated spelling normalisation, with "acción", "u", "exacciones", "vuelvan"; and places where decrypted letters are
left out or reordered, which have no letter to mark ("no se a ue r" printed "no haberse", "franceses es ∅ a ga n"
printed "{franceses} hagan", "se os ‹fri› z e" printed "se os ‹fri›", "uuestra" after "traído", "intentos" printed
"intento", "se trata" printed "[se] ha de tratar"). Words the alignment did not flag were not re-read. Header changed:
`reading.md` Conventions line extended. `v2_score.py` on `reading.md`: hole rate 0.023 before, 0.115 after (each word
holding a bracket counts as a hole). On the page, the sentence "1,112 are certain ..." was reworded; its counts were
not recomputed.


Placement of the marks (same day): the reading is the contributor's (Brice Dudout), so `reading.md` was put back as he gave it, with corrected header lines, and the marked text is the companion file `reading_marked.md`. Where this section says the marks are in `reading.md`, read `reading_marked.md`.


## The held-out test of K6A: what these notes did not say (19 Nov 2026)

Reviewing the first batch for the level "AI decipherment, human-checked on a sample of signs" (#789), Daniel Bourdeau found
that the key condition is not met as filed. The contributor agrees. Four points were missing above or stated too favourably:

1. **The pass is one word.** D.167 has 101 compared words. The bar of 0.75 asks for 75.75; K6A gets 76 (0.752), and the
   previous key K5 gets 75 (0.743), which fails. "Met narrowly" (Caveats) understates it: one word decides the test.
2. **The bar was lowered after failed tests, and these notes did not say so.** The first protocol for key A (C03, before
   K5) required >= 0.90 of words on both held-out pairs; K5 got 0.842 (D.163) and 0.871 (D.175) and failed. The protocols
   of C07 to C10 (keys C and C0, other letters of the fonds, mostly of 1635) used >= 0.85 of characters and >= 0.75 of words,
   and those tests failed too (characters / words: C07 0.760 / 0.548, C08 0.738 / 0.562, C10 at the level of the controls). The K6A test (C11) took this
   lower bar. Each bar was written before its own test, but the 0.85 / 0.75 bar came after the failure of C03 on key A.
3. **26 values were added after the test.** After the K6A measurement, a working table of 26 further values drawn from the
   EM alignment (local file, not in this folder) was used for the recount of 18 Nov 2026. None of these 26 values was tested
   on a fresh passage. (The five values of `key_K6A_additions.tsv`, added by the decrypt audit, are another matter: each
   cites its source.)
4. **The freeze hash in the header of `key_K6A.tsv` matches nothing in this folder.** "SHA-256 f2836cd5..." is the hash of
   the contributor's frozen working file `working/K6A_frozen.tsv`, which was never committed; `key_K6A.tsv` is a reformatted
   export of it (columns token, value, n, total), so neither the file nor its data rows hash to that value. As committed,
   the freeze cannot be checked.

**Consequence.** santacruz1630 is withdrawn from the batch. No `sign_check` is recorded for it, although a blind sheet was
answered on 18 Nov 2026 (sheet S: 2 controls of 2, 9 target signs counted after one faulty thumbnail): the level is not shown on a
reading whose key test is this weak. To restore the key condition would need the frozen working file with a hash that
verifies, and a new key test, its bar written first and not lower than what failed before, on a pair not yet opened.
Nothing else in this folder (class, read share, reading) was changed here.
## Decrypt audit follow-up and blind check, 18 Nov 2026

The decrypt audit (PR #710, Daniel Bourdeau) found 141 words of `reading.md` that departed from the key without a mark. This section records how they were sorted, what a blind check of the sign shapes showed, and the recount. All figures below are measured on our copy of the files in this folder.

**Sorting of the 141 departures.** Each word was aligned letter by letter with its groups and put in one class:

| class | words | what it is |
|---|---|---|
| value in the EM table of K6A, not in `key_K6A.tsv` | 63 (47, plus 16 with fer = do or X = t) | a gap in the key file, not in the reading: Cas[a]l ×7 (P = casa), q = b or d ×10, 104 = despacho, fru, plo, tan, xol, 165, gli, 205… |
| value not attested in the pairs | 5 | com[i]sario ×4 (C = comi), [ninguna] (the underlined L) |
| sign possibly misread in the transcription | 9 | underlined J ×2, QX at a line start ×2, X ir, for, tor, xar |
| reader's choice | 64 | expanded abbreviations ([minist]r[o]s, ma[jestad], asimi[smo]…), supplied letters and words, omitted letters, changed words |

Three reader's choices went against a key value that fits, and are corrected: "[andando]" → "cuando" (tel = quando), "[por]" → "de" (tre = de), "de [necesidad]" ×3 → "de [ninguna] manera" (the same underlined L as in "sin [ninguna] contemplación").

**Blind check (one reviewer).** Brice Dudout chose, on the PARES images, the shape of 10 signs among two or three shapes cut from the same letter, with "none / other shape", "illegible" and "not a sign" as further answers. No value, gloss, reading or place was shown. The sheet was prepared by AI agents; the choices are his alone. Sheet and answers are kept outside the repository.

Selection rule, fixed before any answer: (1) one sign for each kind of doubt on which a word departing from the key depends, where another shape would give the word as read (underlined J, QX at a line start ×2, X ir, for, tor, xar); (2) a rare code sign on which several words depend (the underlined L, 4 words); (3) an unresolved group whose shape might be that of a known token (fri), and a sign visible on the image but not transcribed (after QX in 33/8). Two controls with a known answer (fan and the underlined P) in clear places. Order of questions and options drawn at random, positions of the proposed shape balanced.

Result: controls 2/2; 10 of 10 shapes as proposed. Declared fault: in question q08 (underlined J, 32/10), one of the two reference samples (32/5) was a different sign, a hooked underlined I; the answer holds for the other sample, which is the target shape. That sign of 32/5 is now transcribed J2. The check confirms sign shapes; it does not test the key.

**Eleven transcription corrections** (`transcription.txt`; image/line):

| place | change | source |
|---|---|---|
| 33/8 | O inserted after QX (ejem-p-lo) | blind check q01 |
| 35/21 | QX → X at the line start (des-t-reza) | blind check q02 |
| 32/15 | QX → X at the line start (en-t-regar) | blind check q09 |
| 34/3 | X ir → Xir, one sign (e-nbi-a, envía) | blind check q11 |
| 36/1 | tor → for ("y don Juan") | blind check q10 |
| 36/19 | xar → xor | blind check q06 |
| 36/21 | fri → fir = di ("lo que se os dize") | blind check q05 |
| 32/10 | J → J_ (underlined J, a code sign) | blind check q08 |
| 32/15 | J → J_ | seen on the image, not tested blind (it was a reference sample of q08) |
| 32/16 | J → J_ | seen on the image, not tested blind |
| 32/5 | J → J2 (different sign, value unknown) | seen on the image, not tested blind (the faulty sample of q08) |

Three of the eleven corrections were seen on the image but not tested blind. `decryption.txt` is regenerated from the corrected transcription with `key_K6A.tsv`, unchanged (40 lines change).

**Key additions.** `key_K6A_additions_EM.tsv` holds 26 values that the EM alignment of K6A learnt on the pairs but that `key_K6A.tsv` drops (the file keeps one value per token, the commonest, and drops codes aligned fewer than twice), each with its posterior share in the EM table, and 4 further values the reading uses, the same as the decrypt audit proposes (X = t, fer = do, 155 = franceses, hon = Piamonte). The posterior share is a share, not a count: several values rest on small shares (C = comu 0.040, 72 = ra 0.044, QX = n 0.065, pen = cep 0.075), and the words that use them could be counted as probable instead. `key_K6A.tsv` is frozen and unchanged.

**Reading.** In `reading.md` every word that the key files (`key_K6A.tsv`, `key_K6A_additions_EM.tsv`) do not give for the groups as transcribed is marked. Besides the three corrections above: "conforme a la cual" and "en lo cual" (dol = qual, EM), "de {cualquier} contravención" (dul = qualquier, an ambiguous EM value, so probable; the supplied [la] and [y] removed), "lo que se os dize" (fir), "la [ciudad] y castillo de Casal" (the underlined J is the code of ciudad(ela); it was "[villa]"). The translation follows these changes.

**Count.** On the cipher words of `reading.md` (body after "## Reading", plain-text italics excluded):

| copy | words | sure (unmarked) | sure-words rule (unmarked or probable {x}) |
|---|---|---|---|
| reading.md of 28 Oct 2026 | 1,171 | 1,109 (94.7%) | 1,137 (97.1%) |
| marked copy of the decrypt audit (#710) | 1,171 | 990 (84.5%) | 1,018 (86.9%) |
| corrected copy, `key_K6A.tsv` only | 1,172 | 1,009 (86.1%) | 1,030 (87.9%) |
| **this folder: corrected copy, both key files** | 1,172 | 1,057 (90.2%) | **1,078 (92.0%)** |

The figure of record for D.213 alone is 90.2% sure words (1,057 of 1,172; it was `fraction_read` 0.902 until 9 Dec 2026). With the two Infanta letters added in round 29 the three letters give 1,645 of 1,860, `fraction_read` 0.884. The 92.0% (1,078) counts the 21 probable `{x}` words as read, which the 19 Nov 2026 rule does not allow (a probable word is a hole); the maintainer review of 7 Dec 2026 recomputed 1,056 unmarked + 21 probable of 1,172 from `reading.md`. It is under the 95% bar however it is counted, so the class is "read in part". The 87.9% quoted on #710 is the sure-words rule on the corrected copy without the EM additions; 1,009 words is the sure-only count of that copy (86.1%).

The gap to `research/reading_audit/v2_score.py` (0.885 on the #710 marked copy, 0.927 on this `reading.md`, kept as `read_share`) comes from what it counts: it adds the 69 plain-text words of the title and date, which are all read, to the denominator; it counts a capitalised restoration as read; it counts one hole per word inside a bracket of several words; and, when a file has no "## Reading" header, it also scores the conventions paragraph (this `reading.md` now has the header).

**Limits.** The blind check had one reviewer. Three of the eleven corrections were seen on the image but not tested blind. The held-out test of the key passed only narrowly (0.752 of words, 0.857 of characters, against 0.75 / 0.85), and the blind check does not re-test it.

## Two letters to the Infanta in key A (Craig Vander Galien, round 29, 9 Dec 2026)

**Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issues #1600 (catalogue 4745) and #1595
(catalogue 4394), 9 Dec 2026.** Edition: https://github.com/CraigVG/santa-cruz-1632-1634-ciphers (commit 5272839, Zenodo
concept DOI 10.5281/zenodo.24999564), folders `4745/` and `4394/` copied into `vandergalien/` unchanged, with the edition's
LICENSE (text and key CC BY 4.0, code MIT), CITATION.cff and SOURCES_AND_RIGHTS.md. Tools named by the contributor: OpenAI
Codex (key alignment, first transcription, draft readings, replay), Google Gemini (blind transcription of D.60), Anthropic
Claude Opus (blind transcription of D.214), Anthropic Claude (coordination). The same edition's key B letters are in
`targets/santacruz1632/`, its 1634 key in `targets/santacruz1634/`: different keys, their own folders.

**One key, one folder.** Both letters are in Philip IV's cipher A, the key of D.213 (K6A): the contributor starts from
`key_K6A.tsv` and its two additions files of this folder (hashes in `vandergalien/4394/key.json`, `extension_source`), and
adds values aligned on contemporary cipher/decipherment pairs of the same correspondence. So they are filed here, not in a
folder of their own.

| catalogue | shelfmark | date | from → to | frames | cipher words | read |
|---|---|---|---|---|---|---|
| 4745 | AHNOB SANTA CRUZ, C.50, D.214 | [blank] Sept 1631 (docket: 15 Sept) | Philip IV → the Infanta Isabel Clara Eugenia (copy for Santa Cruz) | PARES 12877198, 40 (docket 41) | 160 | 130 (0.813) |
| 4394 | AHNOB SANTA CRUZ, C.51, D.60 | 4 June 1632 | Philip IV → the Infanta (a copy, marked "Copia" and "Dupp.do") | PARES 12877418, 50-52 | 528 | 458 (0.867); 468 on the reconciled ledger |

What they say. D.214: on the Queen Mother's proposal to the Prince of Orange [the names are holes]; the King asks the
Infanta's opinion and her ministers' on the design the Marquis of Santa Cruz proposes, if the relief can be kept secure,
and hopes for Don Antonio de Oquendo's success. D.60: the despatch of 7 April on raising troops in Alsace was too short;
the King has provided [600] thousand ducats for a diversion against France, split [200] thousand each in Flanders, Milan
and Germany, at the Infanta's disposal with Gonzalo de Córdoba, Santa Cruz and Aytona, for Monsieur, the Duke of Lorraine
or Pappenheim, or against Holland or the Swede.

### The key

`vandergalien/<letter>/key.json`: every sign with its values and evidence, graded D (aligned on a contemporary
decipherment of the same fonds, with the frame and phrase), P (K6A of this folder, at least 2 occurrences and 80% share, or
a documented addition) and E (EM-only or unresolved; never counted). `key_extensions.tsv` lists the values the pairs add to
K6A (D.60: 19, among them Doval h, yhook t, HB mente, 122 dinero necesario, 133 enemigo, til rei, L= christiani; D.214:
55 x, tol reina, SL z, Lan- aña, fan: qui, Π- nuestra, P_ casa/casso, 4stem a null). Pairs: PARES 12877418 (C.51 D.40-60, the same unit),
D.42/43, D.44/45, D.48/49, D.51/52, D.53/54 and D.57/58/59. None of the pairs is D.60 or D.214.

Context the pairs and print carry (contamination). D.58 (4 June 1632, to Santa Cruz) with its decipherment D.59 is the
covering letter of D.60 and summarises it ("de mi carta para S.A. sobre formar en la Alsacia algun grueso de gente");
its words are in the key evidence. Lonchay, Cuvelier and Lefèvre, *Correspondance de la Cour d'Espagne* II (1927), p. 627
no. 1889, calendars a closely matching despatch dated 14 June 1632 (AGR, Secrétairerie d'État et de Guerre, reg. 205
fol. 41): the 600,000 ducats, the three ministers, Monsieur/Lorraine/Pappenheim, the three-way split. The contributor
found the calendar after his decode (`vandergalien/4394/PRIOR_ART.md`) and counts the amounts as holes all the same. For
D.214, CCE II no. 1779 n. 2 points to a likely register witness (reg. 204 fol. 112; Manuscrits divers 217 fol. 154), not
collated.

### Transcriptions

Two independent transcriptions each: D.60 by Codex and by Gemini blind, D.214 by Codex and by Claude Opus blind; the
disagreements (46 in D.60, 25 in D.214) are ruled sign by sign on the image in each `TRANSCRIPTION_DOUBTS.md`. D.60: Codex
458, Gemini blind 460, the reconciled ledger 468 (13 words gained where the image confirms the blind reading; three
copyist's slips, *far* for *fan*, *le* for *he*, *nun* for *num*, left as holes). D.214: 134 before, 130 after holding four
words on disputed signs (*aquí*, *socorro*, *allá*, *sucesso*); the two footed 4stem signs mid-text are read as nulls (as
4stem ends D.51/52 without a word); as words the count would be 130 of 162.

### Checked here (round 29)

- Each sure word of both `words.tsv` rebuilt by script from the D/P values of `key.json` and `key_extensions.tsv` for its
  groups (any homophone; nulls dropped; i/y and u/v folded): D.60 465 of 465 sure rows, D.214 129 of 129 agree. None of the
  sure words rests on an E value.
- Images: PARES 12877198 image 40 (D.214) and 12877418 image 50 (D.60, top third) opened; the transcribed lines compared
  with them by eye: 40.02-40.11 and 50.01-50.07 agree group for group. Not a full collation.
- The readings (`reading_es.md`) read as sentences: coherent chancery Spanish, holes in most sentences of D.214 (names and
  disputed signs), fewer in D.60 (figures, a few codes).
- Not run: the contributor's `code/replay.py` (his code is not executed here); the counts are his ledgers' figures, recounted
  by status.

Counts: D.214 **130 read of 160 total cipher words (0.813)**; D.60 **458 read of 528 (0.867)** on the lower provider count
the contributor gives as his figure (468 of 528, 0.886, on the reconciled ledger `words.tsv`). Pooled with D.213: 1,645 read
of 1,860 (0.884). Outcome unchanged for the folder: key recovered based on plaintext from external sources (K6A and the
pairs of other letters), read in part.

## Two more letters to Santa Cruz in key A (Craig Vander Galien, round 31, 9 Dec 2026)

**Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issues #1628 (catalogue 5483) and #1627
(catalogue 5482), 9 Dec 2026; filed here by us from the issues.** Edition: https://github.com/CraigVG/santa-cruz-1632-1634-ciphers,
tag v1.2.0 (commit caa8fed; Zenodo concept DOI 10.5281/zenodo.24999564), folders `5483/` and `5482/` copied into
`vandergalien/` unchanged (text and key CC BY 4.0, code MIT, per the edition's LICENSE already in `vandergalien/`). Tools
named by the contributor: OpenAI Codex (key alignment, transcription, draft reading, translation, replay), Google Gemini
(independent blind transcription, image adjudication, key-source review), Anthropic Claude (coordination).

**One key, one folder.** Both are in Philip IV's cipher A: `key.json` of each starts from K6A of this folder (233 of its
signs carry the K6A value unchanged; the eight that differ take a value aligned on a pair and keep the K6A one graded P or
E: spelling variants such as 124 dicha/dico, V muy/mui, and changed values q b, un yu, D h, SL z) and adds values aligned
on contemporary cipher/decipherment pairs. D.104 shows
key A already in use in June 1627 (with `olivares1626`, August 1626, the earliest dates for it).

| catalogue | shelfmark | date | from → to | frames | cipher words | read |
|---|---|---|---|---|---|---|
| 5483 | AHNOB SANTA CRUZ, C.50, D.104 | 30 June 1627 | Philip IV → the Marquis of Santa Cruz (captain general of the galleys of Sicily) | PARES 12876939, 22 (docket 23) | 100 | 87 (0.870) |
| 5482 | AHNOB SANTA CRUZ, C.51, D.6 | 29 June 1631 | Philip IV → the Marquis of Santa Cruz (commanding in Flanders); the duplicate | PARES 12742545, 13 (docket 14) | 78 | 69 (0.885) |

What they say. D.104: the Count-Duke writes to the Marquis of [?Castañeda] about the proposals and the journey to Turin of
the bishop of [?Ventimiglia]; the King does not want to ask for the bishop's coming nor to [?prevent] it if the Duke [of
Savoy] sends him, and in that case only, if the bishop needs and asks for a galley, Santa Cruz is to give him one and no
more [?assistance] than the Duke of Savoy owes him. D.6 (two cipher runs inside a clear letter): money sent from Madrid,
watch [?how] what costs so much is spent; a copy of what is written to Necolalde about the Duke of Orléans is enclosed, so
that Santa Cruz knows what the King has [?ordered] him and can give his opinion.

Key. `vandergalien/<letter>/key.json` grades every value D (aligned on a contemporary decipherment of the same fonds),
P (K6A of this folder, at least 2 occurrences and 80% share) or E (never counted); `key_extensions.tsv` lists the
additions. Pairs: those of round 29 (PARES 12877418, C.51 D.42/43 ... D.57/58/59) and D.7/D.8 (15 July 1631, PARES 12742545
frames 15-16/18) for both; for D.104 also D.96/D.97 (9 June 1627, PARES 12876939 frames 5-7/9-12), which gives the 1627
variants gloop a, 19 o, sbar s, Fcross p, x f, p_. None of the pairs is D.104 or D.6.

Transcriptions: each by Codex, then independently blind by Gemini, disagreements ruled on the image
(`TRANSCRIPTION_DOUBTS.md` of each letter). D.104: 84 of 100 on the blind transcription, 87 after three signs ruled on the
image (22.01:3 barred I marqués, 22.02:13 x f, 22.02:21 Fcross p). D.6: 68 of 78 blind, 69 with K = l at 13.06:6 (blind
glyph, matching the donor form in D.57/58/59), which spells Necolalde.

Prior art and contamination. The docket and the PARES description of D.6 give its gist (the enemy re-embarked, watch the
spending); CCE II nos. 1755-1758 and 1761bis calendar the circumstances, not this letter. For D.104, Andrea Pennini,
*Politica, Istituzioni e Diplomazia*, pp. 75-79, documents the 1627 mission of Giovanni Francesco Gandolfo, bishop of
Ventimiglia, and his correspondence with Castañeda; the cipher name is not read (a hole), the identification is context.
No continuous reading of either letter was found (contributor's `PRIOR_ART.md`; our own search not repeated).

### Checked here (round 31)

- Each sure word of both `words.tsv` rebuilt by script from the D/P values of `key.json` and `key_extensions.tsv` for its
  groups (any homophone; nulls dropped; i/y and u/v folded): D.104 87 of 87, D.6 69 of 69 agree; none rests on an E value.
- Images: PARES 12876939 image 22 (D.104) and 12742545 image 13 (D.6) downloaded and compared by eye with
  `transcription.txt`: every line agrees group for group at the resolution of the download (fine marks such as the
  superscripts on ter and 28 not judged).
- The readings (`reading_es.md`) read as Spanish: D.104 one long chancery sentence with twelve holes (eleven bracketed
  words, *a cargo* two), D.6 two short cipher runs inside the clear letter with nine holes (two unvalued codes, two damaged
  or cancelled groups, contextual *sobre* twice, *mucho como* from the docket only).
- Not run: the contributor's `code/replay.py`.

Counts: D.104 **87 read of 100 total cipher words (0.870)**; D.6 **69 read of 78 (0.885)**. Pooled with D.213, D.214 and
D.60: 1,801 read of 2,038 (0.884). Outcome unchanged for the folder: key recovered based on plaintext from external
sources, read in part.

## Remaining gaps

- Five unresolved code groups: ‹29› (in the date of the Vilani dispatch), ‹lor› ‹nat› ("dio cuenta aquí … el senador Vilani"), ‹mur›, ‹28> - blocker: open-codes; never seen in a contemporary pair of key A.
- Group 104 inside "[mira a despedir]" and the J2 sign of 32/5 (where "[despachos]" is restored) - blocker: open-codes; the EM value of 104 (desp-) rests on a 0.224 share, and J2 occurs in no pair.
- Reader's choices that stay marked (expanded abbreviations, supplied letters and words) and values not attested in the pairs (com[i]sario ×4, [ninguna] ×4) - blocker: needs-physical-access; only the plain-text draft, if it survives at Simancas (AGS Estado, Milán, 1630, not described item by item), could check them.

- D.214 (catalogue 4745): names and nomenclator codes never seen in a pair (*Dios*, *paz*, *ministros*, *Orange* and others, marked [?]), the disputed signs fan=/fan:, nun/num, Lun/Qun, ner/nen, and the ink blot over the first group - blocker: open-codes; the register witness in Brussels (AGR reg. 204 fol. 112) would check them, not collated
- D.60 (catalogue 4394): the figures with raised marks (600~, 200~), the codes 168, tol=, N, ll, cancelled groups with superscript marks, three copyist's slips - blocker: open-codes; the register copy (AGR reg. 205 fol. 41) and Simancas are not online
- D.104 (catalogue 5483): the names Castañeda and Ventimiglia (ter^Dcross, 20^2 not valued), yel Conde, Ibar in mandado, v, Lslash, Lv, cri-, fal-, the 13711 group of huuiere, Tcap, C_ - blocker: open-codes; no pair of key A values these signs; the Turin register witnesses (Pennini) not collated
- D.6 (catalogue 5482): codes gus and 201:, G4 and C_ (mucho como only from the docket), fos (sobre from context), cro-, cancelled xer^ot, the group under the seal damage - blocker: open-codes; no pair values them; the damaged group is illegible on the image

## Escalation

- [x] siblings (round 31): D.7/D.8 (PARES 12742545) and D.96/D.97 (PARES 12876939, 1627) aligned by the contributor for D.6 and D.104.
- [x] siblings (round 29): D.42/43, D.44/45, D.48/49, D.51/52, D.53/54, D.57/58/59 of the same unit (C.51) aligned by the contributor for D.60 and D.214.
- [x] siblings: the 9 PARES units of catalogue 725-727 (Santa Cruz C.50-51) inventoried; about 30 contemporary decipherments opened, 14 of them used as pairs, plus D.163, D.175, D.31/32 and the held-out D.167/168.
- [x] clear-pages: the letter is marked "sin descifrar" and its unit holds no decipherment; the plain passages (title, date) are read.
- [x] known-keys: the three keys of the fonds (A 1627-1632 in this folder, 1626 with olivares1626; B 1632; C 1635) compared; the letters are in key A.
- [x] print: web search for an edition (28 Oct 2026), none found; the Simancas draft is possible but not consulted. For D.214
  and D.60, CCE II (1927) nos. 1779 n. 2 and 1889 calendar related despatches (round 29); the registers they cite are not online.
- [x] key-rebuild: K6A learnt by EM on the pairs; the EM values that `key_K6A.tsv` drops added as `key_K6A_additions_EM.tsv` (18 Nov 2026).
- [x] retry: every unread group retried with the EM table and the blind check (18 Nov 2026): dol, dul and fri resolved; five groups, 104 and J2 remain.

## Transcription doubts

- J_ underlined J (32/10, 32/15, 32/16) - read: J_ (the code of ciudad(ela)); checked: image, decode; 32/10 chosen blind among shapes (18 Nov 2026), 32/15 and 32/16 seen on the image but not tested blind
- J2 (32/5) - read: a different sign from J_, value unknown; checked: image, decode (the decryption leaves it unread, "[despachos]" is restored there); seen on the image, not tested blind (it was the faulty reference sample of question q08)
- the other blind-check shapes (33/8, 35/21, 34/3, 36/1, 36/19, 36/21, 33/1, 33/21) - read: as corrected in transcription.txt; checked: image, decode (the decryption was regenerated from the corrected transcription); blind choice by one reviewer, which confirms shapes and not the key
- D.214 disputed signs (40.02:13 fan=/fan:, 40.10:11 nun/num, 40.13:1 Lun/Qun, 40.17:18 ner/nen) - read: holes (aquí, socorro, allá, sucesso held); checked: image, decode, transcription (two independent transcriptions, rulings in `vandergalien/4745/TRANSCRIPTION_DOUBTS.md`; lines 40.02-40.11 seen here)
- D.214 4stem (two mid-text footed signs) - read: null; checked: image, decode, transcription; as 4stem ends D.51/52 with no word; as words the count is 130 of 162
- D.60 disputed signs (46 places, `vandergalien/4394/TRANSCRIPTION_DOUBTS.md`) - read: as ruled there (13 blind readings confirmed, three copyist's slips far, le, nun left as holes); checked: image, decode, transcription (two independent transcriptions; lines 50.01-50.07 seen here)
- D.104 disputed signs (22.01:3 barred I, 22.02:13 x, 22.02:21 Fcross; ter^Dcross, 20^2) - read: I marqués, x f, Fcross p (D.96/D.97 forms); the two marked signs holes; checked: image, decode, transcription (Codex and Gemini blind, rulings in `vandergalien/5483/TRANSCRIPTION_DOUBTS.md`; image 22 seen here)
- D.6 K at 13.06:6 and the terminal 4x/4stem - read: K = l (Necolalde), 4x/4stem closing nulls; checked: image, decode, transcription (Gemini blind gives K; rulings in `vandergalien/5482/TRANSCRIPTION_DOUBTS.md`; image 13 seen here); without K = l the count is 68 of 78

## Additional D.48/D.50 attestation for `SL = z/ç` (24 Dec 2026)

- Direct scan comparison of `PARES 12877418` frames 25–26 and 28–29 (D.48/D.50, same Key A) verifies `SL` (`51`) = `z/ç` across five independent lexical families: *Santa Cruz* (fr.25 L6, L13), *agradezco* (fr.25 L8), *juzga* (fr.26 L5), *Plaças* (fr.26 L6, L19), and *Don Gonçalo* (fr.26 L12), confirming `4745` (`D.214`) `w34` `m 75 SL` = *Cruz* (already counted as `sure` in `vandergalien/4745/words.tsv`).

## Combined reviewed additions (24 Dec 2026)

- **D.60 (`4394`, +5 sure words):** upgraded `fur = du` to Grade D from the D.7/D.8 *Dunquerque* pair (`PARES 12742545`, fr.15/fr.18), resolving `w217` *duda*, `w344` *duque*, and `w394` *duplicado*; upgraded `17 = o` to Grade D from D.48/D.49 *alojado* (`PARES 12877418`, fr.25/fr.28, corroborated by D.214 *Oquendo*), resolving `w433` *o* and `w440` *o*. Reconciled ledger moves `468/528 -> 473/528` (89.6%); lower provider (`comparison/codex`) moves `458/528 -> 463/528` (87.7%).
- **D.213 (`reading_marked.md`, +9 sure words, +6 slots):** restored 6 literal `key_K6A.tsv` words omitted or fused in prose (*baxó* `32.10`, *os iréis* `34.04`, *se auer* `34.18`, *partes* `35.14`, *Zapata* `36.02`, *a* `37.02`), resolved 3 formerly bracketed holes literally spelled by `key_K6A.tsv` (`est[o] -> este` `37.05`, `pudiere[is] -> pudiéredes` `37.11`, `estuviere[i]s -> estuviéredes` `38.07`), and aligned two literal spellings (`u -> o` `35.04`, `intento -> intentos` `36.05`). Brice Dudout's original `reading.md` is left untouched. D.213 moves `1,057/1,172 -> 1,066/1,178` (90.5%).
- **Combined five-letter total:** **1,815 of 2,044** sure cipher words (88.8%, using the conservative `4394/comparison/codex` count 463/528).
