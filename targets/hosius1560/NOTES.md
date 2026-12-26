# Stanislaus Hosius to Pius IV, Vienna, 2 May 1560: the cipher passage (catalogue 11843)

Status: in progress (claim #4327). Ciphertext-only attempt of 26 December 2026 closed without a reading; the passage
stays open on key material that is in archives and not online (see Remaining gaps). Not read.

## Document

Archivio Segreto Vaticano, Nunziatura di Germania 64, fol. 117, original in Hosius's own hand. A contemporary copy is
at fol. 120, without the cipher passage. Printed in *Nuntiaturberichte aus Deutschland* II,1 (Vienna 1897), no. 4b,
pp. 22-23 (archive.org `nuntiaturberich00kommgoog`, leaf n136). The letter is Latin. The cipher stands after
*in sacra communione? — — —* and before *rex Bohemiae valere melius iam dicitur*. The editor prints it in note 1.

The editor's introduction (archive.org OCR text, line ~920; page not noted) says Hosius's hand was hard to read, and
that this autograph letter was at once copied in Rome in a legible hand. That copy is fol. 120.

The editor states, in note 1 (pp. 22-23):
- No reading can be offered, because the key of the Hosius–Borromeo correspondence had not been found.
- The Vatican cipher office and the Vienna cipher office both tried and could not decipher it.
- The passage very probably concerned Maximilian, and probably the grant of the chalice to him.

## It was read in 1560

The letter is undated (the edition's date is in brackets).
- Borromeo's postscript of 18 May 1560 (no. 6, pp. 33-34) acknowledges a more recent undated letter in Hosius's own
  hand: *animadversum est enim diligenter, quod notis secretioribus significavit*.
- Hosius answered on 5 June 1560 (no. 10a, pp. 43-44): his autograph letters had been a schedule sent with the others,
  so needed no date. He was glad that what he signified in secret notes was read and understood (*quod quae secretioribus
  notis significavi lecta sunt et intellecta, gaudeo*), since he had doubted whether his own hand could be read.

So the passage was deciphered in Rome in 1560. No copy of that decipherment is known. The edition prints none, and
says the key is lost.

## Transcription

`transcription.txt` has the printed figures, line for line, read from the page image on 26 December 2026. `signs.txt`
has one sign per token: 165 signs (157 figures and 8 of a sign printed as T), measured with
`docs/_check_profile.py --measure`.

The print is the only source seen; the manuscript has not been seen. The sign printed as T, the points and the line
breaks need the original. The T may stand for a crossed figure, as in the word signs of the papal keys of these years.

## Key material looked for

- **Meister, *Die Geheimschrift im Dienste der päpstlichen Kurie* (1906)** (archive.org `diegeheimschrift00meis`).
  - It prints the papal keys of 1539-1570 (Argenti collection; Arm. 44). None is for Hosius, the bishop of Ermland
    or the nuncio at the imperial court in 1560 (checked by heading and by a text search of the OCR).
  - The key for Zaccaria Delfino, nuncio at the same court before and after Hosius (IV 16, "before 1564", p. 244),
    has the same kind of design: single-figure vowels (e 1, i 3, o 5, u 9), two-figure letters and codes, a null
    figure (6) and crossed figures as word signs. Applied as it stands, it gives no sense.
- **The polyphonic papal key of 1568** (George Lasry's, `targets/alessandrino1568`): no sense.
- **The volume.**
  - Borromeo to Hosius, 13 January 1561 (no. 40, p. 187), names in cipher someone in France who was opposing the
    council bull: *62670445258730347858369356021*. This is very probably the same correspondence key. The person is
    not identified in the edition. Not tried as a crib.
  - Borromeo, 6 March 1561 (appendix I, p. 343), has *32369613531116351365*. It is probably for Commendone's mission,
    so a different key.
  - Hosius's cipher letter of 2 April 1561 is quoted in clear from a 16th-century copy of the decipherment: Modena,
    Archivio di Stato, fasc. *concilio di Trento*, booklet *Varmiensis episcopi*, p. 25 (edition p. 238). If the
    figures of that letter survive, plaintext and ciphertext together would give Hosius's key, or a key of the same
    office. Not online.
  - Rome's extract (*estratto*) of Hosius's report of 31 July 1560 (no. 17 B, pp. 83-84) gives the sense of a
    cipher part (*Et in cifra: Che detto ambasciatore di Francia ha discorso seco sopra il riformar N. S.*). This also
    shows Rome read his cipher; the figures are not printed.

## Attacks (26 December 2026)

Every run was repeated on shuffled copies of the same tokens (or figures). A result counts only if it beats those
controls. Scripts and outputs are in `work/`; details are in WORKLOG.md.

| hypothesis | script | result |
|---|---|---|
| two-figure homophones, each figure tried as the null, groups cut into pairs | `homsolve.py` | inside the control range; the search fits anything (38-50 token types in 74-86 tokens) |
| same, with the alphabetical-column rule of Meister's 1560s keys; Latin and Italian | `colsolve.py` | inside the control range for every null; word salad |
| flexible split after the Delfino key (single-figure vowels and null; beam search) | `flexsolve.py` | degenerate or below the controls |
| polyphonic, Elio type (each figure 2-3 letters, 0 null; beam search); Latin x2 and Italian | `polysolve.py` | real −2.08 to −2.12 per figure against shuffled −2.06 to −2.17; no signal; nonsense |

None of the four kinds of system gives a reading. With 157 figures and the split into tokens unknown, a negative
result does not rule the systems out. It shows that the text is too short for these searches without key material.

## Remaining gaps

- The whole passage, 165 signs - blocker: no-key-material; the key is lost. Rome's decipherment of 1560 and the figures of Hosius's 2 April 1561 letter (decipherment in Modena) are not online.
- The figures and the sign printed as T - blocker: needs-physical-access; a photograph of fol. 117 is needed.

## Escalation

- [x] siblings: the Borromeo string of 13 January 1561 (same correspondence) found; its referent is not identified; Hosius's 2 April 1561 decipherment located (Modena), figures not found
- [x] clear-pages: the copy at fol. 120 leaves the cipher out; the clear text around the passage gives the subject only
- [x] known-keys: Meister's keys of 1539-1570 and the 1568 polyphonic key tried; none fits
- [x] print: the edition prints the figures, no reading; Meister does not treat the letter
- [x] key-rebuild: four ciphertext-only searches with controls, no signal
- [x] retry: rerun with Latin and Italian models; the degenerate optimum of the flexible search is noted for a rerun

## Prior art

- **Contamination question.** A decipherment existed in 1560 (Rome; see above), and it is not known to survive. The
  edition (1897) reports that the Vatican and Vienna cipher offices failed.
- **This repository.** No earlier target, issue or PR for Hosius or catalogue 11843.
- **Searched.** Meister (1906) does not treat the letter. Two web searches on 26 December 2026 found no reading.
- **Not searched.** Tomokiyo, DECODE, and the Hosius literature (*Hosii epistolae*, Eichhorn).
