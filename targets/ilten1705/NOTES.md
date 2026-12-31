# Heusch, Hattorf and the Elector Georg Ludwig to Jobst Hermann von Ilten, 1705-1706, code B (GWLB Hannover, Ms XXIII 1245:7)

Status: read (contemporary interlinear decipherments; transcribed and checked against the code groups)

Split on 14 Oct 2026 from `ilten1697` under the one-key rule (George Lasry, 14 Oct 2026). Until then these three
letters were filed with Hattorf's letter of 7 Nov 1697 (letter A), which is in another code (code A, groups to ~505);
it stays at [`targets/ilten1697/`](../ilten1697/NOTES.md) (a different cipher, with its own page). Code B is one code
for all three letters below. The work was done on 24 Sept 2026 in the ilten1697 session and is carried over from its
NOTES; `ciphertext_B/C/D.txt`, `letter_D_1706.txt` and the B-C part of the transcription (`letters_BC_1705_1706.txt`)
moved here on 14 Oct 2026. Access to the images (GWLB Kitodo, METS `DE-611-BF-85421`) is described in
`targets/ilten1697/NOTES.md`.

Catalogue entry 346 (with ilten1697).

## The letters

| | Date | From | Folios | Code | Groups |
|---|---|---|---|---|---|
| B | Berlin, 10 Oct 1705 | Johann Wilhelm von Heusch | 1245:7 ff. 201r-204r | B (47-1010) | 125 |
| C | Hannover, 31 Jan 1706 | Hattorf | 1245:7 ff. 288r-289r | B | 143 |
| D | Hannover, 25 May 1706 | Elector Georg Ludwig, countersigned Hattorf | 1245:7 ff. 329r-330r | B (German) | 150 |

(Group counts: `python docs/_check_profile.py --measure targets/ilten1705/ciphertext_<x>.txt --digits`; `tables.py`:
418 groups, 215 distinct, 7 unglossed.)

Transcriptions: `letters_BC_1705_1706.txt` (B, C) and `letter_D_1706.txt` (D), clear text with each code run as
`[groups = gloss]`. `tables.py` lists every group with every gloss it carries.

- Kalliope's title for D says "Herzog Georg Wilhelm"; the letter is signed **"Georg Ludwig Churfürst"** and the
  Kalliope creator field (Georg I.) agrees. The address leaf (f. 330r) names Ilten "jetzigem Envoyé extraordinaire
  am Königl. Preußischen Hoffe", at Berlin.

## Content

- **B (1705)**: Heusch reports from Berlin that the chamberlain Count Wartensleben, back from Hanover, has put the King of Prussia in good dispositions and spoken well of Sophia Dorothea ("Madame la Princesse fille de
  S.A.E."), without raising the marriage to the King but raising it with the Grand Chamberlain (Kolbe von
  Wartenberg); the minister is committed to another match; Mme de Bülow and Mlle de Pöllnitz must not appear to
  have a hand in it; it can succeed only through the Grand Chamberlain.
- **C (1706)**: Ilten's two letters to the Elector reached him privately; Ilten is to say he knows nothing if the
  marriage is raised at Berlin, since it is not the custom to offer the princesses of this house so soon; the
  Elector wants the matter insinuated gracefully. Clear postscript: Goertz, Eltz, Schönborn, the Lübeck see, and
  the threat of Charles XII coming out of Poland.
- **D (1706)**: the Elector hears from Ilten that the King in Prussia means to ask in person for his daughter's
  hand for the Crown Prince; Ilten is to head off the personal visit, discreetly, through the Ober-Cammerherr.
  (The marriage of Frederick William and Sophia Dorothea took place on 28 Nov 1706.)

## Check of the contemporary decipherment

- Code B is one code for all three letters and for both languages: 977 King of Prussia, 988 Gr.
  Chambellan / Ober-Cammerherr, 609 Princesse / Princessin, 665 Roy / König, 476 mariage, 224 de, 405.709.543
  in-si-nu- ("insinuer", "n'insinuiés", "insinuationes"). **91 was first taken for a null** (per-son-[91]-ne,
  de-man-[91]-de-r, and in D); it is n, see the section of 31 Dec 2026. The same group carries the same gloss wherever it recurs (`tables.py`).
- No gloss contradicts another occurrence of its group. The glosses read as sense throughout.

## 23 Oct 2026: verification 3 (explicit-hole score)

The v3 sweep scored letters B and C on `letters_BC_1705_1706.txt` (both letters, [groups = gloss] notation read as
supplied words; 0.531). Running texts with the contemporary glosses in place (`research/reading_audit/v3a_ilten.py`):
`letter_B_reading.md` 0.926 explicit-hole (plain 0.852), `letter_C_reading.md` 1.0 (plain 0.739); runs the interliner
left unglossed are [?]. Both keep read.

