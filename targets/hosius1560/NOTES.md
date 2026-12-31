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
    council bull: *62670445258730347858369356021*, with dots over the 8th, 19th and 21st figures (see "Notes from a second attempt"). This is very probably the same correspondence key. The person is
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

None of the four kinds of system gives a reading.

**Power test (27 December 2026, `power/RESULTS.md`).** Six Latin passages of Hosius's own letters of May-June 1560
(not the cipher letter) were enciphered into 157 figures under each hypothesis with random keys. The solvers were then
run at the settings above, each given the true null.

| hypothesis | solver | letters recovered | real run beats all controls |
|---|---|---|---|
| two-figure homophones | `homsolve.py` | 0-16% | 0 of 6 |
| one number per letter, column rule | `colsolve.py` | 0-14% | 1 of 6 |
| Delfino type | `flexsolve.py` | 6-13% (chance about 10%) | 2 of 6 |
| Elio polyphony | `polysolve.py` | 11, 58, 89, 80, 7, 84% | 6 of 6 |

What this means for the table above:

- **`homsolve`, `colsolve` and `flexsolve` had no power,** so their negative results carry no weight. Their outputs
  collapse into strings such as *iiii*, which both order-4 Latin models score above real Latin (−1.13 per letter for
  70 *i*, against −1.8 to −2.4 for the true texts). The likely cause is Roman numerals in the corpora. In every test the
  true key scored below what the search found, so a longer search would not help.
- **With a letter-frequency penalty added** (`power/homsolve_fix.py`), a key with one number per letter is solvable at
  this length: 96, 99, 71 and 49% on four passages. That system does not fit the real figures, though: cut into
  pairs, they give 38-50 types, not about 21.
- **Free homophony is not testable at this length,** even with the penalty: 0-31%, inside the controls in 5 of 6
  tests. The real figures are more homophonic than the test texts.
- **`polysolve` has real power.** Its negative on the real figures (gaps of +0.007 and +0.001, and one inside the
  controls; solved tests beat theirs by +0.075 to +0.21) counts against a plain Latin text in an Elio-type key.
  It does not exclude one: two of six tests failed, and codes and the T signs were not modelled.

**Second round with the scoring fixed (27 December 2026, `work2/RESULTS.md`, 102 runs).**

The score now has a letter-frequency penalty and a penalty on triple repeats, so the *iiii* optimum is gone.

- **Systems rerun:** the flexible split (Meister column rule; nulls 6, 0 and 8, or none), the polyphonic system (also with X0Y0 codes, or with 0 as a letter) and free pair homophones.
- **Variants:** Latin and Italian models, and order 5. Each system was also run three ways:
  - on the 11 letter runs alone, treating the dotted groups and T signs as codes;
  - on the bare figure string;
  - with 19 Latin cribs dragged through the text. *Maximilianus* and *communione* have no consistent placement.
- **An exhaustive coverage test of the Meister column design:** 48 configurations, 200 shuffles each.

**Result.** A few runs beat their five shuffled controls by small margins (+0.02 to +0.05 per figure). These margins vanish on reseeding or against block-shuffled controls. Where a margin persists, every seed gives a different nonsense text. The margins probably come from the real repeats (628301 twice, 2830 four times, 630 five times), which figure shuffling destroys. The Meister test adds nothing beyond those repeats (best p 0.01 out of 48 configurations).

No decipherment. The 29-figure Borromeo string of 13 January 1561 was not tried as a crib in these runs.

## Notes from a second attempt (issue #5378, 30 December 2026)

By Claude (Anthropic), made on 26 December 2026 without knowing of the work above. Not a reading. No person has checked it.

