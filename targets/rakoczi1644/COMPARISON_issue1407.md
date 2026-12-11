# Two independent readings of catalogue 4022 compared (issue #1407 and PR #1435)

Both readers worked on the same leaf (Riksarkivet SE/RA/2119/2119.5/4 item 3, R0003533_00008 right and 00009 left) with the same
key (the Commons facsimile `Racozy-Chiffer-Transsylvanica.pdf`, pp. 2-10 and 13-14), with AI tools under their direction, and
without sight of each other's work: Craig Vander Galien (CraigVG), issue #1407, opened 7 Dec 2026 04:38 UTC; minimumnz, PR #1435,
opened 09:20 UTC the same day. Craig's text is filed unchanged in `contributor_vandergalien/issue1407_body.md`. Compared by the
round-20 maintainer review on 7 Dec 2026 (token by token from the two transcriptions; the Latin by eye). The comparison is of
the files; the images were consulted only for the L28/L27 digit below.

## Agreement

- Cipher lines (Craig's L04-L28, our L05-L29). Of 351 slots in Craig's transcription and 349 groups in the
  PR's, every numeric group and every superscript ending is the same, except the places listed below. The sign names differ
  (Craig `Venus`, `sLs`, `III`; the PR `venus`, `doubleS`, `doubleH`) but map to the same key signs.
- Reading: the same Latin throughout, clause by clause: Rákóczi's letter of 16 January, the opening of the campaign, the
  province beyond the Tisza taken "sine guttula sanguinis" but for one fortress, the General (Torstensson) at war in more distant
  kingdoms, 136000 imperial thalers and 3000 infantry, the general peace, "liberum religionis exercitium restituatur", the clear close.
  The same code-group readings in the nomenclator (943 *iusto*, 1792 *Ungaria Superior*, 1756 *generalis*, 1389 *providere*, 1916 *peditibus*,
  1954 *litterae plenipotentiales*, 1722 *universalis*, 972 *libertas*, 1428 *religio*, 1443 *restituere*).
- The same pieces left open: *exercitu* (694), the code 199, the code 1037, *debito tempore* (439, 1562), the pair after *defectum aliquem*
  (decoded literally as `enabsenniawsd`; Craig's `[+in] [+absentia] [WSD]`), 1994 for 1944 *pacem tractare*, 659/895/1220.

## Disagreement

| Place | Craig (issue #1407) | PR #1435 | Note |
|---|---|---|---|
| 5th group before *exclusi* (our L28, `... 16 40 65 33 ? 45 70 ...`) | `50` (u), giving *nosque* | `20` (a), literal *nosqae*; the PR's blind pass also read 20 | Two readers against one on the digit. The image at 2400 px is hard to call (a looped 2 or a 5); the sense wants *nosque*, and 20/50 is a one-digit slip against a surviving key at worst. Open: needs the image at full size. |
| `D` before 1756^i (our L25) | a cipher sign, `[+a]`, "a generali" | clear abbreviation `D.`, "Domino Generali" | Differs in sense (by the General / to the Lord General). Open. |
| 659, 895, 1220 (our L21) | endings unreadable at the fold: `659^…r…`, `895^…es?`, `1220^…?` | `659^mur`, `895^ntes`, `1220^ii`: *experiamur*, *intelligentes*, *ordinarii* | The PR fills the endings; Craig leaves them open. |
| 252 (our L14) | ending `utis/ntis?` | `ntis` | Both give *gerentes* in sense. |
| 649 (our L28) | `itum?` | `ium` | *exercitium* either way. |
| 199^ros, 1037^e | left as unread codes | `[?processuros]`, `[?mediatione]` | The PR conjectures. |
| *non parvam militum manum adversus* | `[+parvam]`, `[?adversus]` (holes) | read without marks | Craig's count is stricter. |
| *ita* (the run `IIT`) | `[IIT]` unread | `[?ita]` | The PR conjectures. |
| 136000 and 3000 | counted as slots 183 and 198 in the slot numbering | outside the cipher count | A counting convention only. |
| L06 sign before `k` (our L07, 11th group) | `lambda+s?` | `doubleS` | A sign read two ways. Open. |
| Class | read in part, 91 of 120 sure (75.8%) | "read" (no count) | By the README rule the PR's reading has 17 holes in about 120 cipher words (about 0.86): read in part, as Craig has it. |

## Result

Two independent transcriptions of a 349-group cipher agree on every group except the places above, and they give the same Latin. That
is strong evidence that the transcription and the key application are right. The open pieces are the same in both. Neither reading
reaches the 95% bar; the target is *read in part*. Credit: both readers (Craig Vander Galien, solution, issue #1407; minimumnz, solution,
PR #1435).