## 31 Dec 2026: key reconstructed from the interlinear gloss, our proposal

`key.tsv` (Brice Dudout, with Claude agents). No key sheet of code B is known; every value comes from the glosses of
letters B, C and D. The readings, their files and their grades are unchanged.

- **Coverage**: 205 groups (the 10 readings with a digit in the binding are left out). 79 confirmed (the same value in 2
  places or more, no unexplained counter-example), 17 single attestation with the gloss over that group alone, 98 single
  attestation cut by us from a longer gloss, 8 doubtful, 3 never glossed (419, 626, 728). The confirmed values cover 267 of
  the 418 groups written.
- **Held-out test**, protocol fixed and hashed before any count (`key_rebuild/PROTOCOL.md`): an automatic aligner trained on
  letters B and D only, then compared once with letter C. Values met twice or more in training, without 224 *de*:
  30 of 34 places agree (18 of 22 groups); 200 shuffled keys give a median of 8 and a maximum of 16. Values met once in
  training: 9 of 22. So a single attestation cut from a longer gloss is much weaker than a confirmed value. The test took
  two editorial brackets of the transcription, "(null)" and "(written de-mander ...)", for gloss text; it was not rerun.
  SHA-256 taken before the run: PROTOCOL.md 2fb4966f..., align.py beac930c.... The scripts read the transcription files from a src/ folder.
- **Full set** (in sample, a consistency figure): 397 of the 411 glossed groups carry a value that sits in the gloss, 9 have
  a value that differs from the gloss as transcribed, 5 are not placed.
- **91 is n, not a null**, in our reading: co-n-se(quence), per-so-n-ne, de-ma-n-de-r, n'(insinuiés), Printze-n, Preusse-n,
  sehe-n, Cammerherr-n: all 8 places. Taken as a null, it leaves an n without a group each time.
- **The gloss runs over its neighbours**, so some groups marked unglossed do have a value: C 615.100.105.709.276 =
  pu-i-s-si-es under "puissiez"; C 728.36?.100.764 = sou-ha-i-te under "souhaite"; C 78?.785.572.805 = t-r-ou-ve under
  "trouve"; C 112?.626 = perhaps the end of "choqué". 419 in B stays without a value.
- **Glosses of D to check on the image** (nothing changed in the reading): 823.71 is un-s where the transcription has
  "sich" and "euch"; 856.227.148.693.51 is wer der auch se-y where it has "oder der auch / bey"; 284 is euch where it
  has "auch"; 856 may be wer-de, wer-de-t where it has "würde", "würdet".
- **Doubtful**: 64, 97, 450, 557, 588, 771, 823, 878 (reasons in the note column).

## Remaining gaps

- B f. 201v: group 419 after "à" (463 written above it) - blocker: no-key-material; no gloss and no key; the sense
  ("rendu justice à Madame la Princesse") is complete without it
- C f. 288r-v: 709.276 before "juger", 78? before "trouve", 626 after "choque", 728.36? after "on" (6 tokens) -
  blocker: no-key-material; unglossed by the interliner; the key rebuilt on 31 Dec 2026 proposes values for all but 626 (see that section); each sits in a sentence that reads
- B/C/D: several groups at the right margin run into the binding (70?, 5?, 50?, 9?, 112?, 36?, 124?, 6?, 74?) -
  blocker: needs-physical-access; the glosses over them are legible, so the reading does not depend on them

## Escalation

- [x] siblings: all six Kalliope items flagged "dechiffriert" in the Ilten papers fetched; letter A of 1697 is code A
  (`targets/ilten1697/`), the two 1743 letters (Ms XXIII 1234:29,2) a later code (`targets/ilten1743/`)
- [x] clear-pages: the decipherments are interlinear on the letters themselves
- [x] known-keys: the only key sheet Kalliope lists in the Ilten papers ("Chiffre-Tabelle", 1234:31,1 pp. 386-391) is the 1740s code, not code B
- [n/a] print: not searched in depth; the letters were read at the time and the glosses leave only 7 tokens
- [x] key-rebuild: 31 Dec 2026, `key.tsv` from the glosses (79 of 205 groups confirmed), see the section above
- [n/a] retry: nothing left that a retry could reach

## Outcome

Read from existing decipherment: the letters were deciphered in 1705-06 and the decipherments are on the pages.
Contribution here: found the images, corrected the catalogue premise and the sender of D, transcribed the three
letters with their glosses, checked every gloss against the recurrence of its groups, and identified code B.