- **Three dots in the string of 13 January 1561.** In the edition (p. 187, note a, leaf n301) dots stand over the 8th, 19th and 21st of the 29 figures: `6267044(5)2587303478(5)8(3)69356021`. We looked at the page image and see the same. The archive.org text leaves them out. They may be letters: in the key for Canobio in Brussels, 1558-60 (Meister 1906, III no. 12, p. 229), a dot over a figure stands for an *r* before it, and a dot under it for an *n*. In other keys dots only tell two codes apart.
- **The case of the name.** The string is the subject of *hoc sibi muneris desumpsisse*. If it is a name spelled out, a crib should be in the accusative: *regem*, not *rex*.
- **The sign printed as T stands before an even figure all eight times** (T0, T8, T2, T4, T8, T8, T6, T8). 99 of the 157 figures are even, so chance does this about one time in 40. It would fit a crossed even figure used as a word sign. By the contributor the key for Gualtieri, nuncio in France from May 1560 (Meister IV no. 20, pp. 247-248), has such signs for *Guerra*, *Danari* and *Svizzeri*. We did not check those three on the page. That key gives no sense here.
- **A polyphonic search** (each figure two letters, at most one a vowel, with or without one dummy figure; also three letters to a figure). It used the twelve runs of three or more figures, 126 in all, a five-letter model of Latin, and simulated annealing. Without a dummy it recovered three of three test passages (91-94% of the text), and the real figures scored well below them (-256 and -258 against -215 and -225). So this design is unlikely, if no codes stand inside the runs. With one dummy it recovered two of three, and the real figures scored about what a true key gets (-250 and -252 against -241 and -251), but no key gave sense. So that design is open. Runs with Italian, with Latin without *r* and *n*, and with the January string gave nothing. We did not repeat these runs; the scripts are not in the folder.

## Remaining gaps

- The whole passage, 165 signs - blocker: no-key-material; the key is lost. Rome's decipherment of 1560 and the figures of Hosius's 2 April 1561 letter (decipherment in Modena) are not online.
- The figures and the sign printed as T - blocker: needs-physical-access; a photograph of fol. 117 is needed.

## Escalation

- [x] siblings: the Borromeo string of 13 January 1561 (same correspondence) found; its referent is not identified; Hosius's 2 April 1561 decipherment located (Modena), figures not found
- [x] clear-pages: the copy at fol. 120 leaves the cipher out; the clear text around the passage gives the subject only
- [x] known-keys: Meister's keys of 1539-1570 and the 1568 polyphonic key tried; none fits
- [x] print: the edition prints the figures, no reading; Meister does not treat the letter
- [x] key-rebuild: four ciphertext-only searches with controls, no signal; a power test on Hosius's own Latin shows only the polyphonic search could have succeeded (see Attacks)
- [x] retry: rerun with Latin and Italian models; the degenerate optimum of the flexible search is noted for a rerun

## Prior art

- **Contamination question.** A decipherment existed in 1560 (Rome; see above), and it is not known to survive. The
  edition (1897) reports that the Vatican and Vienna cipher offices failed.
- **This repository.** No earlier target, issue or PR for Hosius or catalogue 11843.
- **Searched.** Meister (1906) does not treat the letter. Two web searches on 26 December 2026 found no reading.
- **Hosius literature (27 December 2026).**
  - H. D. Wojtyska (ed.), *Korespondencja Stanisława Hozjusza* 3,1 (Studia Warmińskie 17, 1980), no. 170, p. 294,
    calendars this letter and says that four lines of cipher follow, "not decoded to this day". The introduction
    (p. 18) says the same.
  - Its no. 303 (Hosius, 31 July 1560) has a cipher part whose deciphered text, per the introduction (pp. 18-19), is
    among the copies made for Cardinal Ippolito d'Este: Modena, Archivio di Stato, Cancelleria Ducale Estense,
    Estero, Italia, b. 110/22. That is a possible deciphered text in Hosius's system of the same summer. Not seen.
  - Theiner, *Vetera monumenta Poloniae* 2 (1861), pp. 600-609, prints the letters of 2 May and 5 June 1560 but not
    the autograph. Raynaldus 1560 and Pallavicino do not treat the cipher. *Hosii epistolae* end in 1558.
  - Cyprianus, *Tabularium* (1743), p. 139, prints the 13 January 1561 string as bare figures, with no reading.
    Cyprianus guesses the Cardinal of Lorraine (p. 141). Hosius's answer of 6 February 1561 (edition pp. 205-206)
    paraphrases the warning as being about the King of France (*rege Galliarum*), which makes him a candidate. Not
    confirmed.
  - Truchsess to Hosius, 11 May-1 June 1560 (Pogiani, *Epistolae* 2, pp. 50-61): Kromer's report that Maximilian
    received communion in one kind proved false. That is the likely subject of the passage.
- **DECODE, Tomokiyo, Lasry.** Not searched by the contributor. The project looked on 21 December 2026, for the catalogue entry, in its copies of the DECODE list, of Cryptiana and of Lasry's results: nothing for Hosius. The live sites were not searched.

## Check in review

The five printed lines were compared with the page image (archive.org, leaf n136) in the review of PR #4338, 26 December 2026: every figure, T and point is as transcribed. The solver runs were not repeated.
