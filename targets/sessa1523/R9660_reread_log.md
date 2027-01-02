# Re-reading log, R9660 (23 Oct 2026, Claude Opus 5.5; REREAD_BRIEF, batch b34)

## Starting point

Reading audit (22 Oct): "decoded, not read": `reading_r9660.txt` is a working file of sign strings, spelled letters
and open groups in nearly every line; 10% of sentences clean in `docs/_check_reading.py`. Before: no reading file;
working file hole rate 0.28 (`_check_reading.py --file reading_r9660.txt`).

## 1. Is there a text already?

- DECODE R9660 (7 images, ff. 141r-147r): opened again (`IMG_R9660_I45473_P1.jpg` at full size). No attachment,
  transcription or comment on the record (Sept, `decode/view9660.json`). The head of f. 141r is marked
  **"Dup.da"**: this is the duplicate; the first copy is not among the DECODE records.
- **Neighbouring records.** Fetched the record pages of R9656-R9659 and R9667-R9669 (scratchpad): R9656-R9659 are RAH
  9/26 (Lope Hurtado, Sánchez, Adorno), R9667-R9669 are 9/28. The DECODE harvest (`research/catalogue_harvest/decode/
  batch_3.json`) lists exactly seven records in RAH 9/27, R9660-R9666: none holds a decipherment of R9660. The court's
  decipherment leaves of the sister letters (9/27 ff. 190, 342-343, 424-430) are not imaged.
- **Print.** CSP Spain 2 (Bergenroth 1866, archive.org `bub_gb_ZoY9AAAAcAAJ`, OCR grepped 23 Oct): the February 1523
  entries from Salazar A-27 are the Emperor's letter to Sessa of 15 Feb (no. 530) and the Pope's of 2-3 March; no
  Sessa letter of 20 Feb. Not calendared (confirms Sept).
- RAH Biblioteca Digital: returns 403 to automated access (lopehurtado NOTES); not tried again.

## 2. Key values added since the Sept transcription

The sessa1524 key gained about 75 values in passes 16, 17 and b23 (Oct), none of them applied to R9660 until now.
`research/reading_audit/b34_sessa_apply.py` applies them to the (b) lines of `reading_r9660.txt` (read only) and writes
`reading_r9660_b34.txt`; it lists every R9660 context each value lands in. 64 occurrences of 32 groups. Checked per
group:

- Reads in every R9660 occurrence: `net` halla (*si net-r-a disposicion de entender* = hallara), `len` buen-
  (*natura de len-o*), `boz` -io, `var` agora (*var V.Md. lo ha llamado*), `pof` exercito (*la conservacion del pof*),
  `Jam` llam-, `nah` govierno (*su nah baste para sostener el mundo*), `leg` mucho (*el papa ha sentido leg*), `bun`
  visorrey (*el bun con la compañia*), `lin` necesidad, `hut` primer (*ni quiere ser el hut-o ni … el ultimo*).
- Does not read in R9660 at every occurrence (left open for R9660, value kept in sessa1524): `cas` tien- (7: fits *el papa
  cas*, not *Alberto cas*), `rac` dize (5: fails in *con-se-r-va-r … rac*), `sir` supli- (4: fails in *lo sir se n*),
  `le` me (*[le] y t-a-e-a-p-a-r-c-u-a*: the line is garbled), `nuf` gente, `foh` ha.
- No key value adopted or changed in this batch (none could be checked against a decipherment).

## 3. Census and the paragraph that reads

`research/reading_audit/b34_sessa_holes.py` on `reading_r9660_b34.txt`: 436 segments (runs between `/` marks), 2,225
words; **open groups and queried letters: 472 (hole rate 0.21; 0.24 counting tentative values as open)**; 41% of the
short segments have no hole. Beyond the code groups, many spelled runs do not make words as transcribed
(*t-a-e-a-p-a-r-c-u-a*, *a-en-c-e-z-a*, *p-r-u-n-t-o*), so part of the residue is transcription, not key.

f. 141r, first cipher paragraph, re-checked against a full-resolution crop: the transcription holds sign for sign; with
the new values it builds sentences with about one hole in six words (`R9660_reading.md`, English `R9660_en.md`).
Word-by-word: every unbracketed word is a known group, spelled letters, or clear text (Notes of the reading).
Look-alike letters: none chosen in this paragraph.

| | before | after |
|---|---|---|
| reading body (f. 141r paragraph only), b17 plain | — | 0.273 (3/11) |
| same, HOLES=1 | — | 0.727 (8/11) |
| whole decode, hole rate | 0.28 | 0.21 |

## Result

**Kept decoded, not read.** One paragraph builds sentences; the letter as a whole has a hole every fifth word.

## Open (blockers)

- About 100 code groups (472 occurrences), most once or twice, none attested in a deciphered Sessa page: blocker:
  no-key-material (the code is not alphabetical, so no bracketing; pass 17).
- The court's decipherment of this letter or of its first copy, if it survives, is in the RAH volume, not imaged:
  blocker: needs-physical-access.
