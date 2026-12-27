# sanchez1522/venice1524: Alonso Sánchez to Charles V, Venice, 6 May and 1 September 1524, two letters in the key of 1522

Status: in progress. Letter 2 (6 May) is read, 104 of 107 cipher words, with its decipherment of the time. Letter 1 (1 September) is decoded, not read: about 15 of 45 lines give connected words.

Found and contributed by coforfe (Carlos Ortega), issue #4437, texts CC BY 4.0, scripts MIT:
https://github.com/coforfe/cartas-venecia-1524. Key: `../key_codes.tsv` of the parent folder, unchanged.

## Documents

Madrid, Biblioteca Nacional de España, MSS/20214/42:
https://bnedigital.bne.es/bd/es/card?id=52881994-c924-4a79-a162-13990366c265 (images CC BY 4.0).

| Letter | Date | Cipher | Decipherment |
|---|---|---|---|
| 1 | Venice, 1 September 1524 | 45 lines, ff. 1r-1v | none |
| 2 | Venice, 6 May 1524 | 18 lines, ff. 1r-1v | separate leaf in another hand, "A Claro" |

An archive note on letter 1 says 1523. The dateline ("xxiiij") and the clear text (death of Queen Claude, the war of
Bourbon) give 1524. The clear text of letter 1 is in `clear_text_letter1.txt`.

## Tests (by the contributor)

- Letter 1, prediction committed before the copy: 0.954 of the code groups have a value; 0.629 of the neighbouring pairs
  are pairs found in Don Quixote, best of 200 shuffled keys 0.275.
- Letter 2, prediction committed before the cipher was copied, but after the old decipherment had been read: 0.640 of the
  code groups give a word of that decipherment (threshold 0.60), best shuffled key 0.36.
- In the review `decode.py` gives the same 63 lines as the contributor's program.

## Transcription doubts

- g: the copy uses it for the signs of r, l and y, and z for two signs (c and a). `../sign_table_forms.tsv` keeps such forms apart; the letters of 1522 became readable only when they were copied by form.
- The signs were not compared with the images in the review.
- `gim` is *suyos* in the key of 1522; here it seems to be *suyços* (the Swiss). `suf` = *hasta* and the pair before some passages = null are proposals.
- "amiengos" in the decipherment of letter 2 is doubtful.

## Prior art

Calendar of State Papers, Spain, vol. 2, on British History Online, May and September 1524: no letter of Sánchez of these
dates (27 December 2026). The supplements, Kolosova's thesis and DECODE were not checked for them.

## Remaining gaps

- Letter 1, about 30 of 45 lines - blocker: workable; a copy by sign form from larger images is the next step.
- Letter 2, three words of the decipherment of the time ("a los amiengos") - blocker: illegible.

## Escalation

- [x] siblings: letter 2 of the same shelfmark, with its decipherment, was compared.
- [x] clear-pages: clear text of letter 1 copied; it names the Swiss and Lope de Soria.
- [x] known-keys: the key of 1522 fits both.
- [x] print: CSP Spain vol. 2 checked by date, nothing.
- [ ] retry: letter 1 by sign form with `../sign_table_forms.tsv`.