- Spelled runs that do not form words as transcribed (about a third of the remaining holes): blocker: not-attempted
  (a sign-by-sign re-transcription of ff. 141v-146v at full size, as done here for f. 141r).

## Replaced on 2 January 2027

The reading of 23 October 2026 (one paragraph of f. 141r) and its English stood in `R9660_reading.md` and `R9660_en.md` until the reading of the whole letter by Mikael Hammarlind (issue #5901) took their place. They are kept here as they were.

### The old R9660_reading.md

#### R9660: the Duke of Sessa to Charles V, Sessa, 20 February 1523 (RAH Salazar 9/27 ff. 141r-147r), partial reading

Re-read 23 Oct 2026 (Claude Opus 5.5, REREAD_BRIEF batch b34); log in `R9660_reread_log.md`. **Decoded, not read.** No
decipherment, copy or print exists that this project can reach (log, section 1); the letter is the *duplicada* (so
marked at the head of f. 141r), and the court's decipherments of Sessa's letters are kept in the RAH volume, not on
DECODE. The reading below is the one paragraph of f. 141r that builds into sentences with the key as it stands after
sessa1524 passes 16, 17 and b23 (`reading_r9660_b34.txt`), checked on a full-resolution crop of `IMG_R9660_I45473_P1.jpg`.
The rest of the cipher (about 2,050 tokens, ff. 141r-147r) has a hole about every fifth word; it is kept as the decode
file, not as a reading.

Conventions: plain = carried by the figures (known group or spelled letters) or clear in the original; `[?word]`
partly carried (a tentative key value, or one doubtful sign); `[word]` supplied; `[…]` unread; `[cag]` an unidentified
code group. Spelling as the figures spell.

##### Reading

A los xvij de dizienbre escrevi a vuestra magestad por via de Francia [q] en [?…] la letra al [?duque] de Bari, el
qual me respondio aver la recibido y enbiado a vuestra magestad.

Muy despues [cag] avisado a vuestra magestad de la [tac g34 do] y [put] que el papa [?tiene], viendo el [?…] que se
seguia de su in[?ten]c[?io]n y el peligro manifiesto en que se ponian las cosas de [min] al [kor] con la certeza que el
[?duque] de Bari estonces dava de la [bog]da de franceses, el [bao] se [set] de [?ir] a ver a Su Santidad, mas con color
de visitarle que de [ce3z] de ninguna natura de [?buen]o; [ꝍ3] si [?halla]ra disposicion de entender en [?ello]r
[…]lo, y si no es para lo que vuestra magestad [?manda]sse, entre tanto avisarle. Hizose asy.

##### Notes

- Cipher groups and the values used: `log` muy, `sis` despues, `bas` vuestra magestad, `suf` de la, `gap` que, `qib`
  el, `Jap` papa, `cas` tien- (pass 17, tentative), `ram` -do, `dim` se, `cob` si, `sof` de, `cih` su, `sat` ten
  (tentative), `boz` -io (pass 15/17), `mus` la, `tas` cosa, `ttt` plural, `3an` al, `tac` con, `yim` duque (pass 15),
  `pu3 qes` franceses, `bla` ir (pass 15), `boe` a ver, `coh` Su Santidad, `lip` ningun-, `len` buen- (pass 17,
  tentative), `net` halla (pass 16, attested in R9898), `gob` ello (pass 17, tentative), `kef` lo, `ler` no, `qes` es,
  `kim` manda- (pass 15, tentative). Clear words between `f~` switches: *en que se ponian*, *estonces dava*, *mas con
  color*, *disposicion de entender*, *entre tanto avisarle*.
- Open in this paragraph: `cag`, `tac g34 do`, `put`, `min`, `kor`, `bog`, `bao`, `set`, `ce3z`, `ꝍ3`, and the run
  after *ello*. None recurs in a deciphered page of the 1523-1525 Sessa letters.
- The first sentence is clear in the original except the cipher run *por via de Francia … la letra al duque de Bari*.

### The old R9660_en.md

#### R9660: the Duke of Sessa to Charles V, 20 February 1523 — English of the partial reading

Translation of `R9660_reading.md` (one paragraph of f. 141r; the letter is decoded, not read). Same holes.

On 17 December I wrote to Your Majesty by way of France [q] … the letter to the [?duke] of Bari, who answered me that he
had received it and sent it on to Your Majesty.

Long after [cag] having informed Your Majesty of the [tac g34 do] and [put] that the Pope [?holds], seeing the … that
followed from his [?intention] and the manifest danger in which the affairs of [min] were placed, at the [kor], with the
certainty that the [?duke] of Bari then gave of the [bog]-ing of the French, the [bao] [set] [?to go] to see His
Holiness, more under colour of visiting him than of [ce3z] of any [?good] nature; [ꝍ3] if he [?found] a disposition to
come to terms on [?it] …, and if not, it is so as to inform him meanwhile of what Your Majesty [?might command]. So it
was done.

(The next clear sentence: "We were in Rome on the 26th of last month; he entered with a very good reception, and was
lodged in the palace …" — the visit of the viceroy Lannoy to Adrian VI.)
